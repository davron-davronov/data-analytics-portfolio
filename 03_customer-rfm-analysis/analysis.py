from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "Global_Superstore2.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="cp1252", low_memory=False)
print("Размер таблицы", df.shape)

# Считаем заказы, а не товарные позиции.
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d-%m-%Y")
key = ["Customer ID", "Order Date", "Order ID"]
assert df[key + ["Sales"]].notna().all().all()
orders = df.groupby(key, as_index=False).Sales.sum()
ref = orders["Order Date"].max() + pd.Timedelta(days=1)

# R — дни с покупки, F — число заказов, M — сумма покупок.
rfm = orders.groupby("Customer ID").agg(last=("Order Date", "max"),
    frequency=("Order ID", "size"), money=("Sales", "sum"))
rfm["days"] = (ref - rfm["last"]).dt.days
recent = rfm.days <= rfm.days.median()
frequent = rfm.frequency >= rfm.frequency.median()
valuable = rfm.money >= rfm.money.median()
rfm["segment"] = "Редкие и давние"
rfm.loc[recent, "segment"] = "Активные"
rfm.loc[~recent & valuable, "segment"] = "Риск ухода"
rfm.loc[recent & frequent & valuable, "segment"] = "Ядро"

segments = rfm.groupby("segment").agg(clients=("days", "size"), median_days=("days", "median"),
    orders=("frequency", "sum"), sales=("money", "sum")).sort_values("sales", ascending=False)
segments["share_pct"] = 100 * segments.sales / segments.sales.sum()
print(segments.round(2))
assert segments.orders.sum() == len(orders)
assert abs(segments.sales.sum() - df.Sales.sum()) < .01
tables = {"segments": segments.round(2)}
metrics = {"Клиенты": len(rfm), "Заказы": len(orders), "Риск ухода": int((~recent & valuable).sum()),
           "Медиана дней": rfm.days.median(), "Медиана заказов": rfm.frequency.median(),
           "Медиана суммы": rfm.money.median(), "Дата среза": ref.date().isoformat()}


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
