# Methodology and findings

## Dataset and analysis units

Source: REES46 cosmetics-shop event history, October 2019–February 2020. Events include `view`, `cart`, `remove_from_cart` and `purchase`, with user, session, product, category, brand, price and timestamp fields.

**Reproduction status:** the notebook has no saved execution outputs. The current local archive was incomplete (October truncated; January and February absent), so the reported figures below have not been independently reproduced from all five files in this revision. SQL is now versioned in the repository; run every query on the complete five-file set before treating the values as verified.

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

January has only 22 target cart sessions and is noisy. The gap is descriptive; no causal diagnosis is established.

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

The original selection rationale for products `5885420` and `5885419` was not retained as an executable ranking query. `sql/05_grattol_product_selection_ranking.sql` now ranks all Grattol products in the category against a leave-one-out, volume-weighted peer conversion baseline, with a minimum 50 eligible cart-session threshold. The ranking has not been run on all five source files; do not claim the two target IDs are top-ranked until its output is inspected.

Reported target cart sessions were 192, 297, 221, **22**, and 87 by month. January is an anomaly worth investigating. `sql/06_january_diagnostic.sql` compares each target SKU's views, carts, event counts, distinct users/sessions and cart-event price with other Grattol and storewide event activity. The event data contains no stock snapshots or inventory-status field, so it cannot prove a stockout. Stable views with fewer carts could indicate product availability or add-to-cart tracking; falling views and carts together could indicate visibility or demand; a storewide fall in cart events could indicate instrumentation. Those patterns are leads, not proof. The query remains unexecuted pending all five files.

## Evidence boundaries

1. **Observed REES46 data:** conversion and event patterns under the rules above.
2. **External research:** general context about beauty/e-commerce shopping.
3. **Public Reddit discussions:** anecdotal, not representative.
4. **Hypotheses:** information/trust improvements may help; the cause has not been established.

No primary shopper interviews were completed. No causal claim, shipped feature or completed experiment is made.
