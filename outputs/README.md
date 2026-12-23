# Reproduced analysis outputs

These CSVs were generated on 23 December 2026 from all five REES46 cosmetics event partitions:
`2019-Oct.csv`, `2019-Nov.csv`, `2019-Dec.csv`, `2020-Jan.csv`, and `2020-Feb.csv`.

## Execution method and caveat

The data was processed using Python `sqlite3` + pandas because DuckDB was unavailable in the execution environment. The SQLite implementation mirrors the repository's DuckDB query definitions and attribution rules. The five raw source CSVs and the intermediate SQLite database are deliberately excluded from Git. The current DuckDB SQL files were not executed natively in this run; perform a side-by-side DuckDB validation in a DuckDB-enabled environment before treating engine parity as fully verified.

The reporting cutoff for complete seven-day follow-up is **2020-02-22 23:59:59 UTC**. The latest source event is **2020-02-29 23:59:59 UTC**.

## Key reproducibility checks

- 20,692,840 source events across five files.
- 1,639,358 unique users; 4,535,941 unique sessions; 54,571 unique products.
- Category `1487580005092295511`: 38,523 eligible carted product-sessions; 10,336 matched purchases (26.83%).
- Category `1487580007675986893`: 38,562 eligible carted product-sessions; 10,483 matched purchases (27.18%).
- Target Grattol SKUs: 819 carts; 156 matched purchases (19.05%). Other Grattol: 4,825 carts; 1,218 matched purchases (25.24%).
- Cross-SKU-deduplicated January comparison is saved in `january_target_pair_comparison.csv`; the raw per-SKU monthly diagnostic is saved in `january_diagnostic_by_month.csv`.
- Retrospective ranking selects SKU `5885420` at rank 1 and SKU `5885419` at rank 2 among 21 eligible Grattol SKUs, using a leave-one-out, volume-weighted peer conversion baseline and a minimum of 50 cart sessions.
- January target SKU volume decline is product-specific; storewide and other-Grattol events remain stable. The pair-level distinct user/session table de-duplicates people across both target SKUs. The source events do not contain stock snapshots, so inventory and product-specific instrumentation explanations cannot be distinguished.

**Interpretation:** A cart with no matched purchase is not confirmed abandonment. The 51-purchase gap-closure arithmetic is a scenario, not an expected or causal lift. January diagnosis is observational and cannot prove stockout or tracking failure.
