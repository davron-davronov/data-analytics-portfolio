from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
path = ROOT / "data" / "Apartment Prices_train.csv"
if not path.exists():
    path = Path.home() / "Documents" / "AISchool" / path.name
df = pd.read_csv(path, encoding="utf-8-sig", low_memory=False)
print("Размер таблицы", df.shape)

from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline

numbers = ["Room", "Size"]
categories = ["Balcony", "Walls", "Lift", "Okrug", "Age"]
X = df[numbers + categories].copy()
train, test = train_test_split(X, test_size=.2, random_state=42)

# Медианы и категории определяем только на обучающей выборке.
def transform(encoder):
    strings = make_pipeline(SimpleImputer(strategy="constant", fill_value="missing"), encoder)
    model = ColumnTransformer([
        ("num", SimpleImputer(strategy="median"), numbers),
        ("cat", strings, categories)])
    model.fit(train)
    return model

onehot = transform(OneHotEncoder(handle_unknown="ignore", sparse_output=False))
ordinal = transform(OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1))
encoded = onehot.transform(test)
compact = ordinal.transform(test)
print("Размеры результата", encoded.shape, compact.shape)

import numpy as np
novel = test.iloc[[0]].copy()
novel["Okrug"] = "UNSEEN_ZONE"
assert np.isfinite(onehot.transform(novel)).all()
assert np.isfinite(encoded).all() and np.isfinite(compact).all()
assert not train.index.intersection(test.index).size
widths = pd.DataFrame({"columns": [X.shape[1], compact.shape[1], encoded.shape[1]]},
                      index=["Исходные", "Ordinal", "One-hot"])
tables = {"width": widths, "empty": X.isna().sum().to_frame("empty"),
          "levels": train[categories].nunique().to_frame("levels")}
metrics = {"Обучение": len(train), "Проверка": len(test), "Столбцы One-hot": encoded.shape[1],
           "Столбцы Ordinal": compact.shape[1], "Пропуски до": int(test.isna().sum().sum()),
           "Пропуски после": int(np.isnan(encoded).sum())}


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
