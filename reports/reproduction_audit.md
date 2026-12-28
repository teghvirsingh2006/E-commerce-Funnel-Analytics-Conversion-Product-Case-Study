# Full-data reproduction audit

**Run date:** 23 December 2026  
**Source period:** 1 October 2019–29 February 2020  
**Input files:** `2019-Oct.csv`, `2019-Nov.csv`, `2019-Dec.csv`, `2020-Jan.csv`, `2020-Feb.csv`

## Execution and reproducibility status

All five monthly CSVs were present, extracted and processed. The ZIP archive passed an integrity check. The reported analysis was reproduced with **Python sqlite3 + pandas**. DuckDB was not available in the execution environment. The SQLite implementation mirrors the repository's seven-day cart-matching definitions and produces the committed tables under `outputs/`.

**Engine caveat:** the DuckDB SQL files in `sql/` were not executed natively in this run. Their logic was mirrored in SQLite, and the main historical headline metrics reproduced exactly. The DuckDB-oriented SQL definitions remain unexecuted; native DuckDB use and engine parity are not claimed. Raw CSVs and the intermediate SQLite database are intentionally not committed.

The source ends at **2020-02-29 23:59:59 UTC**. Only events through **2020-02-22 23:59:59 UTC** can receive a full seven-day follow-up. The attribution unit is a first cart per same-user/session/product/category after a same-session view; same-user/same-product purchases within seven days are credited to the latest eligible preceding cart. Each cart is counted as converted at most once. No matched purchase is not equivalent to abandonment.

## Committed reproduction code

The SQLite/pandas output-generation implementation is now included at `src/reproduce_analysis.py`. It reads the five source CSVs in chunks with pandas, inserts the two analysed product categories into a SQLite working database, builds view/cart and seven-day purchase-attribution tables, then writes the analysis CSVs and manifest under `outputs/`.

Run from the repository root after downloading the five raw files to `data/raw/`:

```bash
python src/reproduce_analysis.py --data-dir data/raw --output-dir outputs --db-path data/analysis.sqlite
```

The packaging validation replayed the script's output-writing path against the prepared SQLite analysis database. Nine pre-existing core output tables matched the committed CSV versions exactly. The script also writes the cross-SKU-deduplicated January activity/comparison files and storewide monthly event volumes. This is an output-writer parity check on the prepared database; it is **not** a claim that a fresh clean-machine raw-file ingestion was independently completed during packaging. The raw files and database remain excluded from Git.

### Smoke-test coverage

A standard-library `unittest` smoke test is committed at `tests/test_reproduce_analysis_smoke.py`. It creates five tiny synthetic monthly CSVs, runs `src/reproduce_analysis.py` end-to-end, checks that all 13 expected CSV tables and the manifest are written, and verifies a small known cart/purchase count. Run it with:

```bash
python -m unittest discover -s tests
```

This validates the pipeline mechanics on synthetic data only. It does not replace running the pipeline on the full REES46 source files or validating the final metrics independently.

## Dataset quality

| Measure | Reproduced value |
|---|---:|
| Events | 20,692,840 |
| Unique users | 1,639,358 |
| Unique sessions | 4,535,941 |
| Unique products | 54,571 |
| Views | 9,657,821 |
| Cart events | 5,768,333 |
| Remove-from-cart events | 3,979,679 |
| Purchase events | 1,287,007 |
| Monthly source files | 5 |

The monthly event totals are committed in `outputs/dataset_quality_by_month.csv`. Deduplicated user/session activity across both target SKUs is in `outputs/target_pair_monthly_raw_activity.csv`; this avoids summing per-SKU distinct-user counts and double-counting people who interacted with both products.

## Category-level seven-day attribution

| Category ID | Eligible carted product-sessions | Matched purchases | No matched purchase | Matched purchase rate |
|---|---:|---:|---:|---:|
| 1487580005092295511 | 38,523 | 10,336 | 28,187 | 26.83% |
| 1487580007675986893 | 38,562 | 10,483 | 28,079 | 27.18% |

These figures reproduce the previously reported category totals exactly.

## Grattol comparison

| Metric | Target SKUs 5885420 + 5885419 | Other Grattol |
|---|---:|---:|
| Viewed product-sessions | 7,760 | 37,559 |
| Eligible carted product-sessions | 819 | 4,825 |
| View-to-cart | 10.55% | 12.85% |
| Matched same-product purchases within 7 days | 156 | 1,218 |
| Cart-to-purchase | 19.05% | 25.24% |
| Matched cart removals | 194 | 1,059 |
| Cart-removal rate | 23.69% | 21.95% |
| Average cart price (currency/unit unspecified) | 6.23 | 6.85 |

