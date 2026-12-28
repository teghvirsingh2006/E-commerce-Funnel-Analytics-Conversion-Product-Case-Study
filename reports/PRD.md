# Product Requirements Document — Cart Clarity Summary

**Status:** Primary product hypothesis for validation; concept represented in a frontend prototype. Not launched, not integrated with live services, and not experimentally validated.  
**Scope:** Cart stage for Grattol products 5885420 and 5885419 in category 1487580005092295511.  
**Secondary concept:** Product Confidence Panel on the product page (pre-cart).

## 1. Decision

**Prioritise validation of the Cart Clarity Summary as the lead product concept.** The observed conversion difference is between eligible carted product-sessions and same-product purchases within seven days. A cart-stage intervention is therefore better aligned to the measured funnel stage than a product-page information panel.

This is a prioritisation of the *next hypothesis to validate*, not a claim that delivery or returns uncertainty caused the gap and not approval to build or launch. The REES46 data contains no delivery fees, delivery estimates, return policies, cart-page exposures or checkout-start events. The cause remains unknown.

Keep the Product Confidence Panel as a secondary, separate pre-cart concept. It should be evaluated on add-to-cart per eligible product-page exposure. Both funnel stages lag; Cart Clarity is prioritised first because the relative cart-to-purchase gap (about 25%) is larger than the view-to-cart gap (about 18%).

## 2. Evidence and problem framing

The analysis compares Grattol products 5885420 and 5885419 with other Grattol products in category 1487580005092295511.

| Metric | Target products | Other Grattol |
|---|---:|---:|
| Viewed product-sessions | 7,760 | 37,559 |
| Eligible carted product-sessions | 819 | 4,825 |
| View-to-cart | 10.55% | 12.85% |
| Same-product purchases matched within 7 days | 156 | 1,218 |
| Cart-to-purchase | **19.05%** | **25.24%** |
| Matched cart-removal rate | 23.69% | 21.95% |
| Average cart price (historical event field; unit unspecified) | 6.23 | 6.85 |

The target pair's average cart price was about 9.1% lower than the other-Grattol average, not higher. Across the five months, target-pair averages were 6.16–6.27; peer averages were 6.79–6.90. This is a descriptive, product-mix-sensitive comparison and does not prove that price caused or did not cause the conversion difference. See [price analysis](pricing_and_significance.md) for the monthly values and limitations.

An exploratory pooled two-proportion z-test on eligible carted product-sessions gives p = 0.00013 (two-sided), with an approximate 95% Wald interval of −9.15 to −3.24 percentage points for target minus other-Grattol conversion. This assumes independent product-sessions and is not user-cluster-adjusted; repeated sessions may make the uncertainty larger.

The observed cart-to-purchase difference is 6.19 percentage points. Closing the full gap on 819 historical target cart sessions gives approximately 51 additional matched purchases over five months. This is arithmetic describing the size of the gap; it is not a forecast, causal uplift, recoverable-sales estimate or expected feature impact.

The two products were ranked #1 and #2 among 21 eligible Grattol products using a retrospective leave-one-out, volume-weighted peer conversion benchmark and a gap-times-volume score. The original selection rationale was not recorded; the ranking is a transparent retrospective explanation, not proof of the original decision process.

### January activity anomaly

January 2020 had 22 eligible target cart product-sessions versus a mean of 199.25 across the other four months (−89%). Target views also fell (588 raw view events versus a 2,350.25 mean, −75%), while other-Grattol view product-sessions were 8,750 (+21.5% versus the other-month mean) and storewide events were 4.26 million (+3.8%). This supports a target-SKU-specific exposure/activity decline, not a platform-wide outage. Stock/availability, merchandising visibility or demand, catalogue changes and SKU-specific instrumentation cannot be distinguished because the event history has no inventory, placement, catalogue-change or event-health logs.

### Measurement language

A cart without a matched same-user, same-product purchase within seven days is **unmatched within seven days**, not confirmed abandoned. A substitute purchase, missing identity, missing events, stock or catalogue changes can affect matching. The dataset is historical (October 2019–February 2020) and observational.

## 3. Primary concept: Cart Clarity Summary

### Hypothesis

For shoppers who have added one of the target products to their cart, showing clear, current delivery-cost/timing information, return eligibility and a checkout-reconciled payable-total breakdown before they continue may reduce uncertainty and improve same-product purchase completion.

This hypothesis is plausible because it intervenes at the measured stage. It is not demonstrated by the historical event data. Shopper validation and current operational data are required before a build decision.

