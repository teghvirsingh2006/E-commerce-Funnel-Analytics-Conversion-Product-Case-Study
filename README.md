# E-commerce Funnel Analytics & Conversion Product Case Study

A product analytics case study using five months of REES46 cosmetics-shop events (October 2019–February 2020). Both view-to-cart and cart-to-purchase conversion are lower for two Grattol products than for other Grattol products in the same category; the relative gap is larger after add-to-cart, which is why the investigation starts in the cart.

## At a glance

- **Dataset:** 20.69M REES46 events across five months (October 2019–February 2020), covering 1.64M users, 4.54M sessions and 54,571 products.
- **Scope:** two Grattol SKUs (5885420 and 5885419) compared with other Grattol products in the same category.
- **Both funnel stages lag:** view-to-cart is **10.55% vs 12.85%** (about an **18% relative gap**); seven-day cart-to-purchase is **19.05% vs 25.24%** (about a **25% relative gap**).
- **Why start in the cart:** the relative difference is larger after add-to-cart, making Cart Clarity the first hypothesis to validate—not a proven explanation or launch decision.
- **Evidence boundary:** historical, observational data; purchases are matched for seven days across sessions. No primary shopper interviews or A/B test have been completed.

## Funnel comparison

![Seven-day Grattol funnel comparison](reports/figures/grattol-funnel-summary.svg)

*Target pair vs other Grattol. View-to-cart is same-session; cart-to-purchase is same-user/same-product within seven days, including cross-session purchases. Product-session denominators.*

## The problem

The target pair underperforms at both measured stages. The 2.30 percentage-point view-to-cart difference is about an 18% relative gap; the 6.19 percentage-point cart-to-purchase difference is about a 25% relative gap. These are observational comparisons, not causal effects. A cart without a matched purchase within seven days is not confirmed abandonment.

An exploratory, two-sided pooled two-proportion z-test for cart-to-purchase gives **p = 0.00013**; the approximate 95% Wald interval for target minus other-Grattol conversion is **−9.15 to −3.24 percentage points**. This treats carted product-sessions as independent and is **not user-cluster-adjusted**, so it should not be read as confirmatory evidence. See [pricing and significance checks](reports/pricing_and_significance.md).

The historical `price` field is present. Average cart price was **6.23** for the target pair versus **6.85** for other Grattol products (about **9.1% lower**); monthly target-pair averages stayed between 6.16 and 6.27. Currency/unit metadata is absent, and this descriptive comparison does not explain conversion.

## Product decision

**Lead recommendation: validate a Cart Clarity Summary at the cart stage.** Both funnel stages lag, but the relative gap is larger after add-to-cart (about 25% vs 18% at view-to-cart). That is why the first concept to validate acts in the cart: show a current delivery quote/estimate, approved return eligibility and conditions, and a payable-total breakdown that reconciles with checkout.

This is a hypothesis to validate—not a proven root cause or launch recommendation. The historical dataset has no delivery-fee, delivery-estimate, returns-policy, cart-exposure or checkout-start fields. No primary shopper interviews were completed and no A/B test was run.

The Product Confidence Panel remains a **secondary, pre-cart concept** for product details, verified reviews and seller/provenance information. It may help with the view-to-cart stage, but the larger relative gap is after add-to-cart.

## Prototype

![Cart Clarity Summary prototype preview](reports/figures/cart-clarity-prototype.svg)

[Open the interactive prototype](https://id-preview--32699047-612c-4c85-9a67-d1988260b6d5.lovable.app)

The prototype is frontend-only. Cart, save and event-log interactions use local simulated state; delivery, returns and payable-total values are intentionally shown as unavailable. No live store, fulfilment, returns-policy, checkout, payment or analytics services are connected.

## What the analysis covers

- 20.69M events, 1.64M users, 4.54M sessions and 54,571 products.
- Seven-day same-user/same-product purchase attribution with cross-session matching and one-cart/one-purchase safeguards.
- A retrospective ranking of 21 eligible Grattol SKUs; the two target products rank #1 and #2 under the documented peer-gap score.
- A seven-day substitution check: 8.55% of target carts were followed by another Grattol purchase in the category vs 6.07% for other Grattol; direct switches between the two target SKUs occurred in 15/819 target carts.
- A January 2020 target-SKU exposure/activity diagnostic against other Grattol and storewide activity.
- A PRD, decision memo, instrumentation plan, experiment feasibility analysis and interactive React/TypeScript concept.

## Repository guide

- [Product requirements document](reports/PRD.md)
- [Decision memo](reports/decision_memo.md)
- [End-to-end project walkthrough](reports/project_writeup.md)
- [Methodology and findings](reports/methodology_and_findings.md)
- [Reproduction audit](reports/reproduction_audit.md)
- [Seven-day substitution analysis](reports/substitution_analysis.md)
- [Analysis outputs](outputs/README.md)
- Reproduction code: `src/reproduce_analysis.py`
- SQL definitions: `sql/`
- Frontend prototype source: `frontend/`

## Validation status

All five monthly source files were processed for the reported analysis using pandas + Python `sqlite3`. Raw CSVs and the working SQLite database are not committed. The synthetic CLI smoke test is available at `tests/test_reproduce_analysis_smoke.py`; it validates pipeline mechanics, not the REES46 headline metrics. DuckDB SQL definitions are present but have not been run natively; engine parity and a fresh clean-machine full re-ingestion remain outstanding.

The dataset is historical and observational. No feature shipped, no experiment ran, and no primary shopper interviews were completed. For the complete scope and caveats, see the [reproduction audit](reports/reproduction_audit.md) and [pricing and significance checks](reports/pricing_and_significance.md).
