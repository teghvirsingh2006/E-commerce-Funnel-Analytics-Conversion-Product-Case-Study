# Dataset setup

Raw REES46 CSV files are intentionally excluded from Git.

Download the five monthly CSV partitions from the [official REES46 cosmetics dataset page](https://data.rees46.com/datasets/cosmetics/) (or the [Kaggle mirror](https://www.kaggle.com/datasets/mkechinov/ecommerce-events-history-in-cosmetics-shop)) and put the decompressed files in `data/raw/`:

- `2019-Oct.csv`
- `2019-Nov.csv`
- `2019-Dec.csv`
- `2020-Jan.csv`
- `2020-Feb.csv`

The notebook and SQL expect these original names. Do not commit raw customer-event data.


The notebook checks for all five files and currently has no committed execution outputs. Run every cell only after all five files are present; do not use an incomplete archive to report five-month results.