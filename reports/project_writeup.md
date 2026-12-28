# End-to-end project write-up

**Project:** E-commerce Funnel Analytics & Conversion Product Case Study  
**Dataset:** REES46 cosmetics-shop event history, October 2019–February 2020  
**Analysis reproduction date:** 23 December 2026  
**Status:** Historical observational analysis and interactive concept prototype. The feature has not launched; no A/B test was run; no primary shopper interviews were completed.

## 1. Project overview

This project combines product analytics and product-management work around a cosmetics e-commerce event dataset. The work has four connected parts:

1. Reconstruct the event funnel and define a defensible seven-day purchase-attribution method.
2. Investigate a lower observed cart-to-purchase rate for two Grattol products against other Grattol products in the same category.
3. Check whether the selected products were a sensible focus and investigate a sharp January 2020 activity drop.
4. Translate the evidence into a product hypothesis, a Product Requirements Document (PRD), an interactive frontend prototype, an experiment decision and a decision memo.

The analysis does **not** establish why the two products converted less. It does not prove that carts without a matched purchase were abandoned, that the missing purchases were recoverable, or that the proposed panel would increase conversion. The product panel is a proposed concept, not a shipped feature.

## 2. Problem framing

The analysis finds lower conversion for the two target Grattol products at **both** measured funnel stages. View-to-cart is 10.55% vs 12.85% (about an 18% relative gap), while seven-day cart-to-purchase is 19.05% vs 25.24% (about a 25% relative gap). The larger relative difference after add-to-cart is why the first validation hypothesis is cart-stage, while the pre-cart gap remains part of the diagnosis.

The project's lead recommendation is therefore to **validate a Cart Clarity Summary in the cart**. The idea is to make delivery cost/timing, item-level returns eligibility and payable-total components easier to understand before checkout. This is a hypothesis, not a proven cause: the historical event data contains none of those operational fields or cart-page exposure events.

The Product Confidence Panel remains a secondary, separate pre-cart concept. It could support a shopper's earlier product decision and potentially improve view-to-cart, but it is not the first validation priority because the relative cart-stage gap is larger.

The product decision is deliberately validation-first. No feature has shipped, no A/B test has been run and no primary shopper interviews have been completed. The next decision depends on actual shopper evidence, current fulfilment/returns data readiness and current eligible traffic.

## 3. Dataset and coverage

The source is the REES46 cosmetics-shop event history. Five monthly partitions were used:

- 2019-Oct.csv
- 2019-Nov.csv
- 2019-Dec.csv
- 2020-Jan.csv
- 2020-Feb.csv

The event data contains timestamps, event types, product and category identifiers, brand and price fields, user identifiers and session identifiers. The event types used in the analysis are view, cart, remove_from_cart and purchase.

### Reproduced dataset volume

| Measure | Reproduced value |
|---|---:|
| Total events | 20,692,840 |
| Unique users | 1,639,358 |
| Unique sessions | 4,535,941 |
| Unique products | 54,571 |
| View events | 9,657,821 |
| Cart events | 5,768,333 |
| Remove-from-cart events | 3,979,679 |
| Purchase events | 1,287,007 |
| Monthly source files | 5 |

The latest timestamp in the source is 29 February 2020 at 23:59:59 UTC. To ensure every counted view/cart can receive a complete seven-day outcome window, the analysis uses 22 February 2020 at 23:59:59 UTC as the latest eligible event cutoff for seven-day outcomes.

The source CSVs and the temporary SQLite database are not committed to GitHub. The repository now contains `src/reproduce_analysis.py`, the SQLite/pandas pipeline that generates the CSV outputs, as well as the notebook, DuckDB-oriented query definitions and documentation. Native DuckDB validation is a separate, still-pending parity step.

## 4. Data processing and attribution logic

The analysis uses multiple units. They are deliberately kept separate because a product-session is not the same thing as a unique user, and cart-to-purchase is not the same metric as first-view-to-purchase.

### 4.1 Data eligibility

For user-level and product-session matching, the analysis requires non-null user, session, product and category identifiers. Events missing those keys cannot be reliably joined to a shopper, session or product and are excluded from those matching steps.

The overall dataset-quality totals describe the source events. Funnel metrics are based on records eligible for the relevant joins and on events that have a complete seven-day follow-up period.

### 4.2 Product-session views and carts

