# Methodology and findings

## Reproducing the outputs

From the repository root, place the five REES46 CSVs in `data/raw/` and run:

```bash
python src/reproduce_analysis.py --data-dir data/raw --output-dir outputs --db-path data/analysis.sqlite
```

The script uses pandas chunked CSV reads and SQLite tables for event, cart and purchase attribution. It writes the CSV tables and `analysis_manifest.json`. Raw input files and the working database are not stored in Git. The Jupyter notebook presents the resulting tables; it is not the underlying full-data generator. Native DuckDB execution remains a separate uncompleted parity check.

## Dataset and analysis units

Source: REES46 cosmetics-shop event history, October 2019–February 2020. Events include `view`, `cart`, `remove_from_cart` and `purchase`, with user, session, product, category, brand, price and timestamp fields.

**Reproduction status:** all five monthly files were processed on 23 December 2026. The reproduction used **Python sqlite3 + pandas** because DuckDB was unavailable. The SQLite implementation is now committed as `src/reproduce_analysis.py`. It reads the five source files in pandas chunks and produces the analysis tables in `outputs/`. The output-writing path was replayed against the prepared SQLite analysis database during packaging; nine pre-existing core output tables matched the committed CSVs exactly. That packaging check does not claim a clean-machine raw-file ingestion was independently completed at that time. The DuckDB SQL files were not executed natively in this run, so a DuckDB-enabled side-by-side engine-parity check remains. Full machine-readable results are committed under `outputs/`; see `reports/reproduction_audit.md`.

The source ends at `2020-02-29 23:59:59 UTC`; the seven-day matured-outcome cutoff is `2020-02-22 23:59:59 UTC`. Raw source CSVs and the SQLite database are excluded from Git.

The analyses use different denominators:
- **Product-session funnel:** a product viewed then carted in the same session.
- **Seven-day cart attribution:** same-user/same-product purchase within seven days, including cross-session purchases. Each purchase event is attributed to at most one latest eligible preceding cart; each cart can convert at most once.
- **User-level cohort:** first Grattol product view in the analysed category, with a same-product purchase within seven days.

These units are not interchangeable.

## Category-level result snapshot

| Category ID | Carted product-sessions | Purchases matched within 7 days | No matched purchase within 7 days | Matched purchase rate |
|---|---:|---:|---:|---:|
| 1487580005092295511 | 38,523 | 10,336 | 28,187 | 26.83% |
| 1487580007675986893 | 38,562 | 10,483 | 28,079 | 27.18% |

"No matched purchase" is not confirmed abandonment. Substitute products, identity gaps, stock issues, missing events and tracking gaps can remain unmatched.

## Focused Grattol comparison

| Metric | Target products 5885420 + 5885419 | Other Grattol products |
|---|---:|---:|
| Viewed product-sessions | 7,760 | 37,559 |
| Carted product-sessions | 819 | 4,825 |
| View-to-cart | 10.55% | 12.85% |
| Same-product purchases in 7 days | 156 | 1,218 |
| Cart-to-purchase | 19.05% | 25.24% |
| Matched cart removals | 194 | 1,059 |
| Cart-removal rate | 23.69% | 21.95% |
| Average cart price (dataset units) | 6.23 | 6.85 |

Price unit/currency metadata was not verified. Do not append a currency symbol.

## Monthly conversion comparison

| Month | Target Grattol | Other Grattol |
|---|---:|---:|
| 2019-10 | 19.27% (37/192) | 23.71% (235/991) |
| 2019-11 | 22.22% (66/297) | 27.39% (321/1,172) |
| 2019-12 | 16.29% (36/221) | 26.03% (215/826) |
| 2020-01 | 9.09% (2/22) | 25.23% (275/1,090) |
| 2020-02 | 17.24% (15/87) | 23.06% (172/746) |

January had only **22 eligible target cart product-sessions** and a much larger fall in target product exposure (see the diagnostic below). Monthly conversion estimates remain noisy, and the observational gap does not establish a causal diagnosis.

## Separate first-view user cohort (not the cart-stage test baseline)

First-Grattol-view cohort within category `1487580005092295511`:
- 21,018 users.
- 1,123 same-product purchases within seven days.
- 5.34% user-level same-product conversion.
- 4,204 average eligible users/month across five historical months.
- Target-first-view subgroup: 4,215 users, 162 same-product purchases, 3.84%.

This 5.34% metric must not be mixed with cart-to-purchase conversion (19.05%). The earlier experiment proposal based on this rate is withdrawn because it did not test the diagnosed cart-stage gap.

## Gap size and experiment feasibility

The reported target-product cart-to-purchase gap is **25.24% − 19.05% = 6.19 percentage points**. Applying the full gap to the 819 historical target cart sessions gives:

`819 × (0.2524 − 0.1905) ≈ 50.7`, or **about 51 additional matched purchases over five months**.

This is a gap-closure scenario, not a forecast, not a causal effect and not an expected impact of the proposed panel.

A direct test of the cart-stage problem would require a cart-stage intervention and user-level randomisation among target-product carts. The rough session-based two-proportion sensitivity below uses 5% two-sided alpha and 80% power:

