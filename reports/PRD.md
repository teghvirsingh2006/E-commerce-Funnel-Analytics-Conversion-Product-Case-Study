# Product Requirements Document — Grattol Product Confidence Panel

**Status:** Proposed / case-study prototype; not launched or experimentally validated.  
**Scope:** Grattol product pages in category `1487580005092295511`.  
**Target investigation products:** `5885420` and `5885419`.

## 1. Decision and evidence

Prototype a Product Confidence Panel as a hypothesis, not as a confirmed fix or rollout approval. Two Grattol products show a 19.05% seven-day cart-to-purchase rate (156/819 carted product-sessions), compared with 25.24% (1,218/4,825) for other Grattol products. View-to-cart is 10.55% vs 12.85%; matched cart-removal is 23.69% vs 21.95%. These are observational associations; the cause is unknown.

Broad context: category `1487580005092295511` had 28,187 carted product-sessions without a matched same-user/same-product purchase within seven days; category `1487580007675986893` had 28,079. Unmatched does not mean abandoned, lost or recoverable.

## 2. Goals and non-goals

### Goals
- Make verified decision information easier to find before purchase.
- Clearly disclose unavailable or unverified information.
- Create a measurable hypothesis for a future controlled test.
- Separate observed data from public research and hypotheses.

### Non-goals
- Discount/coupon strategy or checkout redesign.
- AI recommendations or personalised beauty diagnosis.
- External review scraping.
- Unsupported authenticity badges or claims.
- Production checkout, payments, profiles or orders.

## 3. Proposed MVP

A responsive Product Confidence Panel near purchase controls with expandable sections:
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
- Stable experiment assignment in a production implementation.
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

## 7. Experiment proposal

- Control: current product page.
- Treatment: same page plus verified Product Confidence Panel.
- Audience: eligible first-exposure users on Grattol product pages in category `1487580005092295511`.
- Allocation: persistent 50/50 user-level assignment.
- Primary: same-product purchase within seven days of the first exposed product-page view, intent-to-treat by assigned arm.
- Secondary: add-to-cart.
- Guardrails: cart removal and page performance.
- Diagnostic only: panel interaction; clicks are not success.
- Maturation: wait seven days after the final eligible exposure.

Planning scenario: baseline 5.34%, 20% relative MDE to approximately 6.41%, 7,604 per arm / 15,208 total, two-sided alpha 5%, power 80%, normal approximation. At 4,204 users/month, estimated acquisition is 3.6 months plus seven-day maturation. Validate current traffic, unique-user eligibility, assignment, exposure and purchase logging before any real test. Target products are a descriptive, unpowered subgroup.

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

REES46 data is historical and observational. No primary interviews were conducted; the survey received no responses. Public research is contextual; Reddit items are anecdotes. No current inventory, seller, review, pricing or fulfilment integration exists. No causal root cause, shipped feature or experiment result is claimed.
