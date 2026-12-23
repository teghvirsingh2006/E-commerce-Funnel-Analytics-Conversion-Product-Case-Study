# Product decision memo

**Decision:** Keep the Product Confidence Panel as a portfolio concept, but do not approve an A/B test or claim that it addresses the measured cart-to-purchase gap. The product-page concept is pre-cart; the observed conversion gap occurs after cart.

## Problem

The reported comparison for Grattol products `5885420` and `5885419` in category `1487580005092295511` is:

- Target products: **156 / 819 = 19.05%** seven-day cart-to-purchase.
- Other Grattol: **1,218 / 4,825 = 25.24%**.
- View-to-cart: **10.55% vs 12.85%**.
- Matched cart removal: **23.69% vs 21.95%**.

These are historical observational figures, not independently reproduced outputs in the current notebook. The cause is unknown.

## Opportunity size

The gap is **6.19 percentage points**. Closing all of it on the 819 historical target cart sessions would correspond to **about 51 additional matched purchases over five months**:

`819 × (25.24% − 19.05%) ≈ 50.7`.

This is a descriptive gap-closure scenario, not a forecast, causal uplift or expected impact of the proposed panel. It is a small target-SKU opportunity and should not be framed as a large revenue lever.

## Product decision

Retain the Product Confidence Panel as a design hypothesis: make product details, reviews, seller/provenance, delivery and returns easier to assess. The prototype now uses explicit fictional demo content to show how each section could look. No sample values are real catalogue, review, seller, fulfilment or policy data; a production implementation must use verified sources or omit the field.

The panel is pre-cart and therefore does not directly treat the post-cart metric above. A panel experiment should measure add-to-cart per eligible first product-page exposure as its primary outcome, with same-product purchase in seven days as a secondary outcome. Baseline and sample size must be recalculated from a reproduced dataset. Do not reuse the earlier 5.34% first-view-to-purchase cohort plan as though it tested cart-to-purchase.

A direct cart-stage test would need a cart-stage treatment. At a 20% relative lift from 19.05% to 22.86%, a rough two-proportion calculation needs about 1,791 sessions per arm / 3,582 total. Historical target traffic was only 819 cart sessions across five months, implying about 21.9 months before outcome maturation. This is an optimistic session-level lower bound; user-level randomisation may require longer. **Do not run that test on the current historical volume.**

## Product selection and January anomaly

The original rationale for choosing these two SKUs was not recorded as an executable ranking query. A new query, `sql/05_grattol_product_selection_ranking.sql`, ranks all eligible Grattol products in the category using a leave-one-out, volume-weighted peer baseline and shows a gap-close scenario. Run it on all five files before claiming the targets were objectively top-ranked.

January 2020 had only **22 target cart sessions**, compared with 192, 297, 221 and 87 in the other reported months. The new `sql/06_january_diagnostic.sql` compares target SKU views/carts/users/sessions and event-type volumes with other Grattol and storewide activity. REES46 event logs do not contain inventory snapshots, so the query can identify tracking or product-interest patterns but cannot prove stockout. Until it is run, stock, product availability, demand and instrumentation remain open explanations.

## Trade-offs and next actions

- Keep product confidence content modular; only show verified information in a real store.
- Do not infer authenticity or promise delivery/returns without an authoritative source.
- Do not use discounts or checkout redesign as fixes without evidence of their respective problems.
- Reproduce all five raw monthly files and inspect the saved tables/figures before using the numerical findings externally.
- Conduct the product ranking and January diagnostic before finalising target selection or root-cause language.
- Consider real shopper interviews/usability tests; no primary interviews were completed in this case study.

## Limitations

REES46 is historical (2019–2020) and observational. No feature shipped, no experiment ran and no primary shopper interviews were completed. The notebook currently has no execution outputs. The data files are not committed; the current working archive was incomplete. The prototype is a frontend concept with simulated interactions, not a production store.
