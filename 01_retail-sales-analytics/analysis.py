from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "Global_Superstore2.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="cp1252", low_memory=False)
print("Размер таблицы", df.shape)

# Номер заказа повторяется у разных клиентов, поэтому учитываем ещё клиента и дату.
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d-%m-%Y")
assert df[["Order ID", "Customer ID", "Order Date", "Sales", "Profit"]].notna().all().all()
key = ["Order ID", "Customer ID", "Order Date"]
orders = df.groupby(key).agg(sales=("Sales", "sum"), profit=("Profit", "sum"))
conflicts = df.groupby("Order ID")["Customer ID"].nunique().gt(1).sum()
print("Номеров с разными клиентами", conflicts)
print("Средний чек по одному ID", round(df.Sales.sum() / df["Order ID"].nunique(), 2))

def summarize(column):
    table = df.groupby(column, observed=True).agg(
        sales=("Sales", "sum"), profit=("Profit", "sum"), lines=("Sales", "size"))
    table["margin_pct"] = 100 * table.profit / table.sales.replace(0, float("nan"))
    return table.round(2)

df["month"] = df["Order Date"].dt.strftime("%Y-%m")
df["discount_band"] = pd.cut(df.Discount, [-0.01, 0, .1, .2, 1],
                             labels=["0%", "0–10%", "10–20%", ">20%"])
categories = summarize("Sub-Category").sort_values("profit")
monthly = summarize("month")
discounts = summarize("discount_band")
print(categories.head(5))

assert abs(orders.sales.sum() - df.Sales.sum()) < .01
tables = {"categories": categories, "monthly": monthly, "discounts": discounts}
metrics = {"Заказы": len(orders), "Продажи": df.Sales.sum(), "Прибыль": df.Profit.sum(),
           "Средний чек": orders.sales.mean(), "Маржа, %": 100 * df.Profit.sum() / df.Sales.sum(),
           "Конфликты ID": int(conflicts), "Минимум прибыли": categories.index[0]}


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
