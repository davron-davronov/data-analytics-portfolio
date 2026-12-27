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
t = pd.read_csv(out / "categories.csv")
assert len(df.drop_duplicates(["Order ID","Order Date","Customer ID"])) == m["Заказы"] == 25754
assert abs(df.Profit.sum()/df.Sales.sum()*100 - m["Маржа, %"]) < .001
assert abs(t.profit.sum() - df.Profit.sum()) < .10
print("OK")
