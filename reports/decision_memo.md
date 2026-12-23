# Product decision memo

**Decision:** Prototype a Product Confidence Panel as a hypothesis for Grattol product pages in category `1487580005092295511`. This is not root-cause validation or rollout approval.

## Problem

Products `5885420` and `5885419` show a lower observed seven-day cart-to-purchase rate than other Grattol products:

- Target products: **156 / 819 = 19.05%**
- Other Grattol products: **1,218 / 4,825 = 25.24%**
- View-to-cart: **10.55% vs 12.85%**
- Matched cart-removal rate: **23.69% vs 21.95%**

These are observational differences. The cause is unknown.

## Opportunity context

Two large categories had 28,187 and 28,079 carted product-sessions without a matched same-user/same-product purchase within seven days. These are not confirmed abandoned carts, lost revenue or recoverable sales.

## Proposed MVP

A Product Confidence Panel near the purchase controls:
1. Verified product specifications and descriptions.
2. Verified customer reviews and photos/swatches where a reliable source exists.
3. Seller, provenance and authenticity details only when verified.
4. Actual delivery and return-policy information.
5. Clear unavailable states for missing data.

The panel is conditional on source-data availability. Do not launch empty or unsupported assurances.

## Why this option

Public secondary sources suggest reviews, product information, authenticity and fulfilment policies matter to beauty/e-commerce shoppers generally. They do not identify the cause of the Grattol conversion gap. A panel is modular and measurable, but remains a hypothesis.

## Prioritisation

RICE uses a three-month reach planning assumption of 12,611 users, estimated from the historical average of 21,018 users over five months. Base-case inputs: impact 0.5, confidence 35%, effort 1.5 cross-functional person-months. Exact formula: **1,471.28**.

Conservative panel score: approximately 315; base targeted-discount score: approximately 841. Ranking can reverse. Scores are illustrative, not empirically calibrated; the decision does not rest on RICE alone.

## Measurement plan

Proposed experiment: persistent 50/50 user-level assignment across eligible Grattol product pages within category `1487580005092295511`.

- Primary: same-product purchase within seven days of each eligible user's first exposed product-page view, analysed intent-to-treat.
- User-level historical baseline: 1,123 / 21,018 = 5.34%.
- Proposed MDE: 20% relative, to approximately 6.41%.
- Approximate sample: 7,604 users per arm; 15,208 total.
- Estimated duration: 3.6 months at 4,204 eligible users/month, plus seven days for outcome maturation.
- Guardrails: cart removal and page performance.
- Secondary: add-to-cart.
- Diagnostic only: panel interaction. Clicks are not the success metric.

This is a planning estimate only. Validate eligibility, sample-size method, assignment contamination, traffic and event instrumentation before running a real test. Target products are a descriptive subgroup, not separately powered.

## Trade-offs and deliberately not built

- Discounts may produce a short-term lift but carry margin cost and do not address an evidenced root cause.
- Recommendations require stronger behavioral and catalog signals.
- Checkout redesign is not justified by a diagnosed checkout-stage leak.
- No AI recommendations, personalized beauty diagnosis, scraped/fake reviews, unsupported authenticity badges or fabricated product claims.

## Limitations

REES46 data is from 2019–2020 and observational. No primary interviews were completed because the survey received no responses. Secondary research is contextual. No current inventory, pricing, seller, reviews or fulfilment integrations are available. No feature was shipped and no experiment was run.
