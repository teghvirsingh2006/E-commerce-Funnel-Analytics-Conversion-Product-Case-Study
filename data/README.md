# Dataset setup

Raw REES46 CSV files and the working SQLite database are intentionally excluded from Git.

Download the five monthly CSV partitions from the [official REES46 cosmetics dataset page](https://data.rees46.com/datasets/cosmetics/) (or the [Kaggle mirror](https://www.kaggle.com/datasets/mkechinov/ecommerce-events-history-in-cosmetics-shop)) and put the decompressed files in `data/raw/`:

- `2019-Oct.csv`
- `2019-Nov.csv`
- `2019-Dec.csv`
- `2020-Jan.csv`
- `2020-Feb.csv`

The reproducible SQLite + pandas pipeline is `src/reproduce_analysis.py`. It reads the five source partitions in chunks, creates `data/analysis.sqlite`, applies the view-to-cart and seven-day purchase-attribution rules, and writes the analysis tables to `outputs/`.

From the repository root, run:

```bash
python -m pip install -r requirements.txt
python src/reproduce_analysis.py --data-dir data/raw --output-dir outputs --db-path data/analysis.sqlite
```

After the output CSVs are generated, open `notebooks/01_product_analytics_case_study.ipynb` to inspect the results. The notebook is not the full-data output-generation script.

The six query files in `sql/` are DuckDB-oriented definitions. They were not executed natively for the committed SQLite/pandas reproduction. To perform a separate native DuckDB validation after downloading the raw files, run:

```bash
python src/run_duckdb_validation.py
```

Compare the resulting `outputs/duckdb_validation/` tables with the committed SQLite/pandas outputs; investigate any mismatches before declaring engine parity. Do not commit raw customer-event files or the intermediate SQLite database.
