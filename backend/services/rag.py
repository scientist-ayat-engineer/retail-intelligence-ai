"""RAG: ChromaDB locally; small TF-IDF index where ChromaDB is not installed (Vercel)."""
import math
import os
import re
from collections import Counter
from .analysis import DATA

MAX_DISTANCE = 0.75  # ChromaDB cosine distance limit
MIN_SCORE = 0.12     # TF-IDF similarity floor
STOP = set("a an the is are was of to in on for and or can what how do does i my me after with company s be it who policy".split())

def chunks():
    for f in sorted((DATA / "Knowledge_Base").glob("*.txt")):
        text = f.read_text()
        if f.stem == "Product_Catalog":
            parts = [l.strip() for l in text.splitlines() if "warranty" in l]
            for line in text.splitlines():
                if re.match(r"\s*\d+\s", line):
                    cells = line.split()
                    name, kind, price = " ".join(cells[1:-2]), cells[-2], cells[-1]
                    term = "six-month" if kind == "Audio" else "twelve-month"
                    parts.append(f"{name}: {kind} category, PKR {price}, {term} warranty period.")
        else:
            parts = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text) if p.strip()]
        for i, p in enumerate(parts, 1):
            yield f"{f.name}#{i}", f"{f.stem.replace('_', ' ')}: {p}"

def words(text):
    return Counter(w[:5] for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP)

class Knowledge:
    def __init__(self):
        self.docs = dict(chunks())
        self.col = None
        if not os.getenv("VERCEL"):
            try:
                import chromadb
                col = chromadb.EphemeralClient().get_or_create_collection(
                    "policies", metadata={"hnsw:space": "cosine"})
                col.upsert(ids=list(self.docs), documents=list(self.docs.values()))
                self.col = col
            except Exception as e:
                print("ChromaDB unavailable, using TF-IDF:", e)
        seen = Counter(w for d in self.docs.values() for w in words(d))
        self.idf = {w: math.log(1 + len(self.docs) / n) for w, n in seen.items()}
        self.vectors = {i: self.vector(d) for i, d in self.docs.items()}

    def vector(self, text):
        v = {w: n * self.idf.get(w, 1.0) for w, n in words(text).items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / norm for w, x in v.items()}

    def search(self, query, k=4):
        if self.col is not None:
            r = self.col.query(query_texts=[query], n_results=k)
            return [(i, d) for i, d, s in zip(r["ids"][0], r["documents"][0], r["distances"][0])
                    if s <= MAX_DISTANCE]
        q = self.vector(query)
        scored = sorted(((sum(x * v.get(w, 0) for w, x in q.items()), i)
                         for i, v in self.vectors.items()), reverse=True)
        return [(i, self.docs[i]) for s, i in scored[:k] if s >= MIN_SCORE]