A product-session is identified by the combination of user, session, product and category.

For each such combination:
1. Find the first product-view timestamp in the session.
2. Find the first cart event for the same user, session, product and category that occurs after that view.
3. Count that combination as one eligible carted product-session if its cart timestamp is no later than the seven-day maturity cutoff.

Repeated view or cart events for the same product within the same session do not create multiple carted product-session units under this definition.

### 4.3 Seven-day purchase matching

Purchases are matched to carts using the same user and product, with a purchase timestamp after the cart and no more than seven days later. The purchase can occur in a later session; this is why the metric is described as cross-session seven-day attribution.

When a purchase can match more than one preceding eligible cart for the same user and product, it is assigned to the latest eligible preceding cart. A cart is then counted as converted at most once, even if multiple purchase events could otherwise be associated with it.

The resulting conversion rate is:

**Matched cart-to-purchase rate = eligible carted product-sessions with at least one attributed same-user, same-product purchase within seven days ÷ eligible carted product-sessions.**

A cart with no matched purchase is called unmatched within seven days. It is not labelled an abandoned cart. It may reflect a true non-purchase, a substitute purchase, identity limitations, stock or catalogue issues, missing events or tracking limitations.

### 4.4 Cart removal

A cart is counted as having a matched removal when a remove_from_cart event for the same user, session and product occurs after the cart and within seven days. Each cart is counted at most once for this removal metric.

### 4.5 Separate first-view user cohort

A separate analysis counts users by their first Grattol product view in the analysed category and checks for a same-product purchase within seven days. This produces a user-level conversion metric. Its denominator is not the carted product-session denominator used in the main comparison, so the two rates must not be mixed.

## 5. Category-level funnel results

Two categories had substantial counts of eligible carted product-sessions without a matched same-user, same-product purchase within seven days.

| Category ID | Eligible carted product-sessions | Matched purchases | No matched purchase within 7 days | Matched purchase rate |
|---|---:|---:|---:|---:|
| 1487580005092295511 | 38,523 | 10,336 | 28,187 | 26.83% |
| 1487580007675986893 | 38,562 | 10,483 | 28,079 | 27.18% |

These figures establish the volume of unmatched carted product-sessions under the attribution rule. They do not measure confirmed abandonment, lost revenue or recoverable sales. Revenue opportunity was not calculated from these counts.

## 6. Focused Grattol analysis

The focused analysis compares the two target products with other Grattol products in category 1487580005092295511.

| Metric | Target products 5885420 + 5885419 | Other Grattol |
|---|---:|---:|
| Viewed product-sessions | 7,760 | 37,559 |
| Eligible carted product-sessions | 819 | 4,825 |
| View-to-cart rate | 10.55% | 12.85% |
| Matched same-product purchases within 7 days | 156 | 1,218 |
| Cart-to-purchase rate | 19.05% | 25.24% |
| Matched cart removals | 194 | 1,059 |
| Cart-removal rate | 23.69% | 21.95% |
| Average cart-event price, dataset units | 6.23 | 6.85 |

The target products' cart-to-purchase rate is 6.19 percentage points lower than the other-Grattol comparison rate. Their view-to-cart rate is also lower, while their matched cart-removal rate is higher.

These differences are descriptive associations. They do not identify a cause. The price field's currency/unit metadata was not verified, so the average price values are shown without a currency symbol and are not used as a revenue estimate.

### 6.1 Size of the observed gap

Applying the full 6.19 percentage-point difference to the 819 historical target carted product-sessions gives:

819 × (25.24% − 19.05%) ≈ 50.7

This is approximately **51 additional matched purchases across the five-month historical period** under a full gap-closure scenario.

This arithmetic is not a forecast, a causal uplift estimate, a recoverable-sales estimate or an expected effect of the Product Confidence Panel. It is a way to express the scale of the observed difference using the historical target volume.

## 7. Why the two target products? Retrospective SKU ranking

The original reason for choosing these two products was not recorded. To make the selection logic transparent, the project added a retrospective ranking of Grattol products in category 1487580005092295511.

