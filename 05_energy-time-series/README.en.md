# Hourly load & forecasting

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Rolling hourly forecasts using a 24-hour lag achieve MAE 37.08 versus 42.53 for a 168-hour lag over the last 672 hours. Check other periods.

![Overview](reports/chart1.png)

## Run from the project folder in a Python 3.10 virtual environment

```sh
python -m pip install -r requirements.txt
python analysis.py
python charts.py
python tests/test_results.py
```

[Source](data/SOURCE.md) — data_power. Time series.csv from the AISchool coursework. Use an authorized local copy in data/ or Documents/AISchool. Original provenance and redistribution rights are unverified. PDF and Excel files are snapshots.

Recalculation requires a local CSV. See [source notes](data/SOURCE.md).
