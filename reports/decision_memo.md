# Product decision memo

**Decision:** Keep the Product Confidence Panel as a portfolio concept, but do not approve an A/B test or claim that it addresses the measured cart-to-purchase gap. The product-page concept is pre-cart; the observed conversion gap occurs after cart.

## Problem

The reported comparison for Grattol products `5885420` and `5885419` in category `1487580005092295511` is:

- Target products: **156 / 819 = 19.05%** seven-day cart-to-purchase.
- Other Grattol: **1,218 / 4,825 = 25.24%**.
- View-to-cart: **10.55% vs 12.85%**.
- Matched cart removal: **23.69% vs 21.95%**.

These figures have now been reproduced from all five monthly source files using a Python sqlite3 + pandas implementation of the repository's matching definitions. The DuckDB SQL files were not run natively in this execution environment; direct DuckDB parity validation remains. The cause is unknown.

## Opportunity size

The gap is **6.19 percentage points**. Closing all of it on the 819 historical target cart sessions would correspond to **about 51 additional matched purchases over five months**:

`819 × (25.24% − 19.05%) ≈ 50.7`.

This is a descriptive gap-closure scenario, not a forecast, causal uplift or expected impact of the proposed panel. It is a small target-SKU opportunity and should not be framed as a large revenue lever.

## Product decision

Retain the Product Confidence Panel as a design hypothesis: make product details, reviews, seller/provenance, delivery and returns easier to assess. The prototype now uses explicit fictional demo content to show how each section could look. No sample values are real catalogue, review, seller, fulfilment or policy data; a production implementation must use verified sources or omit the field.

The panel is pre-cart and therefore does not directly treat the post-cart metric above. A panel experiment should measure add-to-cart per eligible first product-page exposure as its primary outcome, with same-product purchase in seven days as a secondary outcome. Baseline and sample size must be recalculated from a reproduced dataset. Do not reuse the earlier 5.34% first-view-to-purchase cohort plan as though it tested cart-to-purchase.

A direct cart-stage test would need a cart-stage treatment. At a 20% relative lift from 19.05% to 22.86%, a rough two-proportion calculation needs about 1,791 sessions per arm / 3,582 total. Historical target traffic was only 819 cart sessions across five months, implying about 21.9 months before outcome maturation. This is an optimistic session-level lower bound; user-level randomisation may require longer. **Do not run that test on the current historical volume.**

## Product selection and January anomaly

The original rationale for choosing these two SKUs was not recorded. The retrospective all-SKU ranking (at least 50 eligible carts per SKU), using a leave-one-out volume-weighted peer baseline multiplied by cart volume, puts **5885420 #1** (523 carts; 19.31% vs 24.96% peers; gap-close scenario 29.5) and **5885419 #2** (296 carts; 18.58% vs 24.75%; scenario 18.3) among 21 eligible SKUs. The next SKU's scenario is 5.8. This now provides a transparent retrospective selection rationale, but not proof of the original selection process.

January 2020 had only **22 eligible target cart product-sessions**. The diagnostic shows that combined target raw views were **588** (−75% versus the other-month average), raw cart events **135** (−89%), target view product-sessions **489** (−73%) and eligible cart product-sessions **22** (−89%). Distinct target viewers fell 76%. By contrast, other Grattol view product-sessions were 8,750 (+21.5% versus the other-month average) and storewide event volume was 4.26M (+3.8%). This is a target-SKU-specific exposure/activity drop, not a platform-wide tracking outage. It makes a cart-event-only tracking loss less likely because product views also fell. But there are no inventory snapshots, listing-position logs, catalog-change records or instrumentation-health logs, so stock/availability, merchandising visibility or demand, catalog changes and SKU-specific tracking cannot be distinguished. February remained lower than earlier months (87 eligible target carts).

## Cart-stage proposal: Cart Clarity Summary

The Product Confidence Panel is displayed before cart, so it is not the treatment for the measured post-cart gap. Add a separate **Cart Clarity Summary** in the cart that shows the current delivery charge / delivery estimate, return eligibility and key return conditions, and a reconciled payable-total breakdown before the shopper continues to checkout.

**Hypothesis only:** making delivery and returns terms visible before checkout may reduce uncertainty after add-to-cart and improve seven-day same-product purchase conversion. The REES46 data contains no delivery fees, delivery promises, returns policies or cart-page exposure events, so it cannot establish this as the cause of the observed gap. Current operational sources and shopper validation are required.

A future test should randomise eligible users at cart stage, persist assignment across sessions, and use seven-day same-product purchase per unique eligible cart user as the primary intent-to-treat metric. Checkout start (once instrumented), quote/returns engagement and purchase latency can be secondary diagnostics. Guardrails should include item removal, quote failures, checkout errors, page performance, cancellations/returns when available, and order value/margin. The 19.05% historical baseline is session-level; it is not a user-level baseline for power calculations. The existing 1,791-per-arm estimate remains a rough session-based feasibility illustration, not final sizing. No test is approved or run.

## Trade-offs and next actions

- Keep product confidence content modular; only show verified information in a real store.
- Treat the cart-stage Cart Clarity Summary as a separate, stage-aligned hypothesis for the post-cart gap; source actual fulfilment quotes and approved returns policies before showing values.
- Do not infer authenticity or promise delivery/returns without an authoritative source.
- Do not use discounts or checkout redesign as fixes without evidence of their respective problems.
- Run `python src/reproduce_analysis.py` against the five raw files to regenerate the SQLite + pandas outputs. Separately run the DuckDB SQL files natively in a DuckDB-enabled environment and compare row-level results against those outputs.
- Check current catalogue/inventory, listing placement, assortment changes and SKU-specific instrumentation logs before assigning a cause to the January decline.
- Consider real shopper interviews/usability tests; no primary interviews were completed in this case study.

## Limitations

REES46 is historical (2019–2020) and observational. No feature shipped, no experiment ran and no primary shopper interviews were completed. Committed CSV outputs now show the full five-file reproduction. Raw data files and the intermediate SQLite database are not committed. The notebook's saved tables are a compact display of these outputs; direct DuckDB parity validation remains. The prototype is a frontend concept with simulated interactions, not a production store.
