# Order dispatch · SQL

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

1,292 of 1,349 Same Day orders shipped on the order date. The remaining 57 shipped the next day. Ship Date measures dispatch, not receipt. Open reports/dashboard.html offline.

![Overview](reports/chart1.png)

## Run from the project folder in a Python 3.10 virtual environment

```sh
python -m pip install -r requirements.txt
python analysis.py
python charts.py
python dashboard.py
python tests/test_results.py
```

[Source](data/SOURCE.md) — Global_Superstore2.csv from the AISchool coursework. Use an authorized local copy in data/ or Documents/AISchool. Original provenance and redistribution rights are unverified. PDF and Excel files are snapshots.

Recalculation requires a local CSV. See [source notes](data/SOURCE.md).