The reported conversion gap is **6.19 percentage points**. Closing the full gap on 819 historical target carts would correspond to roughly **51 additional matched purchases over five months**. This is a gap-closure scenario only, not a forecast, recoverable-demand estimate or expected effect of the panel.

### Historical price comparison

The source event table includes a `price` column. The monthly funnel output aggregates cart-event price to a cart product-session average and then reports the group mean:

| Month | Target pair avg. cart price | Other Grattol avg. cart price | Target minus peers |
|---|---:|---:|---:|
| 2019-10 | 6.27 | 6.90 | −0.63 |
| 2019-11 | 6.16 | 6.79 | −0.63 |
| 2019-12 | 6.27 | 6.79 | −0.52 |
| 2020-01 | 6.27 | 6.86 | −0.59 |
| 2020-02 | 6.27 | 6.90 | −0.63 |

At the individual-SKU/raw-cart-event level, the average recorded price for SKU 5885419 ranged from about 6.17 to 6.27 across the five months; SKU 5885420 ranged from about 6.14 to 6.27. There is no material upward price movement in these event averages during the period.

The target pair was approximately 9.1% lower than the broad other-Grattol average over the full period. The peer group contains a mix of products, however, so this is not a matched price comparison or a causal price-elasticity analysis. The dataset provides no currency/unit metadata; do not append a currency symbol or interpret these numbers as current catalogue prices.

### Exploratory significance check

For the headline comparison (156/819 target product-sessions versus 1,218/4,825 other-Grattol product-sessions), the two-sided pooled two-proportion z-test gives **z = −3.82, p = 0.00013**. The approximate 95% Wald confidence interval for the target-minus-peer rate difference is **−9.15 to −3.24 percentage points**.

This is an unadjusted test that treats carted product-sessions as independent Bernoulli observations. It does not account for repeat sessions by the same user, and it is not a causal test. Treat it as an exploratory indication of a difference, not confirmatory user-level significance. A user-clustered bootstrap or a deduplicated user-level sensitivity analysis would be needed before stronger inferential language.

## Seven-day substitution check

The substitution analysis uses the same eligible Grattol carted product-session cohort: 819 carts for SKUs 5885420 and 5885419, and 4,825 carts for other Grattol products in category `1487580005092295511`. Each cart is classified from purchases by the same user in its own next-seven-day window, including later sessions. Outcome precedence is same product; otherwise another Grattol product in the same category; otherwise another product; otherwise no purchase. The two target SKUs remain separate product IDs, so a purchase of the other target SKU is classified as another Grattol product.

| Outcome | Target SKUs | Other Grattol |
|---|---:|---:|
| Same product | 160 / 819 = 19.54% | 1,257 / 4,825 = 26.05% |
| Another Grattol product in same category | 70 / 819 = 8.55% | 293 / 4,825 = 6.07% |
| Other product | 104 / 819 = 12.70% | 532 / 4,825 = 11.03% |
| Bought nothing | 485 / 819 = 59.22% | 2,743 / 4,825 = 56.85% |

The target carts' alternative-Grattol share is 2.47 pp higher. A 10,000-resample user-cluster bootstrap gives a 95% interval of +0.52 to +4.60 pp for that difference. The bought-nothing difference is +2.37 pp, with a user-cluster bootstrap interval of −1.48 to +6.10 pp. Direct switching between the two target SKUs occurred in 15/819 target carts (1.83%): 5 from 5885419 to 5885420 and 10 from 5885420 to 5885419.

**Attribution distinction:** the substitution check assigns an outcome per cart's own look-forward window. Windows can overlap, so one purchase may appear in more than one cart window. This is why the same-product outcome count is 160/819 here, versus 156/819 in the main funnel, which assigns each purchase once to the latest eligible preceding same-user/same-product cart. Do not interchange the two rates. The modest increase in other-Grattol purchases does not show that target-pair switching explains most of the gap; Cart Clarity remains a hypothesis to validate, with comparison/variant-selection a competing question for shopper research. See [the substitution analysis](substitution_analysis.md) for definitions and output files.

## Why these two products? Retrospective all-SKU ranking

