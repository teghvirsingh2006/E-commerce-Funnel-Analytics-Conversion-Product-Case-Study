# E-commerce Funnel Analytics & Conversion Product Case Study

A product analytics and Tech PM case study using the REES46 cosmetics e-commerce event dataset (October 2019–February 2020). The project combines a committed SQLite/pandas reproduction pipeline, funnel analysis, seven-day cross-session purchase attribution, a focused Grattol product investigation, a product-page confidence-panel concept, a separate cart-stage clarity hypothesis, experiment planning, prioritisation, a PRD and a clickable frontend prototype.

> **Status:** Historical observational analysis + interactive concept prototype. The feature has not shipped. No A/B test was run and no primary shopper interviews were completed.

## Interactive product prototype

- **[Open the Grattol Product Confidence Panel](https://id-preview--32699047-612c-4c85-9a67-d1988260b6d5.lovable.app)**
- Full React/TypeScript source is included under `frontend/`.

The prototype is frontend-only. Cart, save and event-log interactions use simulated local state. It does not connect to a production store, REES46, analytics, payments or live product services.

## Executive summary

Two large categories contained substantial volumes of carted product-sessions without a matched same-user/same-product purchase within seven days. These are **not confirmed abandoned carts, lost revenue or recoverable sales**.

The focused investigation compares Grattol products `5885420` and `5885419` in category `1487580005092295511`:

| Metric | Target products | Other Grattol products |
|---|---:|---:|
| Carted product-sessions | 819 | 4,825 |
| Purchases matched within 7 days | 156 | 1,218 |
| Cart-to-purchase rate | **19.05%** | **25.24%** |
| View-to-cart rate | 10.55% | 12.85% |
| Matched cart-removal rate | 23.69% | 21.95% |

These are observational differences; the cause is unknown. Closing the full 6.19 percentage-point gap on the 819 target cart sessions would correspond to approximately **51 additional matched purchases over five months** (819 × [25.24% − 19.05%]). This is a gap-closure scenario, not a forecast or evidence that the panel would cause those purchases. The Product Confidence Panel remains a pre-cart concept; because it appears before cart, it does not directly test the cart-to-purchase gap. A separate Cart Clarity Summary is now documented and represented in the prototype cart drawer as a cart-stage hypothesis: show a live delivery quote/timing, current returns eligibility and a reconciled payable total. This is not a proven root cause or measured solution; the historical dataset contains no delivery-fee, delivery-estimate, returns-policy or cart-page exposure fields.

## Experiment decision: do not approve a test yet

The earlier proposal used a first-view, all-Grattol user-level purchase baseline (5.34%) to plan a test, even though the diagnosed difference is cart-to-purchase on two products. Those are different populations, funnel stages and denominators. The old 20% relative MDE / 7,604-per-arm plan is therefore withdrawn.

A product-page panel should be evaluated first on add-to-cart per eligible first product-page exposure, with same-product purchase within seven days as a downstream secondary outcome. Its baseline and sample size must be recalculated from reproduced event data. That test would assess the panel's pre-cart effect, not explain the target products' post-cart conversion gap.

A direct test of the diagnosed cart-stage gap would evaluate the Cart Clarity Summary, randomised at user level among eligible target-product carts. A rough session-based two-proportion calculation for a 20% relative lift from 19.05% to 22.86% needs about 1,791 sessions per arm (3,582 total). At the historical 819 target cart sessions over five months, that is about 21.9 months before seven-day maturation. This is an optimistic lower bound: repeated sessions per user and user-level randomisation could make it longer. Do not run this test without fresh traffic and unique-user checks.

**Complete project walkthrough:** [reports/project_writeup.md](reports/project_writeup.md) explains the problem framing, dataset, attribution logic, findings, SKU ranking, January diagnostic, prototype implementation, experiment decision, limitations and next steps.

## Repository structure

```
.
├── README.md
├── .gitignore
├── requirements.txt
├── data/README.md
├── notebooks/01_product_analytics_case_study.ipynb
├── outputs/                  # Reproduced CSV tables and manifest
├── sql/
│   ├── 01_data_quality.sql
│   ├── 02_category_7d_attribution.sql
│   ├── 03_grattol_funnel_comparison.sql
│   ├── 04_grattol_user_cohort.sql
│   ├── 05_grattol_product_selection_ranking.sql
│   └── 06_january_diagnostic.sql
├── reports/
│   ├── PRD.md
│   ├── decision_memo.md
│   ├── methodology_and_findings.md
│   ├── reproduction_audit.md
│   ├── project_writeup.md
│   └── research_sources.md
├── src/reproduce_analysis.py   # SQLite + pandas pipeline that generates outputs/*.csv
├── tests/test_reproduce_analysis_smoke.py # Synthetic end-to-end CLI smoke test
├── src/run_duckdb_validation.py
├── prototype/README.md
└── frontend/                  # Lovable / React / TypeScript source
```

## Reproduce the analysis

Download the five monthly files from the [official REES46 cosmetics dataset page](https://data.rees46.com/datasets/cosmetics/) or the [Kaggle mirror](https://www.kaggle.com/datasets/mkechinov/ecommerce-events-history-in-cosmetics-shop), then place them in `data/raw/`:

- `2019-Oct.csv`
- `2019-Nov.csv`
- `2019-Dec.csv`
- `2020-Jan.csv`
- `2020-Feb.csv`

Install dependencies:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests
```

The test uses a small synthetic fixture to smoke-test the CLI and output bundle; it does not validate the historical REES46 figures.

**The code that generates the output tables is `src/reproduce_analysis.py`.** After placing all five source CSVs in `data/raw/`, run:

```bash
python src/reproduce_analysis.py --data-dir data/raw --output-dir outputs --db-path data/analysis.sqlite
```

This script uses pandas to read the large CSV files in chunks and Python's built-in `sqlite3` to build the working database, construct eligible view/cart cohorts, attribute same-user/same-product purchases within seven days, and write the CSV tables plus `outputs/analysis_manifest.json`. The raw monthly CSVs and working SQLite database are intentionally not committed.

Then open `notebooks/01_product_analytics_case_study.ipynb` to inspect and explore the saved outputs. The notebook is a presentation/analysis layer; it is not the script that originally generated the full tables.

**Reproducibility note:** the five-file analysis used Python `sqlite3` + pandas. During packaging, the output-writing path was replayed against the prepared SQLite analysis database; nine existing core CSVs matched the committed versions exactly, while the script also generates the cross-SKU-deduplicated January comparison and storewide monthly volume table. A clean full re-ingestion on a separate machine has not been independently verified in this packaging step. DuckDB was unavailable during the original run, so the DuckDB SQL files were not executed natively; use `python src/run_duckdb_validation.py` in a DuckDB-enabled environment for a separate parity bundle. Native DuckDB parity remains unverified. Full details and caveats are in [reports/reproduction_audit.md](reports/reproduction_audit.md).

## Limitations and evidence boundaries

- The dataset is historical (2019–2020), observational and may not represent current shopper behavior.
- A cart without a matched purchase is not necessarily an abandonment; substitute purchases, identity gaps, stock issues and tracking limitations may be missed.
- The retrospective ranking places SKUs `5885420` and `5885419` first and second among 21 eligible Grattol products under a leave-one-out peer-gap score; this is a retrospective selection rationale, not evidence it was the original reason for selection.
- January target-SKU view and cart activity fell sharply while other Grattol and storewide activity remained stable. This argues against a platform-wide tracking outage, but the event data has no inventory, merchandising or instrumentation logs, so it cannot distinguish stockout, product visibility/demand, catalog changes or SKU-specific tracking.
- No primary interviews were completed; the survey received zero responses. No interview findings are claimed.
- Public studies are general category context, not evidence specific to the target products. Reddit posts are anecdotal.
- No current inventory, price, seller, review, shipping or returns integration is available.
- RICE inputs are illustrative planning assumptions. The two-SKU gap-close scenario is about 51 purchases across five months, not an expected uplift.
- No feature was shipped and no experiment was run.

## Author

Teghvir Singh
