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

## User-level baseline for experiment planning

First-Grattol-view cohort within category `1487580005092295511`:
- 21,018 users.
- 1,123 same-product purchases within seven days.
- 5.34% user-level same-product conversion.
- 4,204 average eligible users/month across five historical months.
- Target-first-view subgroup: 4,215 users, 162 same-product purchases, 3.84%.

This 5.34% metric must not be mixed with cart-to-purchase conversion (19.05%).

## Experiment planning scenario

| Input | Value |
|---|---:|
| Control baseline | 5.34% |
| Relative MDE | 20% |
| Treatment target | 6.41% |
| Alpha | 5%, two-sided |
| Power | 80% |
| Sample per arm | 7,604 |
| Total | 15,208 |
| Historical eligible traffic | 4,204 users/month |
| Estimated run duration | 3.6 months |
| Outcome maturation | +7 days |

This is a normal-approximation planning estimate, not a guaranteed duration or a test that has run. Revalidate current eligible traffic and instrumentation.

## Evidence boundaries

1. **Observed REES46 data:** conversion and event patterns under the rules above.
2. **External research:** general context about beauty/e-commerce shopping.
3. **Public Reddit discussions:** anecdotal, not representative.
4. **Hypotheses:** information/trust improvements may help; the cause has not been established.

No primary shopper interviews were completed. No causal claim, shipped feature or completed experiment is made.