A retrospective ranking of all Grattol SKUs in category `1487580005092295511`, including products with at least 50 eligible carted product-sessions, uses a leave-one-out, volume-weighted peer conversion rate. The score is the positive conversion gap to peers multiplied by that SKU's eligible cart volume.

| Rank | Product ID | Carts | Matched purchases | Cart-to-purchase | Leave-one-out peer rate | Gap to peers | Gap-close scenario |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5885420 | 523 | 101 | 19.31% | 24.96% | −5.65 pp | 29.5 |
| 2 | 5885419 | 296 | 55 | 18.58% | 24.75% | −6.17 pp | 18.3 |
| 3 | 5885417 | 244 | 54 | 22.13% | 24.53% | −2.40 pp | 5.8 |

There are **21 eligible SKUs**. The two existing target products rank **#1 and #2** under this retrospective rule, with a material score separation from #3. This supplies an objective retrospective selection rationale. It does **not** prove that this ranking was the original rationale when the products were first selected.

## January 2020 anomaly: product-specific exposure collapse, not a storewide outage

The combined target-product January numbers are sharply lower than the average of the other four months:

| Measure | January | Average of other 4 months | Difference |
|---|---:|---:|---:|
| Raw target SKU view events | 588 | 2,350.25 | −75.0% |
| Raw target SKU cart events | 135 | 1,238.50 | −89.1% |
| Target view product-sessions | 489 | 1,817.75 | −73.1% |
| Eligible target cart product-sessions | 22 | 199.25 | −89.0% |
| Distinct target-pair viewers (deduplicated across both SKUs) | 365 | 1,484.50 | −75.4% |
| Distinct target-pair view sessions (deduplicated) | 457 | 1,826.00 | −75.0% |
| Distinct target-pair cart users (deduplicated) | 116 | 915.75 | −87.3% |
| Distinct target-pair cart sessions (deduplicated) | 118 | 985.00 | −88.0% |

Meanwhile, January **other-Grattol view product-sessions were 8,750**, versus an average of 7,202.25 across the other four months (+21.5%). Storewide events were **4,264,752**, versus an average of 4,107,022 (+3.8%); storewide views and carts were also broadly stable.

At SKU level, January had:
- SKU 5885419: 211 eligible view product-sessions, 9 qualified carts, 0 matched purchases.
- SKU 5885420: 278 eligible view product-sessions, 13 qualified carts, 2 matched purchases.

The price signal does not show a conspicuous jump: the average cart-event price for both target SKUs was approximately 6.27 in January (currency/unit metadata is unspecified).

**Interpretation:** this is a target-SKU-specific fall in product exposure and cart activity, not evidence of a platform-wide tracking outage. Because product views and distinct viewers also fall, a cart-event-only tracking failure is not the strongest explanation. Potential explanations include product availability/stock, merchandising visibility or demand, catalog/assortment changes, or SKU-specific tracking. The source data contains no inventory snapshots, listing-position history, catalog-change log or instrumentation-health logs. Therefore it **cannot distinguish stockout from visibility/demand or SKU-specific tracking**, and it does not prove any one cause. The decline also persists partly into February (87 eligible target carts and 1,119 target view product-sessions).

## Experiment implication

The Product Confidence Panel is a **pre-cart** product-page intervention. If later tested, its primary metric should be add-to-cart per eligible unique-user page exposure, with seven-day same-product purchase as a downstream secondary outcome; its baseline and power must be recalculated from a stage-matched population.

The diagnosed difference is **cart-to-purchase**. A direct test would need a cart-stage intervention. A rough session-based 20% relative lift scenario from 19.05% to 22.86% needs approximately 1,791 sessions per arm / 3,582 total; at 819 target carts over five months, that is around 21.9 months before seven-day maturation. This is an optimistic lower bound because repeat sessions reduce the efficiency of user-level randomisation. No A/B test is approved or run.

## Files

- Machine-readable tables: `outputs/*.csv`
- Manifest: `outputs/analysis_manifest.json`
- DuckDB-oriented query definitions: `sql/02_category_7d_attribution.sql`, `sql/03_grattol_funnel_comparison.sql`, `sql/04_grattol_user_cohort.sql`, `sql/05_grattol_product_selection_ranking.sql`, `sql/06_january_diagnostic.sql`
- The native DuckDB SQL statements still require direct execution in a DuckDB-enabled environment for engine parity validation.
- SQLite/pandas output runner: `src/reproduce_analysis.py`.
