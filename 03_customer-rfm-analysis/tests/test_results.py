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
t = pd.read_csv(out / "segments.csv")
assert t.clients.sum() == df["Customer ID"].nunique() == 1590
assert abs(t.share_pct.sum()-100) < .05
assert t.loc[t.segment=="Риск ухода","clients"].item() == 234
print("OK")
