from fastapi import FastAPI
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from .agents.manager import ManagerAgent
from .services.analysis import ROOT, monthly

app = FastAPI(title="Retail Intelligence AI")
boss = ManagerAgent()
WEB = ROOT / "frontend"
app.mount("/static", StaticFiles(directory=WEB), name="static")

class Question(BaseModel):
    question: str = Field(min_length=1, max_length=500)

@app.get("/")
def home():
    return FileResponse(WEB / "index.html")

@app.get("/api/data")
def data():
    o, r, m = boss.orders, boss.reviews, boss.metrics
    return {
        "products": [[n, round(x.revenue / 1e6, 2), float(x["defect_rate_%"]), int(x.defects)]
                     for n, x in m.iterrows()],
        "monthly": [round(v / 1e6, 2) for v in monthly(o)],
        "categories": {k: int(v) for k, v in r.category.value_counts().items()},
        "reviews": {c: g.review_text.unique().tolist() for c, g in r.groupby("category")},
        "kpis": [round(o.revenue.sum() / 1e6, 1), len(o), len(r),
                 int((r.category == "Product Defect").sum())],
    }

@app.post("/api/ask")
def ask(q: Question):
    agents, answer = boss.ask(q.question)
    return {"agents": agents, "answer": answer}

@app.get("/api/reviews.csv")
def reviews_csv():
    return Response(boss.reviews.to_csv(index=False), media_type="text/csv",
                    headers={"Content-Disposition": "attachment; filename=classified_reviews.csv"})
