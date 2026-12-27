from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "Amazon.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
print("Размер таблицы", df.shape)

assert df.OrderID.is_unique and df.OrderID.notna().all()
assert df.OrderStatus.isin(["Delivered", "Shipped", "Returned", "Pending", "Cancelled"]).all()
df["month"] = pd.to_datetime(df.OrderDate).dt.strftime("%Y-%m")
df["delivered"] = df.OrderStatus.eq("Delivered")
df["returned"] = df.OrderStatus.eq("Returned")
df["cancelled"] = df.OrderStatus.eq("Cancelled")
df["delivered_amount"] = df.TotalAmount.where(df.delivered, 0)

# В долю возвратов входят только доставленные и возвращённые заказы.
def split_by(column):
    g = df.groupby(column).agg(orders=("OrderID", "size"), delivered=("delivered", "sum"),
        returned=("returned", "sum"), cancelled=("cancelled", "sum"),
        amount=("delivered_amount", "sum"), shipping=("ShippingCost", "mean"))
    closed = g.delivered + g.returned
    g["return_pct"] = 100 * g.returned / closed.replace(0, float("nan"))
    g["cancel_pct"] = 100 * g.cancelled / g.orders
    return g.round(2)

categories = split_by("Category").sort_values("return_pct", ascending=False)
status = df.groupby("OrderStatus").agg(orders=("OrderID", "size"), amount=("TotalAmount", "sum"))
print(categories)

assert status.orders.sum() == len(df)
tables = {"categories": categories, "status": status, "monthly": split_by("month"),
          "payments": split_by("PaymentMethod"), "brands": split_by("Brand"),
          "cities": split_by("City").nlargest(10, "orders")}
metrics = {"Заказы": len(df), "Доставлено": int(df.delivered.sum()), "Возвраты": int(df.returned.sum()),
           "Отмены": int(df.cancelled.sum()), "Сумма доставленных": df.delivered_amount.sum(),
           "Сумма отмен и возвратов": df.loc[df.returned | df.cancelled, "TotalAmount"].sum(),
           "Лидер по доле возвратов": categories.index[0]}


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
