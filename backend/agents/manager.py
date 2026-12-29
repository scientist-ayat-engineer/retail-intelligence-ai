import re
from ..services.analysis import load, product_metrics
from .analyst import DataAnalystAgent
from .classifier import ClassificationAgent
from .knowledge import KnowledgeAgent
from .recommendation import RecommendationAgent

class ManagerAgent:
    ROUTES = {
        "analyst": r"revenue|sales|month|trend|selling|city|summary|performance|cancel|returned orders|online|channel",
        "classifier": r"defect complaint|most .*complain|review|complaint pattern",
        "knowledge": r"polic|refund|return|replace|warranty|deliver|charge|missing|how long|can a",
        "recommend": r"recommend|investigate|improve|priorit|management|should",
    }

    def __init__(self):
        orders, reviews, _ = load()
        m = product_metrics(orders, reviews)
        self.orders, self.reviews, self.metrics = orders, reviews, m
        k = KnowledgeAgent()
        self.agents = {"analyst": DataAnalystAgent(orders, m),
                       "classifier": ClassificationAgent(reviews, m),
                       "knowledge": k, "recommend": RecommendationAgent(reviews, m, k)}

    def delegate(self, q):
        chosen = [n for n, p in self.ROUTES.items() if re.search(p, q, re.I)]
        if "recommend" in chosen or re.search(r"summary|overall", q, re.I):
            chosen = ["analyst", "classifier", "recommend"]
        return chosen or ["knowledge"]

    def ask(self, q):
        names = self.delegate(q)
        return names, "\n\n".join(self.agents[n].run(q) for n in names)