The ranking process is:
1. Assign each product/category pair its most frequently observed non-empty brand label.
2. Keep products whose dominant brand label is Grattol in the target category.
3. Build the same eligible cart and seven-day purchase attribution used in the funnel analysis.
4. Keep products with at least 50 eligible carted product-sessions.
5. For each product, calculate a leave-one-out, volume-weighted peer conversion rate from all the other eligible Grattol products.
6. Calculate a descriptive gap-close score: the positive difference between the peer rate and the product's observed rate, multiplied by that product's eligible cart volume.
7. Rank products by that score.

The top of the result is:

| Rank | Product ID | Eligible carts | Matched purchases | Cart-to-purchase | Leave-one-out peer rate | Gap to peers | Gap-close scenario |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 5885420 | 523 | 101 | 19.31% | 24.96% | −5.65 pp | 29.5 |
| 2 | 5885419 | 296 | 55 | 18.58% | 24.75% | −6.17 pp | 18.3 |
| 3 | 5885417 | 244 | 54 | 22.13% | 24.53% | −2.40 pp | 5.8 |

There were 21 eligible products in the ranking. The two target products rank first and second under this retrospective method. This supports a defensible retrospective rationale for focusing on them. It does not prove that this was the original selection process, and the gap-close score is not measured uplift.

## 8. January 2020 activity diagnostic

The two target products had unusually low activity in January 2020. The diagnostic compares January with the average of the other four observed months.

| Measure | January 2020 | Average of other four months | Change |
|---|---:|---:|---:|
| Raw target-SKU view events | 588 | 2,350.25 | −75.0% |
| Raw target-SKU cart events | 135 | 1,238.50 | −89.1% |
| Target view product-sessions | 489 | 1,817.75 | −73.1% |
| Eligible target cart product-sessions | 22 | 199.25 | −89.0% |
| Deduplicated target-pair viewers | 365 | 1,484.50 | −75.4% |
| Deduplicated target-pair view sessions | 457 | 1,826.00 | −75.0% |
| Deduplicated target-pair cart users | 116 | 915.75 | −87.3% |
| Deduplicated target-pair cart sessions | 118 | 985.00 | −88.0% |

The distinct-user and distinct-session pair metrics are deduplicated across both products. This matters because a person who interacted with both SKUs must not be counted twice in the combined pair-level total.

The comparison groups provide context:
- Other Grattol products had 8,750 view product-sessions in January, 21.5% above their average across the other four months.
- Storewide event volume was 4,264,752 in January, 3.8% above the other-month average of 4,107,022.
- The two target products had 87 eligible carted product-sessions in February, still below the earlier monthly levels.

### Interpretation and limits

The January pattern is consistent with a target-SKU-specific exposure/activity decline rather than a platform-wide tracking outage. Product views and deduplicated viewers fell as well as cart activity, so a cart-event-only tracking failure is not the strongest explanation.

Possible explanations include availability or stock, merchandising visibility or demand, catalogue/assortment changes, or SKU-specific instrumentation. The REES46 event data does not contain inventory snapshots, listing-position history, catalogue-change logs or instrumentation-health logs. It cannot prove a stockout or distinguish those possible explanations. The four-month average is a descriptive comparison, not a seasonally adjusted or causal estimate.

## 9. Product decision and proposed solution

### Primary recommendation: Cart Clarity Summary (cart stage)

**Hypothesis:** after a shopper adds one of the target products to cart, a clear summary of delivery cost/timing, item-level return eligibility and payable-total components may reduce uncertainty and help the shopper decide whether to continue to checkout.

This concept is the lead recommendation because both funnel stages underperform and the relative gap is larger at cart-to-purchase (about 25% vs 18% at view-to-cart). The cart-stage focus is a prioritisation choice, not a diagnosed cause: REES46 does not contain shipping fees, delivery estimates, returns-policy data, cart-page exposures or checkout-start events.

The cart summary should show:
1. **Delivery fee:** a current fulfilment quote. If a postcode/address is required, state that clearly; do not guess the amount.
2. **Delivery estimate:** a current fulfilment window with source/freshness; otherwise an unavailable state.
3. **Returns:** approved, item-specific eligibility and conditions from the current policy source; otherwise unavailable.
4. **Payable total:** subtotal plus any known delivery/tax components, reconciled with checkout. Label unresolved charges explicitly.

A production version requires an authoritative quote service, current returns policy, checkout reconciliation, freshness/error states, accessibility and privacy review. The concept should never show a fabricated fee, delivery promise or return window.

### Validation before build