### Proposed experience

A compact summary appears in the cart, before the shopper proceeds to checkout.

1. **Delivery fee:** show a current fulfilment quote. If a postcode/address is required, explain that requirement and request it. Do not display a guessed price.
2. **Delivery estimate:** show the current fulfilment service's estimated window, with quote timestamp/source. If unavailable, show an explicit unavailable state.
3. **Returns eligibility:** show the current approved item-level return eligibility and conditions from the policy source. Do not invent a return window or imply that an item is eligible without a source.
4. **Payable total:** show subtotal and any delivery/tax components that can be calculated at cart stage. Mark unresolved charges clearly; the displayed amount must reconcile with checkout.

### Acceptance criteria

- Delivery amounts and estimates come from the current fulfilment/quote service.
- Postcode-dependent quotes are gated until a valid postcode/address is provided.
- Returns terms come from the approved, current policy source, including item-specific exceptions.
- Every value has a source/freshness status; stale or unavailable values are not represented as current.
- Cart totals reconcile with checkout. Any unresolved amount is explicit.
- The component is responsive, accessible by keyboard and assistive technology, and does not block checkout when a source is temporarily unavailable.
- No invented fee, delivery promise, stock status, authenticity claim or return promise appears in production.
- Exposure, quote state, policy version, checkout start and purchase can be instrumented reliably.

### Non-goals

- Redesigning checkout or payment.
- Discounts, coupons or promotions.
- AI recommendations or beauty diagnosis.
- Guessing delivery dates or return eligibility.
- Claiming this is the proven cause of the historical gap.
- Production order, payment or account functionality in this prototype.

## 4. Secondary concept: Product Confidence Panel

The Product Confidence Panel remains a separate **pre-cart** idea. It organises product specifications, verified-purchase reviews, seller/provenance, delivery information and returns information near the product-page purchase controls.

It may help a shopper decide whether to add a product, but it does not directly treat the measured cart-to-purchase gap. If evaluated later, its primary metric should be add-to-cart per eligible unique-user first product-page exposure; same-product purchase within seven days is a downstream secondary metric. Do not use the 5.34% first-view user-cohort purchase rate as the baseline for the cart-stage hypothesis.

Its sample content in the prototype is fictional and labelled as such. A real implementation would show only source-backed, current catalogue, review, seller, delivery and policy data.

## 5. Product requirements and user stories

| User need | Requirement / acceptance test |
|---|---|
| Understand delivery cost before checkout | Current quote shown after postcode/address is available; otherwise postcode-required or unavailable state. |
| Understand when the order may arrive | Current fulfilment estimate and timestamp shown; no hard-coded promise. |
| Understand whether the item can be returned | Approved item-level policy and conditions shown; otherwise explicit unavailable state. |
| Understand the amount payable | Cart subtotal and known charges displayed; total reconciles with checkout. |
| Continue if a service fails | Graceful unavailable/error state; no misleading default value and no dead-end. |
| Trust the information | Source, freshness and policy version available for audit. |

## 6. Instrumentation plan

Historical REES46 data does not contain the cart-stage exposure or operational fields needed for this feature. These events/properties must be added to a future implementation.

| Event | Required properties |
|---|---|
| `experiment_assigned` | `user_id`, `experiment_id`, `variant`, `assignment_timestamp` |
| `cart_clarity_eligible` | `user_id`, `cart_id`, `target_product_ids`, `event_timestamp` |
| `cart_clarity_summary_exposed` | `user_id`, `cart_id`, `product_ids`, `variant`, `event_timestamp` |
| `delivery_quote_requested` | `cart_id`, `postcode_available`, `quote_source`, `event_timestamp` |
| `delivery_quote_displayed` | `cart_id`, `delivery_fee`, `estimated_delivery_window`, `quote_source`, `quote_timestamp`, `variant` |
| `returns_summary_viewed` | `cart_id`, `product_ids`, `policy_version`, `eligibility_state`, `variant` |
| `checkout_started` | `user_id`, `cart_id`, `product_ids`, `variant`, `event_timestamp` |
| `purchase` | `user_id`, `order_id`, `product_ids`, `net_amount`, `variant`, `event_timestamp` |
| `remove_from_cart` | `user_id`, `cart_id`, `product_id`, `variant`, `event_timestamp` |

