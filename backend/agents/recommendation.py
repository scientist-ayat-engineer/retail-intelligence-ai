from ..services.llm import llm

class RecommendationAgent:
    def __init__(self, reviews, metrics, knowledge):
        self.r, self.m, self.k = reviews, metrics, knowledge

    def run(self, q):
        first = self.m.sort_values("defect_rate_%", ascending=False).head(3)
        lines = ["Investigate first (highest defect rate):"] + [
            f"- {n}: defect rate {r['defect_rate_%']}%, return rate {r['return_rate_%']}%"
            for n, r in first.iterrows()]
        complaints = self.r[self.r.category != "Positive Feedback"].category.value_counts()
        actions = {
            "Product Defect": ("Inspect supplier batches and QA before dispatch.", "defective product replacement warranty"),
            "Delivery": ("Escalate delayed orders to the courier and check addresses.", "delayed orders courier"),
            "Order Fulfillment": ("Add a packing checklist and photo verification.", "missing or incorrect products"),
            "Billing": ("Audit duplicate charges and pending refunds.", "duplicate charges refunds"),
        }
        lines.append("\nActions by complaint volume:")
        for cat, n in complaints.items():
            action, query = actions.get(cat, ("Review manually.", cat))
            cites = " ".join(f"[{i}]" for i, _ in self.k.kb.search(query, 2))
            lines.append(f"- {cat} ({n}): {action} {cites}")
        findings = "\n".join(lines)
        written = llm("Write short business recommendations using only these findings. Keep every "
                      "number and [source] unchanged.", f"Question: {q}\n\n{findings}")
        return written or findings
