# Reproduced analysis outputs

These CSVs represent the five REES46 cosmetics event partitions:
`2019-Oct.csv`, `2019-Nov.csv`, `2019-Dec.csv`, `2020-Jan.csv`, and `2020-Feb.csv`.

## How the tables are generated

The source script is `src/reproduce_analysis.py`. It uses pandas for chunked CSV ingestion and Python's built-in `sqlite3` for the working analysis database and event attribution. Run it from the repository root after downloading the five raw partitions into `data/raw/`:

```bash
python src/reproduce_analysis.py --data-dir data/raw --output-dir outputs --db-path data/analysis.sqlite
```

The script creates or replaces the CSV tables and `analysis_manifest.json` under this directory. The raw files and working SQLite database are excluded from Git. The notebook reads the generated output tables; it is not the underlying data-generation script.

**Validation note:** during packaging, the output writer was replayed against the prepared SQLite analysis database. Nine previously committed core output tables matched the regenerated versions exactly. The script also generates pair-level January deduplicated activity, the January-vs-other-month comparison and storewide monthly event counts. A fresh clean-machine ingestion has not been independently verified in this packaging step.

For a quick mechanics check without downloading the full dataset, run the synthetic CLI smoke test:

```bash
python -m unittest discover -s tests
```

It verifies the runner creates the expected output bundle from a small five-file fixture. Its synthetic counts are not evidence for the historical findings.

## Engine caveat

The SQL files in `sql/` are written for DuckDB, but DuckDB was unavailable during the original reproduction. Native DuckDB execution and row-level engine parity are **not yet verified**. To produce an independent DuckDB bundle after downloading the source partitions, run `python src/run_duckdb_validation.py`; it writes to `outputs/duckdb_validation/` without overwriting the committed SQLite/pandas outputs.

The source ends at **2020-02-29 23:59:59 UTC**. The latest eligible cart/view timestamp for a complete seven-day follow-up is **2020-02-22 23:59:59 UTC**.

## Key reproduced results

- 20,692,840 source events across five files.
- 1,639,358 unique users; 4,535,941 unique sessions; 54,571 unique products.
- Category `1487580005092295511`: 38,523 eligible carted product-sessions; 10,336 matched purchases (26.83%).
- Category `1487580007675986893`: 38,562 eligible carted product-sessions; 10,483 matched purchases (27.18%).
- Target Grattol SKUs 5885420 and 5885419: 819 eligible cart product-sessions; 156 same-product purchases matched within seven days (19.05%). Other Grattol: 4,825 carts; 1,218 matched purchases (25.24%).
- Retrospective ranking places SKU 5885420 first and SKU 5885419 second among 21 Grattol SKUs with at least 50 eligible carts, using a leave-one-out volume-weighted peer benchmark.
- `grattol_significance_check.csv` records an exploratory two-sided pooled two-proportion z-test for the target-vs-other-Grattol cart-to-purchase comparison. It assumes independent product-sessions and is not user-cluster-adjusted.
- Historical cart price is available in the event data. The monthly funnel output shows target-pair mean cart prices of 6.16–6.27 versus 6.79–6.90 for other Grattol; currency/unit metadata is unspecified.
- The seven-day substitution check classifies each eligible cart as same-product purchase, another Grattol product in the category, another product, or no purchase. The target-pair alternative-Grattol share is 8.55% vs 6.07% for other Grattol; only 15/819 target carts switched directly between the two target SKUs. See `reports/substitution_analysis.md`.
- `grattol_substitution_user_cluster_bootstrap.csv` contains 10,000-resample user-cluster intervals for the four share differences. Per-cart look-forward windows may overlap; these are not exclusive purchase-attribution counts.
- January pair-level metrics deduplicate users and sessions across both target SKUs. January had 22 eligible target cart product-sessions versus an average 199.25 in the other four months.
- January other-Grattol view product-sessions were 8,750 versus an average of 7,202.25 in the other four months (+21.5%); storewide event volume was 4,264,752 versus 4,107,022 (+3.8%).

**Interpretation limits:** a cart without a matched purchase is not confirmed abandonment. The approximately 51-purchase full-gap-closure arithmetic is a descriptive scenario, not expected or causal uplift. The January diagnostic does not prove stockout, merchandising change or tracking failure.

## Product-stage decision

The Product Confidence Panel is a pre-cart product-page hypothesis. A separate Cart Clarity Summary is proposed in the cart to test whether verified delivery-cost/timing and returns-policy information can reduce uncertainty after add-to-cart. REES46 has no shipping, delivery, returns-policy or cart-page exposure fields, so the cart-stage idea is a hypothesis rather than a data-proven cause. No feature has shipped and no A/B test has run.
