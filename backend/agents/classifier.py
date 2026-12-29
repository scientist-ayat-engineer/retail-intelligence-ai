
class ClassificationAgent:
    def __init__(self, reviews, metrics):
        self.r, self.m = reviews, metrics

    def run(self, q):
        top = self.m.sort_values("defects", ascending=False).head(3)
        rate = self.m["defect_rate_%"].idxmax()
        return ("Most defect complaints:\n" + "\n".join(
            f"- {n}: {int(r.defects)} complaints ({r['defect_rate_%']}% of non-cancelled orders)"
            for n, r in top.iterrows())
            + f"\n\nHighest defect rate: {rate}\n\nReview categories: "
            + ", ".join(f"{k} {v}" for k, v in self.r.category.value_counts().items()))
