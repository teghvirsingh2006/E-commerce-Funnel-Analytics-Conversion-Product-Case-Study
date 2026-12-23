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

The initial analytical question was whether shoppers who viewed and added certain products to cart were less likely to make a same-product purchase than shoppers of comparable products.

The focused comparison is between:
- Target products: Grattol product IDs 5885420 and 5885419.
- Comparison group: other Grattol products in category 1487580005092295511.

The observed difference appears after cart. The proposed Product Confidence Panel, however, is placed on the product page before cart. That distinction matters: the product concept may improve the information available to a shopper before adding an item, but it does not directly intervene at the cart stage where the measured conversion gap occurs.

The project therefore treats the product panel as a hypothesis to explore, not as a proven fix for the measured gap.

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

## 9. Product hypothesis and proposed solution

### Hypothesis

A shopper may find it difficult to assess a product confidently when relevant product information, reviews, seller details, delivery information or returns information is hard to find or is not presented together. A clear, source-backed information panel may help shoppers make a more informed product-page decision.

This is a hypothesis, not a proven explanation for the target products' lower cart-to-purchase rate. Price, availability, catalogue placement and tracking issues remain plausible alternative explanations.

### Proposed Product Confidence Panel

The PRD proposes a responsive panel near the product-page purchase controls, with expandable sections for:

1. Product details and specifications.
2. Verified-purchase reviews and photos/swatches where trustworthy data exists.
3. Seller and provenance information; authenticity claims only when verified.
4. Delivery information from the current fulfilment source.
5. Returns information from the current policy source.

The panel should show a clear unavailable state when a trustworthy source is missing. It must not invent ingredients, ratings, customer testimonials, certifications, stock, delivery dates or return promises. The proposal does not include an AI beauty diagnosis, personalised recommendations, coupon strategy, checkout redesign or production payment/order functionality.

### Acceptance and launch requirements

The PRD requires source-backed current catalogue data, approved verified-purchase reviews, verified seller/provenance details, authoritative delivery estimates and current returns policies. It also calls for responsive behaviour, accessible controls, graceful unavailable states, reliable event instrumentation and persistent user-level experiment assignment if a test is eventually approved.

A launch would depend on data-source availability, privacy/legal review, freshness checks, accessibility and performance QA, and a validated experiment measurement plan. If reliable data cannot be connected, the panel should be narrowed to fields that can be verified or should not launch.

### Separate cart-stage proposal for the post-cart problem

The Product Confidence Panel above is a **pre-cart** information concept. It may affect whether someone adds a product, but it does not directly treat the lower cart-to-purchase rate. To respond to the measured stage, I added a separate **Cart Clarity Summary** concept inside the cart.

The hypothesis is that a shopper may hesitate after adding an item if delivery charges, delivery timing or return eligibility are unclear. A cart summary would make three things visible before checkout:
- Delivery fee and expected delivery window from the current fulfilment quote. If a postcode is required, show that requirement and request it; do not invent an estimate.
- Return eligibility, the approved return window and relevant item-specific conditions from the current returns-policy source.
- A payable-total breakdown that reconciles with checkout, clearly labelling amounts that still need calculation.

This is a **hypothesis, not a diagnosed root cause**. The REES46 history does not contain shipping charges, delivery estimates, return-policy data, cart-page exposures or checkout-start events. The historical funnel cannot tell us whether a lack of this information caused the gap. Current fulfilment/policy integrations and shopper validation are necessary before this could be launched.

The cart-stage test would be distinct from the product-page panel test. For the cart summary, the proposed primary metric is seven-day same-product purchase per unique eligible target-product cart user, randomised and analysed intent-to-treat with persistent user assignment. Checkout-start, quote display, returns-summary engagement and purchase latency can be secondary diagnostics. Guardrails include cart removal, quote failures, checkout errors, performance and, when available, cancellation/return rate and order value/margin. The historical 19.05% baseline is session-level and cannot be used unchanged to power a user-randomised test. The current sample-size illustration is not a final test design.

## 10. Interactive prototype: what is implemented

The frontend is a React and TypeScript application using the TanStack Start/Router and Vite toolchain. Its source is included in the repository under frontend/.

The prototype provides:
- A switcher between target product IDs 5885420 and 5885419.
- A product-page concept with a Product Confidence Panel.
- Expandable sections for product details, reviews, seller/authenticity information, delivery and returns.
- Simulated save and cart controls.
- Evidence, PRD, decision/rationale and RICE views in drawers.
- A local event log showing sample interactions.
- A cart-stage Cart Clarity Summary concept showing where delivery cost/timing and returns information would appear. The displayed values are explicit unavailable states, not invented service terms.

The visible sample product, review, seller, delivery and returns fields are explicitly labelled **DEMO CONTENT — FICTIONAL SAMPLE — NOT LIVE SHOP DATA**. For example, the sample rating, seller name, delivery time and returns window are placeholders for showing layout only. They are not claims about Grattol or either target SKU.

The event log is also simulated frontend state. The code records local interaction events such as panel visibility, section expansion/collapse, review/delivery clicks, product switching and prototype cart/save actions. These events are not sent to an analytics backend and do not contain production user identity, persistent experiment assignment or real session tracking.