Conduct 5–8 real shopper interviews/usability sessions focused on what people need to know after add-to-cart. Also audit fulfilment quote, returns-policy and checkout data sources with their operational owners. No primary shopper interviews were completed; the Google Form received zero responses. No interview findings are claimed.

### Experiment implications

If the problem is validated and current traffic is sufficient, randomise eligible users at cart stage with persistent user-level assignment. The primary metric should be seven-day same-product purchase per unique eligible cart user, intent-to-treat. Secondary metrics may include checkout start, quote success, returns-summary engagement and purchase latency. Guardrails should include item removal, quote failures, checkout errors, performance, cancellations/returns when available, order value and contribution margin.

The historical 19.05% rate is a product-session metric, not a unique-user baseline. A rough session-based sensitivity for a 20% relative lift to 22.86% needs approximately 1,791 sessions per arm (3,582 total), which is about 21.9 months at the observed 819 target carts over five months, before seven-day maturation. This is an optimistic lower bound, not final power analysis. No test is approved or run. The previous plan using the 5.34% first-view cohort rate and 7,604 users per arm is withdrawn because it mixed funnel stages and populations.

### Secondary concept: Product Confidence Panel (pre-cart)

The Product Confidence Panel remains a separate product-page concept with expandable product specifications, verified reviews, seller/provenance, delivery and returns information. It may support add-to-cart decisions but does not directly treat the measured post-cart gap. If pursued, its primary metric should be add-to-cart per eligible unique-user first product-page exposure, with seven-day same-product purchase as a downstream secondary metric.

Only current, source-backed information should appear in a real implementation. Missing catalogue, review, seller, delivery or policy data must be labelled unavailable. The sample content in this prototype is fictional and explicitly marked as such.

### Prioritisation

The roadmap order is to validate the cart-stage problem and source-data dependencies first, then decide whether to build Cart Clarity. Keep the Confidence Panel secondary. Its earlier RICE score (~1,471) used illustrative assumptions and is not a validated business case. Cart Clarity remains unscored because the dataset has no cart-page reach, delivery/returns evidence or completed primary research. Do not present the two concepts as a quantitative RICE ranking.

## 10. Interactive prototype: what is implemented

The frontend is a React/TypeScript application using the TanStack Start/Router and Vite toolchain. Its primary entry point now foregrounds the **Cart Clarity Summary** as the lead, cart-stage product hypothesis. The user can open the simulated bag to inspect the cart concept.

The cart summary displays explicit unavailable states for delivery fee, delivery estimate, returns eligibility and payable total. These are intentionally not replaced with invented sample values. The cart and save interactions are local simulated state; opening the drawer does not create an order or call a production service.

The Product Confidence Panel remains available on the product page as a clearly labelled **secondary, pre-cart concept**. Its product details, ratings, reviews, seller, delivery and returns examples are fictional layout placeholders, not real information about either Grattol SKU.

The prototype event log is simulated frontend state. Events are not sent to an analytics backend and do not contain production identity, persistent experiment assignment or real session tracking. The app does not connect to REES46, catalogue, inventory, fulfilment, policy, checkout, payment, orders or production analytics.

The prototype communicates the intended interaction and the evidence boundary. It is not a shipped feature, live store or validated solution.

## 11. Secondary research and primary research status

The research section separates four evidence types:

- **Project dataset:** observed REES46 event behaviour. This is the source for the funnel and SKU findings, but it is historical and observational.
- **Public secondary research:** PwC India material and LocalCircles/Moneylife reporting provide broad context about online-shopping information, reviews, authenticity and returns. They do not explain the behaviour of the two target SKUs. LocalCircles figures are self-reported survey findings and should not be treated as independently authenticated market prevalence.
- **Community anecdotes:** selected Reddit discussions illustrate possible shopper concerns. They are not representative research and are not evidence about Grattol.
- **Product hypotheses:** proposed explanations and feature benefits remain untested.

No primary shopper interviews were completed. The Google Form received zero responses. Therefore, the project makes no claims about interview findings or participant feedback. Conducting 5–8 real shopper interviews remains a validation task before treating the proposed user problem as established.

## 12. Prioritisation: RICE as a directional tool

The PRD retains the earlier illustrative RICE comparison for a Product Confidence Panel, a targeted discount and personalised recommendations. The panel's approximate score is 1,471 using assumed reach, impact, confidence and effort; it is not a validated business case.

