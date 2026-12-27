"""Проверки для исходного файла AISchool. Запустите после analysis.py."""
import json
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
path = root / "data" / "Global_Superstore2.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="cp1252", low_memory=False)
out = root / "reports"
m = json.loads((out / "metrics.json").read_text(encoding="utf8"))
t = pd.read_csv(out / "modes.csv")
orders = df.drop_duplicates(["Order ID","Customer ID","Order Date"])
assert len(orders) == t.orders.sum() == 25754
assert (orders["Ship Date"] == orders["Order Date"]).sum() == 1292
assert pd.read_csv(out/"panel.csv").orders.sum() == len(orders)
assert t.loc[t["mode"]=="Same Day","orders"].item() == 1349
print("OK")
