# E-commerce Funnel Analytics & Conversion Product Case Study

A product analytics and Tech PM case study using the REES46 cosmetics e-commerce event dataset (October 2019–February 2020). The project combines funnel analysis, seven-day cross-session purchase attribution, a focused Grattol product investigation, experiment planning, prioritisation, a PRD, and a clickable frontend prototype.

> **Status:** Historical observational analysis + interactive concept prototype. The feature has not shipped. No A/B test was run and no primary shopper interviews were completed.

## Interactive product prototype

- **[Open the Grattol Product Confidence Panel](https://id-preview--32699047-612c-4c85-9a67-d1988260b6d5.lovable.app)**
- [Open the Lovable editor](https://lovable.dev/projects/32699047-612c-4c85-9a67-d1988260b6d5)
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

These are observational differences; the cause is unknown. The proposal is a **Product Confidence Panel** with verified product details, reviews/photos where available, seller/provenance information only when verified, and transparent delivery/returns policies. It is a hypothesis to test, not an established fix.

## Experiment planning (not run)

A separate first-Grattol-view user cohort in the analysed category contained 21,018 users and 1,123 same-product purchases within seven days: a **5.34% user-level baseline**. This denominator is distinct from cart-to-purchase conversion.

A 20% relative MDE (approximately 5.34% to 6.41%) gives a planning estimate of 7,604 users per arm, 15,208 total. At the historical average of 4,204 eligible users/month, acquisition is approximately 3.6 months plus seven days for outcome maturation. This is a planning estimate, not a committed or completed test.

## Repository structure

```
.
├── README.md
├── .gitignore
├── requirements.txt
├── data/README.md
├── notebooks/01_product_analytics_case_study.ipynb
├── sql/
│   ├── 01_data_quality.sql
│   ├── 02_category_7d_attribution.sql
│   ├── 03_product_7d_attribution.sql
│   └── 04_grattol_user_cohort.sql
├── reports/
│   ├── PRD.md
│   ├── decision_memo.md
│   ├── methodology_and_findings.md
│   └── research_sources.md
├── prototype/README.md
└── frontend/                  # Lovable / React / TypeScript source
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

Open `notebooks/01_product_analytics_case_study.ipynb` and run from top to bottom. The notebook validates that all five source files are present. Raw CSVs are not committed.

**Reproducibility note:** The figures above are reported results from the original analysis. The final original SQL execution history was not preserved as a separate attachment; the SQL here documents an implementation of the described attribution rules. Re-run all five files before claiming independent reproduction.

## Limitations and evidence boundaries

- The dataset is historical (2019–2020), observational and may not represent current shopper behavior.
- A cart without a matched purchase is not necessarily an abandonment; substitute purchases, identity gaps, stock issues and tracking limitations may be missed.
- No root cause for the Grattol conversion gap is established.
- No primary interviews were completed; the survey received zero responses. No interview findings are claimed.
- Public studies are general category context, not evidence specific to the target products. Reddit posts are anecdotal.
- No current inventory, price, seller, review, shipping or returns integration is available.
- RICE inputs are illustrative planning assumptions.
- No feature was shipped and no experiment was run.

## Author

Teghvir Singh
