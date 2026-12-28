# Product decision memo

**Decision:** Keep **Cart Clarity Summary** as the lead hypothesis to validate—not a build or launch decision. Both funnel stages lag for the target pair. The relative gap is larger after add-to-cart (about 25% vs 18% at view-to-cart), so begin validation in the cart. Keep the Product Confidence Panel as a separate, secondary pre-cart idea.

## Problem and opportunity

For Grattol SKUs **5885420** and **5885419** in category `1487580005092295511`, seven-day same-user/same-product cart-to-purchase was **19.05% (156/819)**, versus **25.24% (1,218/4,825)** for other Grattol products: a **6.19 percentage-point observational gap**. Purchases in later sessions are included and each purchase is assigned to the latest eligible preceding cart. Closing the full historical gap would equal about **51 additional matched purchases across five months**; this is arithmetic, not a forecast or expected feature impact.

## Substitution check and decision impact

For each eligible cart, the next seven days were classified as same product, another Grattol product in the category, another product, or no purchase. Target-cart shares were **19.54%, 8.55%, 12.70%, and 59.22%**; other-Grattol shares were **26.05%, 6.07%, 11.03%, and 56.85%**. The target group’s alternative-Grattol share was **2.47 pp higher** (user-cluster bootstrap 95% CI **+0.52 to +4.60 pp**), while direct switching between the two target SKUs occurred in only **15/819 carts (1.83%)**. The no-purchase difference was **+2.37 pp** (95% CI **−1.48 to +6.10 pp**). This is a modest substitution signal, not evidence that switching explains most of the gap. **The recommendation does not change:** validate Cart Clarity, while testing comparison/variant-selection as a competing question in shopper research. These per-cart windows can overlap; the 19.54% figure is not the exclusive-attribution 19.05% headline rate.

## Proposed response and trade-offs

Validate a cart summary showing a current delivery quote/estimate, approved item-level return terms, and a payable-total breakdown that reconciles with checkout. REES46 has no delivery, returns-policy, cart-exposure, or checkout-start fields, so it cannot identify the reason for non-purchase. Do not show guessed fees, dates, eligibility, or totals. The pre-cart Product Confidence Panel may help product selection and the view-to-cart stage, but the cart-stage relative gap is larger.

## Validation and measurement gates

- Conduct **5–8 real shopper interviews/usability sessions** and document actual responses. None have been completed; the Google Form received zero responses.
- Audit fulfilment-quote, returns-policy, and checkout-total sources, including ownership, freshness, and failure states.
- Before any experiment, confirm current eligible traffic and use persistent **user-level** assignment. Primary metric: seven-day same-product purchase per unique eligible cart user (intent-to-treat). Track eligibility, assignment, summary exposure, quote/policy states, checkout start, purchase, removals, quote failures, checkout errors, and margin guardrails.
- **No A/B test has been approved or run.** The historical two-SKU volume is too low for a short test; the session-based sample-size illustration is optimistic and must be recalculated from current unique-user traffic.

**Limitations:** REES46 covers October 2019–February 2020 and is observational. No feature has shipped, no experiment has run, and no primary interviews have been completed. The prototype is frontend-only with simulated state; native DuckDB parity and a clean-machine full re-ingestion remain outstanding. See the [reproduction audit](reproduction_audit.md).
