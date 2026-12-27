"""Проверки для исходного файла AISchool. Запустите после analysis.py."""
import json
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
path = root / "data" / "Amazon.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
out = root / "reports"
m = json.loads((out / "metrics.json").read_text(encoding="utf8"))
t = pd.read_csv(out / "categories.csv")
assert m["Возвраты"] == (df.OrderStatus=="Returned").sum() == 3049
assert t.orders.sum() == len(df)
assert abs(t.return_pct.iloc[0] - 100*534/12864) < .005
print("OK")
