# E-commerce Funnel Analytics & Conversion Product Case Study

A product analytics and Tech PM case study using the REES46 cosmetics e-commerce event dataset (October 2019–February 2020). The work combines funnel analysis, seven-day cross-session purchase attribution, a focused Grattol product investigation, a proposed experiment, prioritisation, a PRD and a clickable frontend prototype.

> **Project status:** Historical observational analysis + interactive concept prototype. The feature has not shipped and no A/B test or primary shopper interviews were completed.

## Product prototype

- **[Open the clickable Grattol Product Confidence Panel](https://id-preview--32699047-612c-4c85-9a67-d1988260b6d5.lovable.app)**
- [Open the Lovable editor](https://lovable.dev/projects/32699047-612c-4c85-9a67-d1988260b6d5)

The prototype source is included under `frontend/`. It is a frontend-only concept; cart/save/event-log interactions use local simulated state. It is not connected to a production store, REES46, analytics, payments or live product services.

## Executive summary

Two large categories contained high volumes of carted product-sessions without a matched same-user/same-product purchase within seven days. These unmatched sessions are **not confirmed abandoned carts, lost revenue or recoverable sales**.

The focused investigation compares Grattol products `5885420` and `5885419` in category `1487580005092295511`:

| Metric | Target products | Other Grattol products |
|---|---:|---:|
| Carted product-sessions | 819 | 4,825 |
| Purchases matched within 7 days | 156 | 1,218 |
| Cart-to-purchase rate | **19.05%** | **25.24%** |
| View-to-cart rate | 10.55% | 12.85% |
| Matched cart-removal rate | 23.69% | 21.95% |

These are observational differences; the cause is unknown. The proposal is a **Product Confidence Panel** with verified product details, reviews/photos where available, seller/provenance information only when verified, and transparent delivery/returns policies. It is a hypothesis to test, not an established fix.

## Experiment planning (not run)

A separate first-Grattol-view user cohort in the analysed category contained 21,018 users and 1,123 same-product purchases within seven days: a **5.34% user-level baseline**. This denominator is distinct from cart-to-purchase conversion.

A 20% relative MDE (approximately 5.34% to 6.41%) yields a planning estimate of 7,604 users per arm, 15,208 total. At the historical average of 4,204 eligible users/month, that is approximately 3.6 months plus seven days for outcome maturation. This is a planning estimate, not a committed or completed test.

## Repository structure

```
.
├── README.md
├── .gitignore
├── requirements.txt
├── data/README.md                 # how to obtain and place raw CSVs
├── notebooks/                     # analysis notebook
├── sql/                            # DuckDB analysis queries
├── reports/
│   ├── PRD.md
│   ├── decision_memo.md
│   ├── methodology_and_findings.md
│   └── research_sources.md
└── frontend/                       # Lovable / React / TypeScript prototype source
```

## Reproduce the analysis

Download the five monthly files from the [REES46 cosmetics-shop dataset on Kaggle](https://www.kaggle.com/datasets/mkechinov/ecommerce-events-history-in-cosmetics-shop), then place them in `data/raw/`:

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
```

Run `notebooks/01_product_analytics_case_study.ipynb` from top to bottom. The notebook checks that all five source files are present. Raw CSVs are not committed.

**Reproducibility note:** The numbers above are results reported during the original analysis. The final original SQL execution history was not preserved as a separate attachment; the repository queries document the intended attribution rules. Re-run the analysis against all five raw files before claiming independent reproduction.

## Important limitations

- The dataset is historical (2019–2020), observational and may not represent current shopper behavior.
- A cart without a matched purchase is not necessarily an abandonment; substitute purchases, identity gaps, stock issues and tracking limitations may be missed.
- No root cause for the Grattol conversion gap is established.
- No primary interviews were completed; the survey received zero responses. No interview findings are claimed.
- Public studies provide general category context, not evidence specific to the target products. Reddit threads are anecdotal.
- No current inventory, price, seller, review, shipping or returns integration is available.
- RICE inputs are illustrative planning assumptions, not calibrated estimates.
- No feature was shipped and no experiment was run.

## Author

Teghvir Singh
