from ..services.llm import llm
from ..services.rag import Knowledge

NOT_FOUND = "The company documents do not contain enough information to answer this."

class KnowledgeAgent:
    def __init__(self):
        self.kb = Knowledge()

    def run(self, q):
        hits = self.kb.search(q)
        if not hits:
            return NOT_FOUND
        context = "\n".join(f"[{i}] {d}" for i, d in hits)
        answer = llm("Answer only from the context. Cite source ids in [brackets]. State any "
                     f"conditions. If the context is insufficient, reply exactly: {NOT_FOUND}",
                     f"Context:\n{context}\n\nQuestion: {q}")
        return answer or "Relevant policy text:\n" + "\n".join(f"- {d} [{i}]" for i, d in hits)
