# Categorical feature preparation

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Training on 32,406 rows removed 5,891 missing values from 8,102 held-out rows. One-hot encoding gives 27 columns versus 7 for ordinal encoding. Model accuracy was not evaluated.

![Overview](reports/chart1.png)

## Run from the project folder in a Python 3.10 virtual environment

```sh
python -m pip install -r requirements.txt
python analysis.py
python charts.py
python tests/test_results.py
```

[Source](data/SOURCE.md) — Apartment Prices_train.csv from the AISchool coursework. Use an authorized local copy in data/ or Documents/AISchool. Original provenance and redistribution rights are unverified. PDF and Excel files are snapshots.

Recalculation requires a local CSV. See [source notes](data/SOURCE.md).