The prototype does not connect to REES46, a live catalogue, inventory, sellers, reviews, fulfilment, payments, orders or production analytics. Its purpose is to communicate the proposed interaction and demonstrate the decision evidence alongside the UI, not to operate as a store.

## 11. Secondary research and primary research status

The research section separates four evidence types:

- **Project dataset:** observed REES46 event behaviour. This is the source for the funnel and SKU findings, but it is historical and observational.
- **Public secondary research:** PwC India material and LocalCircles/Moneylife reporting provide broad context about online-shopping information, reviews, authenticity and returns. They do not explain the behaviour of the two target SKUs. LocalCircles figures are self-reported survey findings and should not be treated as independently authenticated market prevalence.
- **Community anecdotes:** selected Reddit discussions illustrate possible shopper concerns. They are not representative research and are not evidence about Grattol.
- **Product hypotheses:** proposed explanations and feature benefits remain untested.

No primary shopper interviews were completed. The Google Form received zero responses. Therefore, the project makes no claims about interview findings or participant feedback. Conducting 5–8 real shopper interviews remains a validation task before treating the proposed user problem as established.

## 12. Prioritisation: RICE as a directional tool

The PRD compares the panel with a targeted discount, personalised recommendations and checkout redesign using illustrative RICE assumptions.

The three-month reach assumption is calculated as 21,018 historical first-view users divided by five months and multiplied by three months, giving approximately 12,611 users. It is a historical extrapolation, not a forecast of current traffic.

The base assumptions are:
- Product Confidence Panel: impact 0.5, confidence 35%, effort 1.5 cross-functional person-months; score approximately 1,471.
- Cart Clarity Summary: not scored (reach, impact, confidence and effort are not yet supported by cart-stage source data or shopper validation).
- Targeted discount: impact 0.5, confidence 20%, effort 1.5 person-months; score approximately 841.
- Personalised recommendations: impact 0.25, confidence 15%, effort 3.0 person-months; score approximately 158.
- Checkout redesign: not scored because the available analysis does not establish checkout-stage exposure or a checkout-specific problem.

The Cart Clarity Summary is kept outside the numerical RICE ranking until delivery/returns data sources and shopper evidence can support its reach, impact, confidence and effort assumptions.

The RICE score is reach × impact × confidence ÷ effort. The inputs are planning assumptions, not validated estimates, and sensitivity scenarios show that the ranking can change. RICE is used to structure a discussion, not to prove that the panel is the correct intervention.

## 13. Experiment decision

**No A/B test is approved or has been run.**

The earlier proposal used a 5.34% first-view-to-purchase user-level cohort rate to size a test, but that was not the same population or funnel stage as the 19.05% cart-to-purchase metric. The old 20% relative MDE / 7,604-per-arm plan is withdrawn and must not be presented as a valid test design.

### If testing the pre-cart panel

Because the panel appears on the product page before cart, the proposed primary metric is add-to-cart per eligible unique-user first product-page exposure. Same-product purchase within seven days is a downstream secondary metric. Cart removal and page performance are guardrails; panel-section interactions are diagnostic metrics, not success metrics.

The baseline and sample size for this test have not been calculated. They must be recomputed from a stage-matched eligible population and current traffic. User-level assignment must be persistent, exposure logging must include both arms, and the analysis should be intent-to-treat.

### If testing the cart-to-purchase problem directly

A direct test of the measured post-cart difference would need an intervention at the cart stage. A rough two-proportion calculation for a 20% relative lift from 19.05% to 22.86%, using 5% two-sided alpha and 80% power, gives approximately 1,791 sessions per arm or 3,582 sessions total.

At the historical rate of 819 target cart sessions over five months, that would take approximately 21.9 months of acquisition, before allowing seven days for outcome maturation. This is an optimistic session-based lower bound. A real test should randomise users, and repeat sessions per user can reduce the number of independent observations and increase the time needed. The historical target traffic does not support proceeding with that test as proposed.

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

1. Run the native DuckDB validation script against the five source CSVs and investigate any row-level mismatch against the committed SQLite/pandas outputs.
2. Conduct 5–8 real interviews with online cosmetics shoppers; document actual responses without extrapolating beyond the sample.
3. Investigate current inventory/availability, listing placement, catalogue changes and SKU-specific event instrumentation before assigning a cause to the January decline or historical conversion gap.
4. Validate which catalogue, review, seller, fulfilment and policy fields can be sourced authoritatively. Keep unsupported fields unavailable.
5. If a real product team wants to test the pre-cart panel, first reproduce an add-to-cart baseline on current eligible unique-user traffic, validate event instrumentation and calculate a new power plan.
6. Do not run a direct cart-stage test on the historical target traffic assumptions; revisit only if current traffic is materially higher or the intervention and eligible population change.

---

**Bottom line:** the project delivers a reproducible historical funnel analysis with a committed SQLite + pandas runner, a transparent retrospective reason for focusing on two Grattol SKUs, a January activity diagnostic, a pre-cart product-page concept, a separate cart-stage Cart Clarity Summary hypothesis, an interactive demo and a cautious stage-aligned experiment decision. It does not claim a proven root cause, validated customer insight, revenue opportunity, causal uplift, production implementation or experiment result.
