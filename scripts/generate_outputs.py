import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from backend.services.analysis import export

orders, reviews, metrics, dupes = export()
print("Duplicates removed:", dupes)
print(metrics.to_string())
