from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "Apartment Prices_train.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
print("Размер таблицы", df.shape)

missing = df.isna().sum().to_frame("empty")
flats = df.drop_duplicates().copy()
flats = flats.loc[(flats.Price > 0) & (flats.Size > 0)].copy()
assert flats.Id.is_unique
flats["Okrug"] = flats.Okrug.fillna("Не указано")
flats["per_m2"] = flats.Price / flats.Size

# Верхний 1% исключаем только для проверки чувствительности среднего.
p99 = flats.per_m2.quantile(.99)
typical = flats.loc[flats.per_m2 <= p99, "per_m2"]
zones = flats.groupby("Okrug").agg(count=("Id", "size"), median_m2=("per_m2", "median"),
                                   mean_m2=("per_m2", "mean"), median_area=("Size", "median"))
zones = zones.sort_values("median_m2", ascending=False)
rooms = flats.groupby("Room").agg(count=("Id", "size"), price=("Price", "median"))
print(zones.round(1))

assert zones["count"].sum() == len(flats)
tables = {"zones": zones.round(2), "rooms": rooms.round(2), "missing": missing,
          "correlation": flats[["Room", "Size", "Price", "per_m2"]].corr().round(3)}
metrics = {"Объекты": len(flats), "Медиана за м²": flats.per_m2.median(),
           "Среднее за м²": flats.per_m2.mean(), "Среднее без верхнего 1%": typical.mean(),
           "Порог 99%": p99, "Лидер по медиане": zones.index[0]}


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
