"""Обновить встроенные данные локального отчёта."""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent
data = pd.read_csv(root / "reports/panel.csv")
template = (root / "template.html").read_text(encoding="utf8")
rows = data.to_json(orient="records").replace("<", r"\u003c")
page = template.replace("DATA_ROWS", rows)
(root / "reports").mkdir(exist_ok=True)
(root / "reports/dashboard.html").write_text(page, encoding="utf8")