Assignment must persist at user level across sessions. Log eligibility and assignment in both arms; record summary exposure separately. Analyse intent-to-treat and do not remove users simply because they did not expand the summary. Deduplicate orders and products using stable identifiers. Preserve source timestamps and quote/policy versions.

## 7. Experiment plan and feasibility

**No A/B test is approved or run.** The first task is discovery: conduct 5–8 real shopper interviews/usability sessions focused on post-cart uncertainty, and validate fulfilment, returns and checkout data availability with the relevant operational owners. No primary interviews were completed for this project; the Google Form received zero responses. No findings should be inferred from that non-response.

If validation supports a cart-stage test:

- **Population:** unique users with a first eligible target-product cart exposure, subject to current traffic and stable identity.
- **Randomisation:** persistent user-level 50/50 assignment; prevent cross-variant contamination.
- **Primary metric:** intent-to-treat percentage of unique eligible users who purchase the same target product within seven days of first eligible cart exposure.
- **Secondary metrics:** checkout-start rate, delivery-quote success, returns-summary engagement, purchase latency.
- **Guardrails:** product removal, checkout errors, quote failures, page performance, cancellations/returns when available, average order value and contribution margin.
- **Maturation:** wait seven days after the last eligible exposure before finalising the primary outcome.

A rough session-based two-proportion illustration for a 20% relative lift from 19.05% to 22.86% requires approximately 1,791 sessions per arm (3,582 total). At 819 target cart sessions across five months, that equates to about 21.9 months of historical acquisition before seven-day maturation. This is an optimistic lower bound: the observed baseline is session-level, while the proposed assignment and primary metric are user-level. Repeated sessions reduce the effective independent sample. Recalculate using current unique eligible users, variance and traffic before approving a test.

The old proposal using 5.34% first-view user-cohort conversion and a 7,604-per-arm plan is withdrawn; it mixed funnel stages and populations.

## 8. Prioritisation and trade-offs

**Roadmap order:** validate the cart-stage problem and its data dependencies first; only then decide whether to build the Cart Clarity Summary. Keep the pre-cart Product Confidence Panel as a secondary concept.

The earlier Product Confidence Panel RICE score (~1,471) used illustrative reach, impact, confidence and effort assumptions. It is not a validated business case and should not override funnel-stage alignment. Cart Clarity is marked **not scored** because reach, impact, confidence and effort are not supported by cart-page exposure, current operational data or primary research. Do not claim that the two concepts were quantitatively ranked by RICE.

Key trade-offs:
- A cart-stage summary aligns to the observed drop-off stage, but the specific reason for non-purchase is unknown.
- Accurate delivery/returns information requires live service dependencies and policy governance.
- Missing data must be disclosed, even if this makes the panel less visually persuasive.
- The target-SKU historical traffic is too low for an attractive short A/B test; broaden scope only after validating whether the issue generalises.
- Discounts or checkout redesign should not be selected without evidence of price or checkout friction.

## 9. Dependencies and launch gates

Dependencies: fulfilment quote service, postcode/address handling, return-policy source, checkout total calculation, stable identity/experiment assignment, analytics instrumentation, accessibility and performance QA, privacy/legal review.

Before build approval:
1. Complete 5–8 real shopper interviews/usability sessions and document what was actually heard.
2. Audit current quote, returns and checkout data availability, ownership, freshness and failure modes.
3. Confirm current eligible traffic and unique-user baseline.
4. Define source-of-truth and error/unavailable states.
5. Recalculate sample size and approve a feasible experiment or explicitly choose a non-experimental validation route.

## 10. Current implementation and limitations

The React/TypeScript prototype includes a cart drawer with a Cart Clarity Summary concept. It shows unavailable states for delivery fee, delivery estimate, returns eligibility and payable total; it does not calculate a quote or connect to operational services. Cart/save interactions and event logs use local simulated state only.

The Product Confidence Panel remains on the product page as a secondary pre-cart concept. Product, rating, seller, delivery and return examples are fictional demo placeholders. No live review, catalogue, inventory, fulfilment, policy, checkout, payment or analytics integration exists.

The analysis uses historical observational data from October 2019–February 2020. The 19.05% and 25.24% rates are product-session metrics, not unique-user experiment baselines. No feature shipped, no experiment ran and no primary interviews were completed. Raw CSVs and the working SQLite database are excluded from Git. The analysis was reproduced with pandas + Python sqlite3; native DuckDB parity and a fresh clean-machine re-ingestion remain outstanding. See [the reproduction audit](reproduction_audit.md).
