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
t = pd.read_csv(out / "width.csv")
assert m["Проверка"] + m["Обучение"] == len(df)
assert t["columns"].tolist() == [7,7,27]
assert m["Пропуски до"] == 5891 and m["Пропуски после"] == 0
print("OK")
