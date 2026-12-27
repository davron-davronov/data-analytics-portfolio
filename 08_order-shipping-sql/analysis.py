from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "Global_Superstore2.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="cp1252", low_memory=False)
print("Размер таблицы", df.shape)

# Объединять позиции заказа можно, только если у них совпадают параметры отправки.
import sqlite3
from contextlib import closing
key = ["Order ID", "Customer ID", "Order Date"]
assert df[key + ["Ship Date", "Market", "Ship Mode"]].notna().all().all()
assert df.groupby(key)[["Ship Date","Ship Mode","Market"]].nunique().max().max() == 1
orders = df.drop_duplicates(key).copy()
start = pd.to_datetime(orders["Order Date"], format="%d-%m-%Y")
sent = pd.to_datetime(orders["Ship Date"], format="%d-%m-%Y")
orders["days"] = (sent - start).dt.days
assert orders.days.min() >= 0

dispatch = pd.DataFrame({"year":start.dt.year, "mode":orders["Ship Mode"],
                         "market":orders.Market, "days":orders.days})
queries = (ROOT / "analysis.sql").read_text(encoding="utf8").strip().rstrip(";").split(";")
with closing(sqlite3.connect(":memory:")) as db:
    dispatch.to_sql("dispatch", db, index=False)
    modes, markets, duration, panel = [pd.read_sql_query(q, db) for q in queries]
print(modes)
assert panel.orders.sum() == len(orders)
tables = {"modes":modes.set_index("mode"), "markets":markets.set_index("market"),
          "duration":duration.set_index("days"), "panel":panel.set_index("year")}
metrics = {"Заказы":len(orders), "Среднее дней":orders.days.mean(),
           "Максимум дней":orders.days.max(), "В день заказа":int((orders.days==0).sum())}

import json
out = ROOT / "reports"
out.mkdir(exist_ok=True)
for name, table in tables.items():
    table.to_csv(out / (name + ".csv"), encoding="utf-8-sig")
result = {}
for key, value in metrics.items():
    if hasattr(value, "item"):
        value = value.item()
    result[key] = round(value, 3) if isinstance(value, float) else value
(out / "metrics.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
print(result)
