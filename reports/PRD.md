# Product Requirements Document — Grattol Product Confidence Panel

**Status:** Proposed / case-study prototype; not launched or experimentally validated.  
**Scope:** Grattol product pages in category `1487580005092295511`.  
**Target investigation products:** `5885420` and `5885419`.

## 1. Decision and evidence

Two Grattol products show a reported 19.05% seven-day cart-to-purchase rate (156/819 carted product-sessions), compared with 25.24% (1,218/4,825) for other Grattol products. View-to-cart is 10.55% vs 12.85%; matched cart-removal is 23.69% vs 21.95%. These are observational associations; they were reproduced from all five monthly files using Python sqlite3 + pandas. The DuckDB SQL files were not executed natively in this environment; side-by-side engine parity remains to be checked. The cause is unknown.

The full 6.19 percentage-point gap applied to 819 target cart sessions corresponds to about 51 additional matched purchases over five months. This is a descriptive gap-closure scenario, not a forecast or expected panel impact.

## 1A. Why these two products?

A retrospective ranking of **21 eligible Grattol SKUs** in category `1487580005092295511`, with a minimum of 50 eligible carts, uses a leave-one-out, volume-weighted peer conversion rate. The score is the positive conversion gap to peers multiplied by eligible cart volume.

| Rank | Product ID | Carts | Purchases | Cart-to-purchase | Peer rate | Gap-close scenario |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5885420 | 523 | 101 | 19.31% | 24.96% | 29.5 |
| 2 | 5885419 | 296 | 55 | 18.58% | 24.75% | 18.3 |
| 3 | 5885417 | 244 | 54 | 22.13% | 24.53% | 5.8 |

This provides an objective retrospective rationale for focusing on the two products. It does **not** prove that this was the original selection method. The gap-close score is a descriptive scenario, not forecast uplift.

## 1B. January 2020 diagnostic

The pair recorded only **22 eligible cart product-sessions** in January, versus an average of 199.25 across the other four months (−89%). January target-pair raw views were 588 versus a 2,350.25 average (−75%); raw cart events were 135 versus 1,238.5 (−89%); view product-sessions were 489 versus 1,817.75 (−73%).

After deduplicating users and sessions across the two target SKUs, January had 365 viewers (−75.4% vs the other-month average of 1,484.5), 457 view sessions (−75.0% vs 1,826), 116 cart users (−87.3% vs 915.75), and 118 cart sessions (−88.0% vs 985).

Other Grattol view product-sessions were **8,750** in January (+21.5% vs the other-month average), while storewide event volume was **4.26 million** (+3.8%). This points to a **target-SKU-specific exposure/activity decline**, not a platform-wide tracking outage. Because product views as well as carts fell, a cart-event-only tracking failure is not the strongest explanation.

Stock/availability, merchandising visibility or demand, catalog changes and SKU-specific tracking remain possible. REES46 has no inventory snapshots, listing-position history, catalog-change log or instrumentation-health logs. The data therefore **cannot prove stockout or distinguish these explanations**. February also remained below earlier months, with 87 target carts.

Broad context: category `1487580005092295511` had 28,187 carted product-sessions without a matched same-user/same-product purchase within seven days; category `1487580007675986893` had 28,079. Unmatched does not mean abandoned, lost or recoverable.

## 2. Goals and non-goals

### Goals
- Make verified decision information easier to find before purchase.
- Clearly disclose unavailable or unverified information.
- Make a stage-aligned measurement decision and avoid an underpowered or mismatched test.
- Separate observed data from public research and hypotheses.

### Non-goals
- Discount/coupon strategy or checkout redesign.
- AI recommendations or personalised beauty diagnosis.
- External review scraping.
- Unsupported authenticity badges or claims.
- Production checkout, payments, profiles or orders.

## 3. Proposed MVP

A responsive Product Confidence Panel near product-page purchase controls with expandable sections. The clickable prototype uses clearly labelled fictional sample content so reviewers can assess layout and hierarchy; none of it represents real product, review, seller, fulfilment or policy data.
1. Product specifications and descriptions.
2. Verified reviews and photos/swatches where reliable sources exist.
3. Seller/provenance information; authenticity only when verified.
4. Delivery details from the current fulfilment source.
5. Return-policy details from the current policy source.

When source data is missing, show an unavailable state. Do not invent ingredients, ratings, testimonials, certifications, stock, delivery times or return promises.

## 4. User stories and acceptance criteria

| User story | Acceptance criteria |
|---|---|
| Shopper wants clear details to assess suitability. | Only sourced, current catalog fields are shown; missing values are labelled unavailable. |
| Shopper wants genuine reviews and photos. | Only approved verified-purchase reviews appear; no synthetic testimonials or ratings. |
| Shopper wants seller credibility. | Seller identity/provenance shown only when verified; no unsupported authenticity badge. |
| Shopper wants delivery and returns before purchase. | Current authoritative estimates and policy are displayed; otherwise unavailable. |

## 5. Functional requirements

- Responsive panel on eligible category product pages.
- Expand/collapse details, reviews, seller/provenance, delivery and returns.
- Visible source/verification status for trust-related fields.
- Graceful unavailable states.
- Keyboard and screen-reader accessibility.
- Stable experiment assignment only after stage-aligned eligibility and traffic are validated.
- Instrument exposure, section engagement, product and experiment assignment.

## 6. Event taxonomy