**This score does not make the panel the lead recommendation.** The Cart Clarity Summary is prioritised for validation because the relative cart-to-purchase gap (about 25%) is larger than the view-to-cart gap (about 18%). It is deliberately **not scored**: the historical data has no cart-page reach, delivery/returns evidence or completed primary research from which to estimate reach, impact, confidence or effort responsibly.

RICE should not be used to compare a scored pre-cart idea against an unscored cart-stage idea as if the result were objective. The next decision is to validate the cart-stage user problem and operational dependencies, then reassess scope, effort and reach. The numeric scores for the other options remain directional planning assumptions only; sensitivity scenarios can reverse their order.

## 13. Experiment decision

**No A/B test is approved or has been run.** The lead recommendation is to validate the cart-stage hypothesis first; do not jump directly to an experiment.

### If testing the primary Cart Clarity Summary

First complete 5–8 real shopper interviews/usability sessions and verify that current fulfilment, returns and checkout sources can supply accurate values. No primary interviews were completed for this case study; the Google Form received zero responses.

If the problem is validated and traffic is sufficient:
- Randomise eligible users at cart stage with persistent user-level assignment.
- Use seven-day same-product purchase per unique eligible cart user as the primary intent-to-treat metric.
- Track checkout start, delivery-quote success, returns-summary engagement and purchase latency as secondary diagnostics.
- Guard against item removal, quote failures, checkout errors, page-performance regressions, cancellations/returns when available, average order value and contribution-margin deterioration.
- Log eligibility and assignment in both arms; record summary exposure and quote/policy states separately.

A rough two-proportion calculation for a 20% relative lift from 19.05% to 22.86%, using 5% two-sided alpha and 80% power, gives approximately 1,791 sessions per arm or 3,582 sessions total. At the historical rate of 819 target cart sessions over five months, that would take approximately 21.9 months of acquisition before allowing seven days for outcome maturation. This is an optimistic session-based lower bound. A real test should randomise users, and repeat sessions per user can reduce the number of independent observations and increase the time needed. The historical target traffic does not support proceeding with that test as proposed.

The old proposal using a 5.34% first-view-to-purchase user-level cohort rate and 7,604 users per arm is withdrawn because it mixed populations and funnel stages.

### If testing the secondary Product Confidence Panel

The panel appears on the product page before cart, so a stage-aligned test would use add-to-cart per eligible unique-user first product-page exposure as the primary metric. Same-product purchase within seven days is a downstream secondary metric. Cart removal and page performance are guardrails; panel-section interactions are diagnostic, not success metrics.

The baseline and sample size for this separate pre-cart test have not been calculated. They must be recomputed from a stage-matched eligible population and current traffic. Persistent user-level assignment and exposure logging in both arms are required.

## 14. Technical implementation and repository guide

The main repository areas are:

| Path | Purpose |
|---|---|
| README.md | Project summary, status, reproducibility note and repository map |
| data/README.md | Dataset source and setup instructions |
| notebooks/01_product_analytics_case_study.ipynb | Analysis notebook with saved outputs |
| sql/01_data_quality.sql | Source quality and event-volume query |
| sql/02_category_7d_attribution.sql | Category-level cart and seven-day purchase attribution |
| sql/03_grattol_funnel_comparison.sql | Target versus other-Grattol funnel comparison |
| sql/04_grattol_user_cohort.sql | Separate first-view user cohort |
| sql/05_grattol_product_selection_ranking.sql | Retrospective SKU ranking |
| sql/06_january_diagnostic.sql | Monthly target-SKU and context diagnostic |
| outputs/ | Reproduced CSV tables and analysis manifest |
| reports/reproduction_audit.md | Detailed counts, definitions, reproduction audit and caveats |
| reports/methodology_and_findings.md | Metric definitions and analytical findings |
| reports/PRD.md | Product requirements and proposed experiment design |
| reports/decision_memo.md | Product decision, trade-offs and next actions |
| reports/research_sources.md | Secondary research sources and their limitations |
| frontend/ | React/TypeScript interactive prototype source |
| src/sample_size.py | Illustrative session-based cart-stage sample-size sensitivity calculation; not a final user-level power analysis |
| src/reproduce_analysis.py | pandas chunked ingestion + SQLite attribution pipeline that generates `outputs/*.csv` and the manifest |
| tests/test_reproduce_analysis_smoke.py | Synthetic five-file end-to-end smoke test for the reproduction CLI |
| src/run_duckdb_validation.py | Native DuckDB validation runner for a DuckDB-enabled environment |

