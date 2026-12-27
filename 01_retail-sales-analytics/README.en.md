# Retail profitability

[Русский](README.md) · [Python](analysis.py) · [Notebook](analysis.ipynb) · [Report in Russian](reports/analysis.pdf)

Tables lost 64,083.39 on sales of 757,041.92. Check costs and discounts. Order IDs repeat across buyers, so the grouping key includes buyer and date.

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
