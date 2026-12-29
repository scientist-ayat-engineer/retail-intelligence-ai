import re
from ..services.analysis import monthly

class DataAnalystAgent:
    def __init__(self, orders, metrics):
        self.orders, self.m = orders, metrics

    def table(self, title, series, money=True):
        return title + ":\n" + "\n".join(
            f"- {k}: " + (f"PKR {v:,.0f}" if money else f"{v:,}") for k, v in series.items())

    def run(self, q):
        o = self.orders
        full = bool(re.search(r"summary|overall|performance", q, re.I))
        sections = [
            (r"total", f"Total net revenue (completed orders): PKR {o.revenue.sum():,.0f}"),
            (r"city", self.table("Sales by city", o.groupby("city").revenue.sum().sort_values(ascending=False))),
            (r"online|store|channel", self.table("Online vs store", o.groupby("channel").revenue.sum())),
            (r"cancel|returned", self.table("Orders by status", o.status.value_counts(), False)),
            (r"month|trend", self.table("Monthly revenue", monthly(o))),
            (r"product|top", self.table("Top five products by revenue", self.m.revenue.head(5))),
        ]
        chosen = [text for pattern, text in sections if full or re.search(pattern, q, re.I)]
        return "\n\n".join(chosen or [sections[0][1], sections[-1][1]])