| Relative lift over 19.05% | Treatment rate | Approx. sessions per arm | Total sessions | Months at 819 carts / 5 months |
|---|---:|---:|---:|---:|
| 10% | 20.95% | 6,922 | 13,844 | 84.5 |
| 15% | 21.90% | 3,131 | 6,262 | 38.2 |
| 20% | 22.86% | 1,791 | 3,582 | 21.9 |

These are optimistic session-level approximations, not a final power analysis. Repeated sessions per user and user-level assignment can reduce effective sample size and extend the duration. The two-SKU cart-stage test is not practical at the observed historical volume.

The Product Confidence Panel is a **pre-cart product-page intervention**. A stage-aligned test would use add-to-cart per eligible unique-user page exposure as the primary outcome and same-product purchase within seven days as a downstream secondary outcome. The baseline and sample size for that test must be recalculated from reproduced data. The 5.34% first-view user cohort is not a substitute.

## Product selection and January diagnostic

The original selection rationale for products `5885420` and `5885419` was not retained. A retrospective ranking of all Grattol products in the category, with at least 50 eligible cart sessions, uses a leave-one-out, volume-weighted peer conversion rate and multiplies the positive peer gap by eligible cart volume. The two products rank **#1 and #2** among **21 eligible SKUs**:

| Rank | Product | Carts | Purchases | Cart-to-purchase | Peer rate | Gap to peers | Gap-close scenario |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5885420 | 523 | 101 | 19.31% | 24.96% | −5.65 pp | 29.5 |
| 2 | 5885419 | 296 | 55 | 18.58% | 24.75% | −6.17 pp | 18.3 |
| 3 | 5885417 | 244 | 54 | 22.13% | 24.53% | −2.40 pp | 5.8 |

This supplies a transparent retrospective reason to retain the pair as the focused investigation. It does **not** prove that this was the original selection rationale.

The target product-pair's January drop is not just a low cart count. Combined January results, compared with the average of the other four months (user and session counts are deduplicated across the two target SKUs):

| Measure | January | Other-month average | Change |
|---|---:|---:|---:|
| Raw target SKU view events | 588 | 2,350.25 | −75.0% |
| Raw target SKU cart events | 135 | 1,238.50 | −89.1% |
| Target view product-sessions | 489 | 1,817.75 | −73.1% |
| Eligible target cart product-sessions | 22 | 199.25 | −89.0% |
| Distinct target-pair viewers (deduplicated across SKUs) | 365 | 1,484.50 | −75.4% |
| Distinct target-pair view sessions (deduplicated) | 457 | 1,826.00 | −75.0% |
| Distinct target-pair cart users (deduplicated) | 116 | 915.75 | −87.3% |
| Distinct target-pair cart sessions (deduplicated) | 118 | 985.00 | −88.0% |

In January, SKU 5885419 had 211 view product-sessions and 9 qualified carts; SKU 5885420 had 278 view product-sessions and 13 carts. Other Grattol generated 8,750 view product-sessions in January versus a 7,202.25 average over the other four months (+21.5%). Storewide events reached 4,264,752 versus a 4,107,022 other-month average (+3.8%); storewide views and carts were broadly stable. Average target cart-event price was approximately 6.27 in January and showed no conspicuous jump.

**Interpretation:** the fall is target-SKU-specific and includes product exposure, not just carts. That makes a storewide tracking outage unlikely and a cart-event-only tracking issue less persuasive. Stock/availability, merchandising visibility or demand, catalog changes and SKU-specific tracking remain plausible. The event data lacks stock snapshots, merchandising-position history, catalog-change logs and instrumentation-health logs, so this analysis cannot distinguish these explanations or prove a stockout. The target volume remained below earlier months in February (87 eligible carts, 1,119 product-session views).

## Evidence boundaries

1. **Observed REES46 data:** conversion and event patterns under the rules above.
2. **External research:** general context about beauty/e-commerce shopping.
3. **Public Reddit discussions:** anecdotal, not representative.
4. **Hypotheses:** information/trust improvements may help; the cause has not been established.

No primary shopper interviews were completed. No causal claim, shipped feature or completed experiment is made.


## Product recommendation aligned to the observed funnel stage

The measured target-vs-peer difference is **cart-to-purchase** (19.05% vs 25.24%), so the lead recommendation is now to validate a **Cart Clarity Summary** at the cart stage. It would present current delivery fee/timing, approved item-level return conditions and a checkout-reconciled payable total, with explicit unavailable states whenever a reliable source is missing.

This is a stage-aligned hypothesis, not a root-cause finding. REES46 contains no delivery fees, delivery estimates, return-policy fields, cart-page exposure or checkout-start events. The next step is 5–8 real shopper interviews/usability sessions plus an audit of current fulfilment, returns and checkout data dependencies. No primary interviews were completed and no experiment was run.

The Product Confidence Panel is retained as a **secondary, pre-cart** hypothesis. It could be assessed on add-to-cart per eligible product-page exposure. Both measured stages are lower for the target pair; the relative gap is larger at cart-to-purchase (about 25%) than at view-to-cart (about 18%), which is why Cart Clarity is the first validation hypothesis. Do not conflate the two concepts or their metrics. See [PRD](PRD.md) and [decision memo](decision_memo.md).
