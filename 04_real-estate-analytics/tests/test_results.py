"""Проверки для исходного файла AISchool. Запустите после analysis.py."""
import json
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
path = root / "data" / "Apartment Prices_train.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
out = root / "reports"
m = json.loads((out / "metrics.json").read_text(encoding="utf8"))
t = pd.read_csv(out / "zones.csv")
assert abs((df.Price/df.Size).median() - m["Медиана за м²"]) < .001
assert t["count"].sum() == 40508
assert m["Среднее без верхнего 1%"] < m["Среднее за м²"]
print("OK")
