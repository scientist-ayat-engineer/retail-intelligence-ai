"""Task 1: cleaning, EDA, metrics, review classification, charts."""
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA, OUT = ROOT / "data", ROOT / "outputs"
# Checked in this order; the first matching category wins.
RULES = {
    "Billing": ["charged", "refund", "invoice", "discount", "money was", "receipt"],
    "Order Fulfillment": ["missing", "empty", "wrong product", "different colour", "but received",
                          "different product", "ordered items", "incorrect model"],
    "Delivery": ["late", "courier", "track", "delivery", "parcel", "wrong address", "wrong location"],
    "Product Defect": ["cracked", "switching off", "broken", "overheat", "stopped working",
                       "stopped functioning", "does not work", "noise", "flicker", "hot"],
    "Positive Feedback": ["perfectly", "great", "excellent", "satisfied", "purchase again",
                          "happy", "exceeded", "recommend", "as advertised"],
}

def classify(text):
    t = text.lower()
    return next((c for c, keys in RULES.items()
                 if any(re.search(rf"\b{k}", t) for k in keys)), "Unclassified")

def load():
    raw = pd.read_csv(DATA / "orders.csv")
    orders = raw.drop_duplicates().copy()
    orders["order_date"] = pd.to_datetime(orders["order_date"])
    orders = orders.merge(pd.read_csv(DATA / "products.csv"), on="product_id", validate="m:1")
    orders["gross"] = orders.units * orders.price_pkr
    orders["after_discount"] = orders.gross * (1 - orders.discount_pct / 100)
    # Only completed orders count as earned revenue.
    orders["revenue"] = orders.after_discount.where(orders.status == "Completed", 0)
    reviews = pd.read_csv(DATA / "reviews.csv").drop_duplicates("review_id")
    reviews["category"] = reviews.review_text.map(classify)
    reviews = reviews.merge(orders[["order_id", "product_name", "category"]].rename(
        columns={"category": "product_category"}), on="order_id", how="left")
    return orders, reviews, len(raw) - len(orders)

def product_metrics(orders, reviews):
    m = orders.groupby("product_name").agg(
        revenue=("revenue", "sum"), orders=("order_id", "size"),
        returned=("status", lambda s: (s == "Returned").sum()))
    m["defects"] = reviews[reviews.category == "Product Defect"].product_name.value_counts()
    m["defects"] = m.defects.fillna(0).astype(int)
    delivered = orders[orders.status != "Cancelled"].product_name.value_counts()
    m["defect_rate_%"] = (100 * m.defects / delivered).round(2)
    m["return_rate_%"] = (100 * m.returned / delivered).round(2)
    return m.sort_values("revenue", ascending=False)

def monthly(orders):
    return orders.groupby(orders.order_date.dt.strftime("%Y-%m")).revenue.sum()

def export():
    OUT.mkdir(exist_ok=True)
    orders, reviews, dupes = load()
    m = product_metrics(orders, reviews)
    reviews.to_csv(OUT / "classified_reviews.csv", index=False)
    m.to_csv(OUT / "product_metrics.csv")
    reviews[["review_id", "category"]].rename(columns={"category": "predicted_label"}).to_csv(
        OUT / "predictions.csv", index=False)
    by_cat = pd.crosstab(reviews.product_category, reviews.category)
    by_cat.to_csv(OUT / "feedback_by_product_category.csv")
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    charts = {
        "revenue_by_product": (m.revenue, "bar"),
        "top5_products": (m.revenue.head(5), "bar"),
        "online_vs_store": (orders.groupby("channel").revenue.sum(), "bar"),
        "order_status": (orders.status.value_counts(), "bar"),
        "monthly_revenue": (monthly(orders), "line"),
        "defect_rate": (m["defect_rate_%"].sort_values(ascending=False), "bar"),
        "review_categories": (reviews.category.value_counts(), "bar"),
        "revenue_by_city": (orders.groupby("city").revenue.sum().sort_values(), "barh"),
    }
    for name, (series, kind) in charts.items():
        ax = series.plot(kind=kind, figsize=(9, 5), title=name.replace("_", " ").title())
        ax.figure.tight_layout()
        ax.figure.savefig(OUT / f"{name}.png", dpi=130)
        plt.close(ax.figure)
    ax = by_cat.plot(kind="bar", stacked=True, figsize=(9, 5), title="Feedback By Product Category")
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "feedback_by_product_category.png", dpi=130)
    plt.close(ax.figure)
    return orders, reviews, m, dupes
