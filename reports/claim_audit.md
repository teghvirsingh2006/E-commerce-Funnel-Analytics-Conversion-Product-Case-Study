# Project claim audit

**Audit date:** 24 December 2026  
**Repository:** `teghvirsingh2006/E-commerce-Funnel-Analytics-Conversion-Product-Case-Study`

This audit compares the repository with the CV text shared in the conversation and checks the claims raised during review.

## Claims checked

| Claim | Present in repository? | Current CV text supplied in chat? | Conclusion |
|---|---|---|---|
| Kaypro funnel, including 1.75% vs 11.75% | No | No | Do not include this claim for this project unless the underlying analysis is added and reproducible. |
| Cross-brand performance comparison | No broad cross-brand benchmark found | No | Do not claim a multi-brand comparison. The repository contains a Grattol target-SKU vs other-Grattol peer comparison, which is within the same brand. |
| Retention heatmap | No | No | Do not claim a retention heatmap or cohort-retention visual. |
| Ranking 21 Grattol products | Yes | Yes | Supported by `outputs/grattol_product_selection_ranking.csv` and the documented leave-one-out, volume-weighted peer-gap method. |
| Two underperforming Grattol products: 19.05% vs 25.24% | Yes | Yes | Supported as an observational seven-day cart-to-purchase comparison: 156/819 vs 1,218/4,825. |
| Seven-day cross-session attribution | Yes | Yes | Implemented in the documented analysis logic; purchase events are attributed to the latest eligible preceding same-user/same-product cart. |
| PRD, RICE and interactive React prototype | Yes | Yes | Supported, with an important qualification: RICE inputs are illustrative; prototype interactions are simulated; no feature shipped. |

## Important scope distinction

The existing Grattol comparison is not a comparison across different brands. It compares two Grattol target SKUs with other Grattol products in the same category. The project contains a first-view Grattol user cohort, but it is not a retention heatmap and should not be labelled as one.

## CV wording that matches the repository

A defensible project bullet is:

> Ranked 21 eligible Grattol products using a leave-one-out, volume-weighted peer conversion benchmark; identified two SKUs with a 19.05% seven-day cart-to-purchase rate versus 25.24% for other Grattol products.

Do not add Kaypro, cross-brand benchmarking, retention heatmaps, confirmed abandoned carts, recovered revenue or measured product uplift unless corresponding analysis and validation are added.
