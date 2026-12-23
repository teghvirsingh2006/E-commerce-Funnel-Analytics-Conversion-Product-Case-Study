#!/usr/bin/env python3
"""Run the repository SQL files with DuckDB and save a separate parity bundle.

This is the native DuckDB validation path. The committed outputs/ CSVs were
produced with sqlite3 + pandas and are not silently overwritten by this script.
Place all five source CSVs in data/raw/ before running.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import duckdb

MONTHS = ["2019-Oct", "2019-Nov", "2019-Dec", "2020-Jan", "2020-Feb"]
QUERIES = {
    "01_data_quality": "01_data_quality.sql",
    "02_category_7d_attribution": "02_category_7d_attribution.sql",
    "03_grattol_funnel_comparison": "03_grattol_funnel_comparison.sql",
    "04_grattol_user_cohort": "04_grattol_user_cohort.sql",
    "05_grattol_product_selection_ranking": "05_grattol_product_selection_ranking.sql",
    "06_january_diagnostic": "06_january_diagnostic.sql",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--sql-dir", type=Path, default=Path("sql"))
    parser.add_argument(
        "--output-dir", type=Path, default=Path("outputs/duckdb_validation")
    )
    args = parser.parse_args()

    missing = [f"{month}.csv" for month in MONTHS if not (args.data_dir / f"{month}.csv").is_file()]
    if missing:
        raise FileNotFoundError(
            "Missing source partitions: " + ", ".join(missing)
            + ". See data/README.md."
        )

    args.output_dir.mkdir(parents=True, exist_ok=True)
    data_glob = (args.data_dir / "*.csv").resolve().as_posix()
    data_glob_sql = "'" + data_glob.replace("'", "''") + "'"

    con = duckdb.connect(":memory:")
    try:
        # Independent source-file coverage and volume check.
        quality = con.execute(
            f"""
            SELECT count(*) AS total_events,
                   count(DISTINCT user_id) AS unique_users,
                   count(DISTINCT user_session) AS unique_sessions,
                   count(DISTINCT product_id) AS unique_products,
                   max(CAST(event_time AS TIMESTAMP)) AS max_event_time_utc
            FROM read_csv_auto({data_glob_sql}, union_by_name=true)
            """
        ).df()
        quality.to_csv(args.output_dir / "source_quality_summary.csv", index=False)

        monthly = con.execute(
            f"""
            SELECT regexp_extract(filename,
                    '(2019-Oct|2019-Nov|2019-Dec|2020-Jan|2020-Feb)', 1) AS month,
                   count(*) AS total_events,
                   count(*) FILTER (WHERE event_type='view') AS view,
                   count(*) FILTER (WHERE event_type='cart') AS cart,
                   count(*) FILTER (WHERE event_type='remove_from_cart') AS remove_from_cart,
                   count(*) FILTER (WHERE event_type='purchase') AS purchase
            FROM read_csv_auto({data_glob_sql}, union_by_name=true, filename=true)
            GROUP BY 1 ORDER BY 1
            """
        ).df()
        monthly.to_csv(args.output_dir / "source_monthly_volume.csv", index=False)

        outputs = {}
        for output_name, filename in QUERIES.items():
            query = (args.sql_dir / filename).read_text(encoding="utf-8")
            query = query.replace("__DATA_GLOB__", data_glob_sql)
            frame = con.execute(query).df()
            frame.to_csv(args.output_dir / f"{output_name}.csv", index=False)
            outputs[output_name] = {
                "rows": len(frame),
                "columns": list(frame.columns),
                "file": f"{output_name}.csv",
            }
            print(f"{output_name}: {len(frame)} rows", flush=True)

        manifest = {
            "engine": f"DuckDB {duckdb.__version__}",
            "source_files": [f"{month}.csv" for month in MONTHS],
            "total_events": int(quality.iloc[0]["total_events"]),
            "unique_users": int(quality.iloc[0]["unique_users"]),
            "unique_sessions": int(quality.iloc[0]["unique_sessions"]),
            "unique_products": int(quality.iloc[0]["unique_products"]),
            "max_event_time_utc": str(quality.iloc[0]["max_event_time_utc"]),
            "outputs": outputs,
            "note": "Native DuckDB execution. Compare these files with the committed SQLite + pandas output tables; investigate any row-level differences before treating engine parity as established.",
        }
        (args.output_dir / "manifest.json").write_text(
            json.dumps(manifest, indent=2), encoding="utf-8"
        )
    finally:
        con.close()


if __name__ == "__main__":
    main()