| Event | Required properties |
|---|---|
| `product_page_viewed` | `user_id`, `session_id`, `product_id`, `category_id`, `event_timestamp` |
| `confidence_panel_exposed` | `user_id`, `session_id`, `product_id`, `experiment_variant`, `event_timestamp` |
| `confidence_section_expanded` | `product_id`, `section_name`, `experiment_variant`, `event_timestamp` |
| `review_section_clicked` | `product_id`, `experiment_variant`, `event_timestamp` |
| `delivery_info_clicked` | `product_id`, `experiment_variant`, `event_timestamp` |
| `add_to_cart` | `user_id`, `session_id`, `product_id`, `price`, `experiment_variant`, `event_timestamp` |
| `purchase` | `user_id`, `product_id`, `order_id`, `price`, `experiment_variant`, `event_timestamp` |
| `remove_from_cart` | `user_id`, `session_id`, `product_id`, `experiment_variant`, `event_timestamp` |

Log eligible exposure in both arms. Keep assignment persistent at user level. Do not exclude randomized users who do not open the panel. Purchase matching needs purchase events, not add-to-cart clicks.

**Prototype boundary:** event log is simulated frontend state. It does not collect real user/session identity, assign variants, persist events or provide production analytics.

## 7. Experiment decision and feasibility

**Decision: no A/B test is approved or sized yet.** The old plan used a 5.34% first-view user-level purchase baseline across all Grattol products, while the diagnosed gap is cart-to-purchase for two SKUs. The populations, funnel stages and denominators do not match; the old 20% relative MDE / 7,604-per-arm plan is withdrawn.

The current Product Confidence Panel is shown on a product page, before cart. A stage-aligned first experiment for this design would use:
- Population: unique users with a first eligible product-page exposure to either target SKU, subject to reproduced data and current traffic.
- Primary: add-to-cart per eligible user, intent-to-treat.
- Secondary: same-product purchase within seven days of first eligible exposure.
- Guardrails: cart removal and page performance.
- Diagnostics: panel exposure and section interaction; clicks are not success.
- Allocation: persistent 50/50 user-level assignment only after identity, contamination and event logging are validated.

That would test a **pre-cart** information intervention. It would not directly test the target cart-to-purchase gap. Its baseline and sample size must be recomputed from complete raw data; do not reuse the 5.34% purchase cohort metric.

A direct test of the reported cart-stage gap requires a cart-stage treatment and randomisation at user level among target-product carts. A rough session-based two-proportion approximation for a 20% relative lift from 19.05% to 22.86% requires about 1,791 sessions per arm / 3,582 total. At the historical 819 target cart sessions over five months (about 164 per month), acquisition would take approximately 21.9 months before seven-day maturation. This is an optimistic lower bound because repeated sessions per user reduce independent user volume. The target-product test is not practically attractive on the observed historical traffic. Reassess only if fresh traffic is substantially higher.

## 8. RICE prioritisation — illustrative assumptions

Three-month reach assumption: 21,018 / 5 × 3 = 12,611 users based on historical 2019–2020 traffic, not guaranteed future reach. Impact scale: 0.25 minimal, 0.5 low, 1 medium, 2 high, 3 massive. Effort is assumed cross-functional person-months, not engineer estimates.

| Option | Reach | Impact | Confidence | Effort (PM) | RICE |
|---|---:|---:|---:|---:|---:|
| Product Confidence Panel MVP | 12,611 | 0.5 | 35% | 1.5 | ~1,471 |
| Targeted discount | 12,611 | 0.5 | 20% | 1.5 | ~841 |
| Personalised recommendations | 12,611 | 0.25 | 15% | 3.0 | ~158 |
| Checkout redesign | N/S | N/S | N/S | N/S | N/S |

Exact panel arithmetic: 12,611 × 0.5 × 0.35 / 1.5 = 1,471.28. Conservative assumptions (0.25 impact, 20% confidence, 2 PM) give ~315; optimistic assumptions (1.0, 50%, 1.25 PM) give ~5,044. Ranking can reverse; RICE is directional, not validated. Checkout is not scored because checkout-stage exposure or a checkout-specific leak is not established. Discounts have margin costs; recommendations need stronger signals.

Choose the panel as a low-risk, modular, measurable prototype hypothesis, conditional on source-data readiness. If reliable data is missing, narrow to verified fields that exist or stop.

## 9. Dependencies, risks and launch gates

Dependencies: catalog feed, verified-purchase review source, seller/provenance source, fulfilment/delivery service, returns policy service, persistent assignment and analytics.

Launch gates:
1. Verify source-backed content, seller/provenance, policies and freshness.
2. Approve privacy/legal basis and data retention.
3. QA missing-data states, accessibility and performance.
4. Validate experiment eligibility, exposure, persistent assignment and purchase attribution.
5. Recalculate power from current traffic and pre-register analysis/guardrails.

If reliable sources are unavailable, narrow the MVP or stop. Never launch empty or unsupported assurances.

## 10. Limitations

REES46 data is historical and observational. No primary interviews were conducted; the survey received no responses. Public research is contextual; Reddit items are anecdotes. No current inventory, seller, review, pricing or fulfilment integration exists. No causal root cause, shipped feature or experiment result is claimed. The notebook contains saved outputs generated from the completed five-file SQLite + pandas reproduction; raw CSVs and the intermediate SQLite database are excluded from Git. Native DuckDB parity remains to be checked separately. The retrospective all-SKU ranking places product `5885420` first (523 carts; 19.31% vs 24.96% peer conversion; gap-close scenario 29.5) and `5885419` second (296 carts; 18.58% vs 24.75%; scenario 18.3) among 21 eligible Grattol SKUs. This substantiates a retrospective selection rationale, not the original selection process.