### Reproduction status

All five monthly source files were processed on 23 December 2026 using Python sqlite3 and pandas. This implementation mirrored the matching logic represented in the repository SQL and generated the committed CSV outputs. The category and focused Grattol headline metrics reproduce the previously reported totals.

The repository now includes `src/reproduce_analysis.py`, the SQLite + pandas pipeline for loading all five raw monthly files, building the cart/view/purchase attribution tables and exporting the CSV outputs under `outputs/`. Run `python src/reproduce_analysis.py` after placing the five decompressed CSV files in `data/raw/`. The five-file reproduction's nine core output tables were re-exported from the prepared SQLite working database and matched the committed versions exactly during the packaging check; the added cross-SKU January tables are also generated by the script. Raw files and the SQLite working database remain excluded from Git. The SQL files are DuckDB-oriented, but DuckDB was unavailable during the original run, so they were **not executed natively** and engine parity is **not yet verified**. Use `src/run_duckdb_validation.py` in a DuckDB-enabled environment for a separate side-by-side check. Do not describe native DuckDB execution as completed until that step has actually been run and checked.

To reproduce locally, download the five named source CSVs from the source linked in data/README.md, place them in data/raw/, install the dependencies in requirements.txt, and run `python src/reproduce_analysis.py --data-dir data/raw --output-dir outputs --db-path data/analysis.sqlite` from the repository root. Then open the notebook to inspect the generated tables. For native DuckDB parity, install DuckDB and run the validation script after the raw files are in place. The raw files and temporary SQLite database remain excluded from Git.

## 15. Limitations and what the project does not claim

1. The event history is from 2019–2020 and does not establish present-day shopper behaviour.
2. The data is observational; the conversion difference is not causal.
3. A cart without a matched purchase is not confirmed abandonment.
4. No revenue uplift or recoverable-revenue estimate has been established.
5. The currency/unit for the price field was not verified.
6. The original reason for selecting the two target products was not recorded; the SKU ranking is retrospective.
7. January's target-product activity decline is not explained by the available event fields. Stock, merchandising, catalogue and SKU-specific instrumentation explanations cannot be separated.
8. No primary interviews were completed; the form received zero responses.
9. Public reports and community posts are contextual, not product-specific causal evidence.
10. The prototype uses fictional demo content and local simulated state; it has no production integrations.
11. No feature has shipped and no A/B test has been run.
12. Native DuckDB SQL execution and side-by-side engine parity remain outstanding.
13. The committed SQLite + pandas runner should be executed from a clean environment with the five raw CSVs before claiming a fully independent clean-machine reproduction.

## 16. Recommended next work

1. Conduct 5–8 real interviews/usability sessions with online cosmetics shoppers focused on post-cart uncertainty. Record actual responses; do not infer findings from the zero-response Google Form.
2. Audit current fulfilment quote, returns-policy and checkout-total sources with the responsible operational owners. Confirm freshness, item-level policy handling, error states and reconciliation.
3. Establish current eligible target-SKU cart traffic and unique-user volumes. Decide whether a two-SKU test is feasible or whether validation should broaden to a justified population.
4. Decide whether the evidence supports building Cart Clarity, testing another intervention or making no change. Only then write the final experiment/power plan.
5. Run the native DuckDB validation script against the five source CSVs and compare row-level results with the committed SQLite/pandas outputs.
6. Investigate inventory/availability, listing placement, catalogue changes and SKU-specific instrumentation before assigning a cause to the January activity decline.
7. Keep the Product Confidence Panel as a separate secondary pre-cart idea. If pursued, reproduce a stage-matched add-to-cart baseline using current eligible unique users.

---

**Bottom line:** the project delivers a historical funnel analysis with a committed SQLite + pandas runner, a transparent retrospective reason for focusing on two Grattol SKUs, a January activity diagnostic, a lead cart-stage Cart Clarity Summary hypothesis to validate, a secondary pre-cart Product Confidence Panel, an interactive concept prototype and a cautious experiment-feasibility decision. It does not claim a proven root cause, validated customer insight, revenue opportunity, causal uplift, production implementation or experiment result.
