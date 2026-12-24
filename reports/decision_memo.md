# Product decision memo

**Decision:** Make **Cart Clarity Summary** the lead product hypothesis for the next validation step because the observed conversion difference occurs after add-to-cart. Do not build or launch it yet: the dataset does not reveal why shoppers fail to purchase, and the required delivery/returns data is not present. Keep the Product Confidence Panel as a secondary, separate pre-cart concept.

## Problem and evidence

For Grattol products 5885420 and 5885419 in category 1487580005092295511:

- Target products: **156 / 819 = 19.05%** seven-day cart-to-purchase.
- Other Grattol: **1,218 / 4,825 = 25.24%**.
- View-to-cart: **10.55% vs 12.85%**.
- Matched cart removal: **23.69% vs 21.95%**.

This is a 6.19 percentage-point observational gap, not a causal diagnosis. Closing the full gap on 819 historical target carts corresponds to about 51 additional matched purchases over five months, but this is only a gap-closure scenario—not a forecast, recoverable-sales estimate or expected feature impact.

The analysis uses five monthly REES46 files (October 2019–February 2020), comprising 20.69M events, 1.64M users and 4.54M sessions. Purchases are attributed to the latest eligible preceding same-user/same-product cart within seven days, including cross-session purchases. Unmatched carts are not labelled abandoned.

The substitution check labels each eligible cart from the same user's purchases in its next seven days: target carts were 19.54% same product, 8.55% another Grattol SKU in the category, 12.70% another product and 59.22% no purchase; other-Grattol carts were 26.05%, 6.07%, 11.03% and 56.85%, respectively. The alternative-Grattol share was 2.47 pp higher for target carts (user-cluster bootstrap 95% CI +0.52 to +4.60 pp), but only 15/819 target carts (1.83%) switched directly between 5885420 and 5885419; the no-purchase difference was +2.37 pp with a 95% interval of −1.48 to +6.10 pp. This is a modest category-substitution signal, not evidence that switching explains most of the same-product purchase gap, so I keep Cart Clarity as the lead hypothesis to validate and add comparison/variant-selection as a competing question for shopper research. These are per-cart look-forward windows that can overlap; one purchase can appear in more than one cart window, so the 19.54% same-product share is not the exclusive-attribution 19.05% headline metric.

## Primary recommendation: validate Cart Clarity Summary

A cart-stage summary would surface:
- Current delivery fee and estimated delivery window from the fulfilment quote service (or a postcode-required/unavailable state).
- Current item-level return eligibility and conditions from the approved returns-policy source.
- A payable-total breakdown that reconciles with checkout.

**Hypothesis only:** better visibility into delivery cost/timing and returns terms may reduce uncertainty after add-to-cart. REES46 contains no shipping fees, delivery estimates, returns policies, cart-page exposures or checkout-start events. Therefore, it cannot establish that this is the cause of the observed gap.

Before build approval, conduct 5–8 real shopper interviews/usability sessions and audit current fulfilment, returns and checkout data sources. No primary interviews were completed for this project; the Google Form received zero responses. Do not claim user validation.

## Why the existing Confidence Panel is secondary

The Product Confidence Panel appears on the product page, before add-to-cart. It covers product details, reviews, seller/provenance, delivery and returns. That may be useful for a pre-cart decision, but it does not directly intervene at the stage where the observed target-vs-peer difference appears. Keep it as a separate future idea; if tested, measure add-to-cart per eligible unique-user page exposure. Do not reuse the 5.34% first-view cohort rate as a cart-stage baseline.

## Feasibility and experiment decision

**No A/B test is approved or run.** A rough session-based calculation for a 20% relative lift from 19.05% to 22.86% requires about 1,791 sessions per arm / 3,582 total. At 819 target carts across five months, that is approximately 21.9 months of historical acquisition before seven-day maturation. This is an optimistic lower bound: the observed baseline is session-level, while a sound experiment should randomise and analyse unique users. Recalculate using current unique-user traffic before any test.

If validation supports a test, randomise eligible users at cart stage with persistent user-level assignment. Primary metric: seven-day same-product purchase per unique eligible cart user, intent-to-treat. Secondary metrics: checkout start, quote success, returns-summary engagement and purchase latency. Guardrails: item removal, quote failures, checkout errors, page performance, cancellations/returns where available, order value and contribution margin.

The old plan using 5.34% first-view conversion and 7,604 users per arm is withdrawn because it mixed populations and funnel stages.

## Product selection and January anomaly

A retrospective ranking of 21 eligible Grattol products using a leave-one-out, volume-weighted peer baseline placed SKU 5885420 first (523 carts; 19.31% vs 24.96% peers) and 5885419 second (296 carts; 18.58% vs 24.75%). This is a retrospective selection rationale; the original reason for choosing the pair was not recorded.

January 2020 had only 22 eligible target cart product-sessions versus a 199.25 average across the other four months (−89%). Target views also fell (−75%), while other Grattol views rose 21.5% and storewide events rose 3.8%. This suggests a target-SKU-specific exposure/activity decline, not a platform-wide outage. Stock/availability, merchandising visibility/demand, catalogue changes and SKU-specific tracking cannot be distinguished from the event data.

## Trade-offs and next actions

1. Validate shopper uncertainty at the cart stage before committing engineering effort.
2. Confirm the fulfilment quote, returns-policy and checkout-total sources, including freshness and error states.
3. Establish current unique-user traffic; the historical target volume is too low for a short two-SKU test.
4. Keep the Confidence Panel secondary and measure it separately if pursued.
5. Preserve explicit unavailable states; never show fabricated delivery fees, dates, reviews, seller credentials or return promises.

## Limitations

REES46 is historical (2019–2020) and observational. No feature shipped, no experiment ran and no primary shopper interviews were completed. The prototype is frontend-only, with simulated local state. Native DuckDB parity and fresh clean-machine ingestion remain outstanding; see [reproduction audit](reproduction_audit.md).
