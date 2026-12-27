# E-commerce order outcomes

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Home & Kitchen had 534 returns out of 12,864 delivered or returned orders (4.15%). Books had 4.00%. Check return reasons before acting.

![Overview](reports/chart1.png)

## Run from the project folder in a Python 3.10 virtual environment

```sh
python -m pip install -r requirements.txt
python analysis.py
python charts.py
python tests/test_results.py
```

[Source](data/SOURCE.md) — Amazon.csv from the AISchool coursework. Use an authorized local copy in data/ or Documents/AISchool. Original provenance and redistribution rights are unverified. PDF and Excel files are snapshots.

Recalculation requires a local CSV. See [source notes](data/SOURCE.md).
