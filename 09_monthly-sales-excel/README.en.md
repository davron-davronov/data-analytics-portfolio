# Monthly performance · Excel

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Profit rose from 406,935 in 2013 to 504,166 in 2014, while margin fell from 11.95% to 11.73%. Annual margin uses total profit divided by total sales. Currency is unspecified.

![Overview](reports/chart1.png)

## Run from the project folder in a Python 3.10 virtual environment

```sh
python -m pip install -r requirements.txt
python analysis.py
python charts.py
python tests/test_results.py
```

[Source](data/SOURCE.md) — Global_Superstore2.csv from the AISchool coursework. Use an authorized local copy in data/ or Documents/AISchool. Original provenance and redistribution rights are unverified. PDF and Excel files are snapshots.

Recalculation requires a local CSV. See [source notes](data/SOURCE.md).
