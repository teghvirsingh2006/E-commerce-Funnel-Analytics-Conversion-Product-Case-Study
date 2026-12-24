#!/usr/bin/env python3
"""Reproduce the REES46 cosmetics case-study outputs with SQLite.

Place the five decompressed source CSV files in data/raw:
2019-Oct.csv, 2019-Nov.csv, 2019-Dec.csv, 2020-Jan.csv, 2020-Feb.csv.

The SQL files in sql/ use DuckDB's read_csv_auto interface. This script is a
standard-library SQLite execution path that mirrors their attribution rules
and saves inspectable output tables. Raw data and the SQLite database are not
committed to the repository.
"""
from __future__ import annotations

import argparse
import json
import math
import sqlite3

import numpy as np
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

MONTHS = ["2019-Oct", "2019-Nov", "2019-Dec", "2020-Jan", "2020-Feb"]
CATEGORIES = ("1487580005092295511", "1487580007675986893")
GRATTOL_CATEGORY = "1487580005092295511"
TARGET_PRODUCTS = ("5885420", "5885419")
COLUMNS = [
    "event_time", "event_type", "product_id", "category_id",
    "brand", "price", "user_id", "user_session"
]


def load_sources(
    data_dir: Path, db_path: Path, chunk_size: int = 300_000
) -> dict[str, Any]:
    """Read all five monthly files once and build a small analysis database."""
    missing = [f"{m}.csv" for m in MONTHS if not (data_dir / f"{m}.csv").is_file()]
    if missing:
        raise FileNotFoundError(
            "Missing monthly source files in "
            f"{data_dir}: {', '.join(missing)}"
        )

    db_path.parent.mkdir(parents=True, exist_ok=True)
    if db_path.exists():
        db_path.unlink()

    con = sqlite3.connect(db_path)
    con.executescript("""
        PRAGMA journal_mode=OFF;
        PRAGMA synchronous=OFF;
        PRAGMA temp_store=FILE;
        PRAGMA cache_size=-600000;
        CREATE TABLE events (
            event_time TEXT NOT NULL,
            event_type TEXT,
            user_id TEXT,
            user_session TEXT,
            product_id TEXT,
            category_id TEXT,
            brand TEXT,
            price REAL,
            month TEXT NOT NULL
        );
        CREATE TABLE purchases_all (
            purchase_id INTEGER PRIMARY KEY,
            user_id TEXT,
            product_id TEXT,
            category_id TEXT,
            purchase_time TEXT NOT NULL
        );
    """)

    monthly: dict[str, Counter] = {}
    unique_users: set[str] = set()
    unique_sessions: set[str] = set()
    unique_products: set[str] = set()
    total_rows = 0
    purchase_id = 0
    max_time = ""

    insert_events = "INSERT INTO events VALUES (?,?,?,?,?,?,?,?,?)"
    insert_purchases = "INSERT INTO purchases_all VALUES (?,?,?,?,?)"

    try:
        for month in MONTHS:
            path = data_dir / f"{month}.csv"
            counts: Counter = Counter()
            print(f"Reading {path.name}", flush=True)

            for chunk in pd.read_csv(
                path,
                usecols=COLUMNS,
                dtype=str,
                keep_default_na=False,
                chunksize=chunk_size,
            ):
                chunk = chunk[COLUMNS]
                total_rows += len(chunk)
                counts["total_events"] += len(chunk)
                counts.update(chunk["event_type"].value_counts().to_dict())

                unique_users.update(
                    chunk.loc[chunk.user_id != "", "user_id"].unique().tolist()
                )
                unique_sessions.update(
                    chunk.loc[chunk.user_session != "", "user_session"].unique().tolist()
                )
                unique_products.update(
                    chunk.loc[chunk.product_id != "", "product_id"].unique().tolist()
                )

                chunk_max = chunk["event_time"].max()
                if chunk_max > max_time:
                    max_time = chunk_max

                selected = chunk[chunk["category_id"].isin(CATEGORIES)]
                if not selected.empty:
                    selected = selected.copy()
                    selected["price"] = pd.to_numeric(
                        selected["price"], errors="coerce"
                    )
                    rows = []
                    for row in selected.itertuples(index=False, name=None):
                        event_time, event_type, product_id_, category_id, brand, price, user_id, user_session = row
                        rows.append((
                            event_time[:19],
                            event_type,
                            user_id or None,
                            user_session or None,
                            product_id_ or None,
                            category_id or None,
                            brand.strip().lower() or None,
                            None if pd.isna(price) else float(price),
                            month,
                        ))
                    con.executemany(insert_events, rows)

                purchases = chunk[chunk["event_type"] == "purchase"]
                if not purchases.empty:
                    rows = []
                    for row in purchases[["user_id", "product_id", "category_id", "event_time"]].itertuples(
                        index=False, name=None
                    ):
                        user_id, product_id_, category_id_, event_time = row
                        purchase_id += 1
                        rows.append((
                            purchase_id,
                            user_id or None,
                            product_id_ or None,
                            category_id_ or None,
                            event_time[:19],
                        ))
                    con.executemany(insert_purchases, rows)

            con.commit()
            monthly[month] = counts
            print(
                f"  {counts['total_events']:,} events; "
                f"cumulative {total_rows:,}",
                flush=True,
            )
    finally:
        con.commit()
        con.close()

    return {
        "monthly": {m: dict(monthly[m]) for m in MONTHS},
        "total_events": total_rows,
        "purchase_events": purchase_id,
        "unique_users": len(unique_users),
        "unique_sessions": len(unique_sessions),
        "unique_products": len(unique_products),
        "max_event_time_utc": max_time,
        "database": str(db_path),
    }


def build_analysis_tables(con: sqlite3.Connection, max_time: str) -> str:
    """Create the cart/view/purchase attribution tables used by the analysis."""
    cutoff = con.execute(
        "SELECT datetime(?,'-7 days')", (max_time[:19],)
    ).fetchone()[0]

    con.executescript("""
        DROP TABLE IF EXISTS grattol_removed;
        DROP TABLE IF EXISTS grattol_converted;
        DROP TABLE IF EXISTS grattol_candidate_matches;
        DROP TABLE IF EXISTS grattol_carts;
        DROP TABLE IF EXISTS grattol_cart_raw;
        DROP TABLE IF EXISTS grattol_views;
        DROP TABLE IF EXISTS grattol_products;
        DROP TABLE IF EXISTS brand_map;
        DROP TABLE IF EXISTS brand_counts;
        DROP TABLE IF EXISTS removed_carts;
        DROP TABLE IF EXISTS converted_carts;
        DROP TABLE IF EXISTS candidate_matches;
        DROP TABLE IF EXISTS carts;
        DROP TABLE IF EXISTS cart_raw;
        DROP TABLE IF EXISTS views;
        CREATE INDEX IF NOT EXISTS idx_events_type_category_time
            ON events(event_type, category_id, event_time);
        CREATE INDEX IF NOT EXISTS idx_events_session_product
            ON events(user_id, user_session, product_id, category_id, event_type, event_time);
        CREATE INDEX IF NOT EXISTS idx_events_user_product_time
            ON events(user_id, product_id, event_time, event_type);
        CREATE INDEX IF NOT EXISTS idx_events_brand_map
            ON events(product_id, category_id, brand);
        CREATE INDEX IF NOT EXISTS idx_purchases_user_product_time
            ON purchases_all(user_id, product_id, purchase_time);

        CREATE TABLE views AS
        SELECT user_id,user_session,product_id,category_id,min(event_time) view_time
        FROM events
        WHERE event_type='view'
        GROUP BY user_id,user_session,product_id,category_id;
        CREATE INDEX IF NOT EXISTS idx_views_key
            ON views(user_id,user_session,product_id,category_id);

        CREATE TABLE cart_raw AS
        SELECT c.user_id,c.user_session,c.product_id,c.category_id,
               min(c.event_time) cart_time,avg(c.price) cart_price
        FROM events c JOIN views v
          ON c.user_id=v.user_id AND c.user_session=v.user_session
         AND c.product_id=v.product_id AND c.category_id=v.category_id
        WHERE c.event_type='cart' AND c.event_time>v.view_time
        GROUP BY c.user_id,c.user_session,c.product_id,c.category_id;

        CREATE TABLE carts AS
        SELECT row_number() OVER (
                   ORDER BY cart_time,user_id,user_session,product_id
               ) cart_id,
               user_id,user_session,product_id,category_id,cart_time,cart_price
        FROM cart_raw
        WHERE cart_time <= '__CUTOFF__';

        CREATE UNIQUE INDEX IF NOT EXISTS idx_carts_id ON carts(cart_id);
        CREATE INDEX IF NOT EXISTS idx_carts_user_product_time ON carts(user_id,product_id,cart_time);

        CREATE TABLE candidate_matches AS
        SELECT c.cart_id,p.purchase_id,
               row_number() OVER (
                   PARTITION BY p.purchase_id
                   ORDER BY c.cart_time DESC,c.cart_id DESC
               ) rn
        FROM carts c JOIN purchases_all p
          ON c.user_id=p.user_id AND c.product_id=p.product_id
         AND p.purchase_time>c.cart_time
         AND p.purchase_time<=datetime(c.cart_time,'+7 days');

        CREATE TABLE converted_carts AS
        SELECT DISTINCT cart_id FROM candidate_matches WHERE rn=1;
        CREATE UNIQUE INDEX IF NOT EXISTS idx_converted_cart ON converted_carts(cart_id);

        CREATE TABLE removed_carts AS
        SELECT DISTINCT c.cart_id
        FROM carts c JOIN events r
          ON c.user_id=r.user_id AND c.user_session=r.user_session
         AND c.product_id=r.product_id
        WHERE r.event_type='remove_from_cart'
          AND r.event_time>c.cart_time
          AND r.event_time<=datetime(c.cart_time,'+7 days');
        CREATE UNIQUE INDEX IF NOT EXISTS idx_removed_cart ON removed_carts(cart_id);
    """.replace("__CUTOFF__", cutoff))

    con.executescript("""
        CREATE TABLE brand_counts AS
        SELECT product_id,category_id,brand,count(*) brand_events
        FROM events
        WHERE category_id='1487580005092295511'
          AND brand IS NOT NULL AND brand<>''
        GROUP BY product_id,category_id,brand;

        CREATE TABLE brand_map AS
        SELECT product_id,category_id,brand FROM (
            SELECT *,row_number() OVER (
                PARTITION BY product_id,category_id
                ORDER BY brand_events DESC,brand
            ) rn
            FROM brand_counts
        ) WHERE rn=1;
        CREATE INDEX IF NOT EXISTS idx_brand_map ON brand_map(product_id,category_id);

        CREATE TABLE grattol_products AS
        SELECT product_id,category_id FROM brand_map
        WHERE brand='grattol' AND category_id='1487580005092295511';

        CREATE TABLE grattol_views AS
        SELECT e.user_id,e.user_session,e.product_id,e.category_id,
               min(e.event_time) view_time
        FROM events e JOIN grattol_products p USING(product_id,category_id)
        WHERE e.event_type='view'
        GROUP BY e.user_id,e.user_session,e.product_id,e.category_id;
        CREATE INDEX IF NOT EXISTS idx_grattol_views
            ON grattol_views(user_id,user_session,product_id,category_id);

        CREATE TABLE grattol_cart_raw AS
        SELECT c.user_id,c.user_session,c.product_id,c.category_id,
               min(c.event_time) cart_time,avg(c.price) cart_price
        FROM events c JOIN grattol_views v
          ON c.user_id=v.user_id AND c.user_session=v.user_session
         AND c.product_id=v.product_id AND c.category_id=v.category_id
        WHERE c.event_type='cart' AND c.event_time>v.view_time
        GROUP BY c.user_id,c.user_session,c.product_id,c.category_id;

        CREATE TABLE grattol_carts AS
        SELECT row_number() OVER (
                   ORDER BY cart_time,user_id,user_session,product_id
               ) cart_id,
               user_id,user_session,product_id,category_id,cart_time,cart_price
        FROM grattol_cart_raw
        WHERE cart_time <= '__CUTOFF__';
    """.replace("__CUTOFF__", cutoff))

    con.executescript("""
        CREATE INDEX IF NOT EXISTS idx_grattol_carts_id ON grattol_carts(cart_id);
        CREATE INDEX IF NOT EXISTS idx_grattol_carts_user_product_time
            ON grattol_carts(user_id,product_id,cart_time);

        CREATE TABLE grattol_candidate_matches AS
        SELECT c.cart_id,p.purchase_id,
               row_number() OVER (
                   PARTITION BY p.purchase_id
                   ORDER BY c.cart_time DESC,c.cart_id DESC
               ) rn
        FROM grattol_carts c JOIN purchases_all p
          ON c.user_id=p.user_id AND c.product_id=p.product_id
         AND p.purchase_time>c.cart_time
         AND p.purchase_time<=datetime(c.cart_time,'+7 days');

        CREATE TABLE grattol_converted AS
        SELECT DISTINCT cart_id
        FROM grattol_candidate_matches WHERE rn=1;
        CREATE UNIQUE INDEX IF NOT EXISTS idx_grattol_converted
            ON grattol_converted(cart_id);

        CREATE TABLE grattol_removed AS
        SELECT DISTINCT c.cart_id
        FROM grattol_carts c JOIN events r
          ON c.user_id=r.user_id AND c.user_session=r.user_session
         AND c.product_id=r.product_id
        WHERE r.event_type='remove_from_cart'
          AND r.event_time>c.cart_time
          AND r.event_time<=datetime(c.cart_time,'+7 days');
        CREATE UNIQUE INDEX IF NOT EXISTS idx_grattol_removed
            ON grattol_removed(cart_id);
    """)
    con.commit()
    return cutoff


def write_outputs(
    con: sqlite3.Connection, meta: dict[str, Any], output_dir: Path, cutoff: str
) -> dict[str, pd.DataFrame]:
    output_dir.mkdir(parents=True, exist_ok=True)
    monthly = pd.DataFrame([
        {
            "month": month,
            "total_events": meta["monthly"][month].get("total_events", 0),
            "view": meta["monthly"][month].get("view", 0),
            "cart": meta["monthly"][month].get("cart", 0),
            "remove_from_cart": meta["monthly"][month].get("remove_from_cart", 0),
            "purchase": meta["monthly"][month].get("purchase", 0),
        }
        for month in MONTHS
    ])
    quality = pd.DataFrame([{
        "total_events": meta["total_events"],
        "unique_users": meta["unique_users"],
        "unique_sessions": meta["unique_sessions"],
        "unique_products": meta["unique_products"],
        "view_events": int(monthly["view"].sum()),
        "cart_events": int(monthly["cart"].sum()),
        "remove_from_cart_events": int(monthly["remove_from_cart"].sum()),
        "purchase_events": int(monthly["purchase"].sum()),
        "source_files": 5,
        "max_event_time_utc": meta["max_event_time_utc"],
    }])

    category = pd.read_sql_query("""
        SELECT c.category_id,count(*) carted_product_sessions,
               count(v.cart_id) purchased_within_7d,
               count(*)-count(v.cart_id) no_matched_purchase_7d,
               round(100.0*count(v.cart_id)/count(*),2) purchase_rate_7d_pct
        FROM carts c LEFT JOIN converted_carts v USING(cart_id)
        GROUP BY c.category_id ORDER BY c.category_id
    """, con)

    grattol = pd.read_sql_query("""
        WITH views_summary AS (
            SELECT CASE WHEN product_id IN ('5885420','5885419')
                        THEN 'Target Grattol' ELSE 'Other Grattol' END grp,
                   count(*) viewed_sessions
            FROM grattol_views WHERE view_time<=?
            GROUP BY 1
        ),
        cart_summary AS (
            SELECT CASE WHEN c.product_id IN ('5885420','5885419')
                        THEN 'Target Grattol' ELSE 'Other Grattol' END grp,
                   count(*) carted_sessions,
                   sum(x.cart_id IS NOT NULL) purchases_7d,
                   sum(r.cart_id IS NOT NULL) removals_7d,
                   avg(c.cart_price) avg_cart_price
            FROM grattol_carts c
            LEFT JOIN grattol_converted x USING(cart_id)
            LEFT JOIN grattol_removed r USING(cart_id)
            GROUP BY 1
        )
        SELECT v.grp,v.viewed_sessions,c.carted_sessions,
               round(100.0*c.carted_sessions/nullif(v.viewed_sessions,0),2) view_to_cart_pct,
               c.purchases_7d,
               round(100.0*c.purchases_7d/nullif(c.carted_sessions,0),2) cart_to_purchase_pct,
               c.removals_7d,
               round(100.0*c.removals_7d/nullif(c.carted_sessions,0),2) cart_removal_pct,
               round(c.avg_cart_price,2) avg_cart_price
        FROM views_summary v JOIN cart_summary c USING(grp)
        ORDER BY grp
    """, con, params=(cutoff,))

    # Exploratory pooled two-proportion check. The observation unit is a
    # carted product-session, so this assumes independent sessions and does
    # not adjust for repeat sessions by the same user.
    group_metrics = grattol.set_index("grp")
    target_n = int(group_metrics.loc["Target Grattol", "carted_sessions"])
    target_x = int(group_metrics.loc["Target Grattol", "purchases_7d"])
    peer_n = int(group_metrics.loc["Other Grattol", "carted_sessions"])
    peer_x = int(group_metrics.loc["Other Grattol", "purchases_7d"])
    target_rate = target_x / target_n
    peer_rate = peer_x / peer_n
    rate_difference = target_rate - peer_rate
    pooled_rate = (target_x + peer_x) / (target_n + peer_n)
    pooled_se = math.sqrt(
        pooled_rate * (1.0 - pooled_rate) * (1.0 / target_n + 1.0 / peer_n)
    )
    z_stat = rate_difference / pooled_se if pooled_se else 0.0
    p_value = math.erfc(abs(z_stat) / math.sqrt(2.0))
    unpooled_se = math.sqrt(
        target_rate * (1.0 - target_rate) / target_n
        + peer_rate * (1.0 - peer_rate) / peer_n
    )
    significance_check = pd.DataFrame([{
        "method": "Two-sided pooled two-proportion z-test",
        "observation_unit": "eligible carted product-session",
        "target_purchases": target_x,
        "target_carted_sessions": target_n,
        "target_rate_pct": round(100.0 * target_rate, 4),
        "other_grattol_purchases": peer_x,
        "other_grattol_carted_sessions": peer_n,
        "other_grattol_rate_pct": round(100.0 * peer_rate, 4),
        "target_minus_other_pp": round(100.0 * rate_difference, 4),
        "z_statistic": round(z_stat, 4),
        "p_value_two_sided": round(p_value, 8),
        "wald_95_ci_difference_low_pp": round(100.0 * (rate_difference - 1.96 * unpooled_se), 4),
        "wald_95_ci_difference_high_pp": round(100.0 * (rate_difference + 1.96 * unpooled_se), 4),
        "assumption": "Independent product-sessions; not user-cluster adjusted.",
    }])

    # Classify each eligible Grattol cart by what the same user purchased
    # in that cart's own seven-day look-forward window. A purchase may be
    # visible in more than one overlapping cart window; this is a per-cart
    # outcome label, not exclusive purchase-to-cart attribution.
    substitution_cart_outcomes = pd.read_sql_query("""
        SELECT
            c.cart_id,
            c.user_id,
            c.product_id,
            c.cart_time,
            CASE WHEN c.product_id IN ('5885420','5885419')
                 THEN 'Target Grattol SKUs' ELSE 'Other Grattol' END cart_group,
            CASE
              WHEN EXISTS (
                SELECT 1 FROM purchases_all p
                WHERE p.user_id=c.user_id
                  AND p.product_id=c.product_id
                  AND p.purchase_time>c.cart_time
                  AND p.purchase_time<=datetime(c.cart_time,'+7 days')
              ) THEN 'same_product'
              WHEN EXISTS (
                SELECT 1
                FROM purchases_all p
                JOIN grattol_products gp
                  ON gp.product_id=p.product_id
                 AND gp.category_id=p.category_id
                WHERE p.user_id=c.user_id
                  AND p.product_id<>c.product_id
                  AND p.category_id=c.category_id
                  AND p.purchase_time>c.cart_time
                  AND p.purchase_time<=datetime(c.cart_time,'+7 days')
              ) THEN 'another_grattol_same_category'
              WHEN EXISTS (
                SELECT 1 FROM purchases_all p
                WHERE p.user_id=c.user_id
                  AND p.product_id<>c.product_id
                  AND p.purchase_time>c.cart_time
                  AND p.purchase_time<=datetime(c.cart_time,'+7 days')
              ) THEN 'other_product'
              ELSE 'bought_nothing'
            END outcome,
            CASE
              WHEN c.product_id IN ('5885420','5885419')
               AND NOT EXISTS (
                SELECT 1 FROM purchases_all p
                WHERE p.user_id=c.user_id
                  AND p.product_id=c.product_id
                  AND p.purchase_time>c.cart_time
                  AND p.purchase_time<=datetime(c.cart_time,'+7 days')
               )
               AND EXISTS (
                SELECT 1 FROM purchases_all p
                WHERE p.user_id=c.user_id
                  AND p.product_id IN ('5885420','5885419')
                  AND p.product_id<>c.product_id
                  AND p.purchase_time>c.cart_time
                  AND p.purchase_time<=datetime(c.cart_time,'+7 days')
               )
              THEN 1 ELSE 0
            END switched_to_other_target_sku
        FROM grattol_carts c
        ORDER BY c.cart_time,c.cart_id
    """, con)

    substitution_outcome_order = [
        "same_product",
        "another_grattol_same_category",
        "other_product",
        "bought_nothing",
    ]
    substitution_summary_rows = []
    for cart_group in ["Target Grattol SKUs", "Other Grattol"]:
        group_rows = substitution_cart_outcomes[
            substitution_cart_outcomes["cart_group"] == cart_group
        ]
        eligible_carts = len(group_rows)
        counts = group_rows["outcome"].value_counts()
        for outcome in substitution_outcome_order:
            cart_count = int(counts.get(outcome, 0))
            substitution_summary_rows.append({
                "cart_group": cart_group,
                "outcome": outcome,
                "cart_count": cart_count,
                "eligible_carts": eligible_carts,
                "share_pct": round(100.0 * cart_count / eligible_carts, 2)
                    if eligible_carts else 0.0,
            })
    substitution_summary = pd.DataFrame(substitution_summary_rows)

    target_sku_switches = (
        substitution_cart_outcomes[
            substitution_cart_outcomes["cart_group"] == "Target Grattol SKUs"
        ]
        .groupby("product_id", as_index=False)
        .agg(
            eligible_carts=("cart_id", "count"),
            switched_to_other_target_sku=("switched_to_other_target_sku", "sum"),
        )
        .sort_values("product_id")
    )
    target_sku_switches["switch_share_pct"] = (
        100.0 * target_sku_switches["switched_to_other_target_sku"]
        / target_sku_switches["eligible_carts"]
    ).round(2)

    # User-cluster bootstrap preserves repeated carts and users who appear in
    # both groups. It estimates uncertainty around differences in cart shares.
    bootstrap_frame = substitution_cart_outcomes.dropna(subset=["user_id"]).copy()
    user_values = pd.Index(bootstrap_frame["user_id"].unique())
    user_codes = pd.Categorical(
        bootstrap_frame["user_id"], categories=user_values
    ).codes
    group_codes = bootstrap_frame["cart_group"].map({
        "Target Grattol SKUs": 0, "Other Grattol": 1
    }).to_numpy(dtype=np.int8)
    outcome_codes = bootstrap_frame["outcome"].map({
        outcome: index for index, outcome in enumerate(substitution_outcome_order)
    }).to_numpy(dtype=np.int8)
    user_group_outcomes = np.zeros(
        (len(user_values), 2, len(substitution_outcome_order)), dtype=np.int32
    )
    np.add.at(user_group_outcomes, (user_codes, group_codes, outcome_codes), 1)

    observed_group_totals = user_group_outcomes.sum(axis=2).sum(axis=0)
    observed_counts = user_group_outcomes.sum(axis=0)
    observed_shares = observed_counts / np.maximum(observed_group_totals[:, None], 1)

    bootstrap_resamples = 10000
    rng = np.random.default_rng(20261224)
    bootstrap_differences = np.empty(
        (bootstrap_resamples, len(substitution_outcome_order)), dtype=np.float64
    )
    batch_size = 250
    for batch_start in range(0, bootstrap_resamples, batch_size):
        batch_end = min(batch_start + batch_size, bootstrap_resamples)
        sampled_users = rng.integers(
            0, len(user_values), size=(batch_end - batch_start, len(user_values))
        )
        sampled_counts = user_group_outcomes[sampled_users].sum(axis=1)
        sampled_totals = sampled_counts.sum(axis=2)
        sampled_shares = np.divide(
            sampled_counts,
            sampled_totals[:, :, None],
            out=np.zeros_like(sampled_counts, dtype=np.float64),
            where=sampled_totals[:, :, None] > 0,
        )
        bootstrap_differences[batch_start:batch_end] = (
            sampled_shares[:, 0, :] - sampled_shares[:, 1, :]
        ) * 100.0

    bootstrap_rows = []
    for index, outcome in enumerate(substitution_outcome_order):
        low, high = np.percentile(
            bootstrap_differences[:, index], [2.5, 97.5]
        )
        bootstrap_rows.append({
            "outcome": outcome,
            "target_share_pct": round(100.0 * observed_shares[0, index], 2),
            "other_grattol_share_pct": round(100.0 * observed_shares[1, index], 2),
            "target_minus_other_pp": round(
                100.0 * (observed_shares[0, index] - observed_shares[1, index]), 2
            ),
            "user_cluster_bootstrap_95_ci_low_pp": round(float(low), 2),
            "user_cluster_bootstrap_95_ci_high_pp": round(float(high), 2),
            "bootstrap_resamples": bootstrap_resamples,
            "cluster_unit": "user_id",
        })
    substitution_user_cluster_bootstrap = pd.DataFrame(bootstrap_rows)

    # Remove pseudonymous user IDs from the committed cart-level output.
    substitution_cart_outcomes_export = substitution_cart_outcomes.drop(
        columns=["user_id"]
    )

    monthly_grattol = pd.read_sql_query("""
        WITH vs AS (
          SELECT substr(view_time,1,7) month,
                 CASE WHEN product_id IN ('5885420','5885419')
                      THEN 'Target Grattol' ELSE 'Other Grattol' END grp,
                 count(*) viewed_product_sessions
          FROM grattol_views WHERE view_time<=? GROUP BY 1,2
        ),
        cs AS (
          SELECT substr(c.cart_time,1,7) month,
                 CASE WHEN c.product_id IN ('5885420','5885419')
                      THEN 'Target Grattol' ELSE 'Other Grattol' END grp,
                 count(*) carted_product_sessions,
                 sum(x.cart_id IS NOT NULL) purchases_7d,
                 sum(r.cart_id IS NOT NULL) removals_7d,
                 avg(c.cart_price) avg_cart_price
          FROM grattol_carts c
          LEFT JOIN grattol_converted x USING(cart_id)
          LEFT JOIN grattol_removed r USING(cart_id)
          GROUP BY 1,2
        )
        SELECT vs.month,vs.grp,vs.viewed_product_sessions,
               cs.carted_product_sessions,
               round(100.0*cs.carted_product_sessions/
                     nullif(vs.viewed_product_sessions,0),2) view_to_cart_pct,
               cs.purchases_7d,
               round(100.0*cs.purchases_7d/cs.carted_product_sessions,2)
                     cart_to_purchase_pct,
               cs.removals_7d,
               round(100.0*cs.removals_7d/cs.carted_product_sessions,2)
                     cart_removal_pct,
               round(cs.avg_cart_price,2) avg_cart_price
        FROM vs JOIN cs USING(month,grp)
        ORDER BY vs.month,vs.grp
    """, con, params=(cutoff,))

    ranking = pd.read_sql_query("""
        WITH vc AS (
          SELECT product_id,count(*) viewed_product_sessions
          FROM grattol_views WHERE view_time<=? GROUP BY product_id
        ),
        cc AS (
          SELECT c.product_id,count(*) carted_product_sessions,
                 sum(x.cart_id IS NOT NULL) purchases_7d
          FROM grattol_carts c LEFT JOIN grattol_converted x USING(cart_id)
          GROUP BY c.product_id
        ),
        pm AS (
          SELECT cc.product_id,coalesce(vc.viewed_product_sessions,0)
                    viewed_product_sessions,
                 cc.carted_product_sessions,cc.purchases_7d,
                 100.0*cc.carted_product_sessions/
                    nullif(vc.viewed_product_sessions,0) view_to_cart_pct,
                 100.0*cc.purchases_7d/cc.carted_product_sessions
                    cart_to_purchase_pct
          FROM cc LEFT JOIN vc USING(product_id)
        ),
        eligible AS (
          SELECT * FROM pm WHERE carted_product_sessions>=50
        ),
        peer AS (
          SELECT *,
             (sum(purchases_7d) OVER ()-purchases_7d)*1.0/
             nullif(sum(carted_product_sessions) OVER ()-
                    carted_product_sessions,0) peer_rate
          FROM eligible
        ),
        scored AS (
          SELECT *,
             max(peer_rate-purchases_7d*1.0/carted_product_sessions,0)
                 *carted_product_sessions gap_close_scenario
          FROM peer
        )
        SELECT row_number() OVER (
                 ORDER BY gap_close_scenario DESC,
                          carted_product_sessions DESC,product_id
               ) rank,
               product_id,viewed_product_sessions,carted_product_sessions,
               purchases_7d,round(view_to_cart_pct,2) view_to_cart_pct,
               round(cart_to_purchase_pct,2) cart_to_purchase_pct,
               round(100*peer_rate,2) peer_conversion_pct,
               round(cart_to_purchase_pct-100*peer_rate,2) delta_vs_peers_pp,
               round(gap_close_scenario,1) gap_close_purchase_scenario,
               product_id IN ('5885420','5885419') is_current_target
        FROM scored ORDER BY rank
    """, con, params=(cutoff,))

    first_view_cohort = pd.read_sql_query("""
        WITH first_view AS (
          SELECT user_id,product_id first_product_id,view_time exposure_time,
                 row_number() OVER (
                   PARTITION BY user_id ORDER BY view_time,product_id,user_session
                 ) rn
          FROM grattol_views
        ),
        eligible AS (
          SELECT user_id,first_product_id,exposure_time FROM first_view
          WHERE rn=1 AND exposure_time<=?
        ),
        outcomes AS (
          SELECT e.user_id,e.first_product_id,
                 EXISTS(
                   SELECT 1 FROM purchases_all p
                   WHERE p.user_id=e.user_id
                     AND p.product_id=e.first_product_id
                     AND p.purchase_time>e.exposure_time
                     AND p.purchase_time<=datetime(e.exposure_time,'+7 days')
                 ) purchased
          FROM eligible e
        )
        SELECT CASE WHEN first_product_id IN ('5885420','5885419')
                    THEN 'Target products' ELSE 'Other Grattol products' END scope,
               count(*) unique_users,sum(purchased) same_product_purchases,
               round(100.0*sum(purchased)/count(*),2) conversion_pct
        FROM outcomes GROUP BY 1
        UNION ALL
        SELECT 'All Grattol',count(*),sum(purchased),
               round(100.0*sum(purchased)/count(*),2)
        FROM outcomes
    """, con, params=(cutoff,))

    target_monthly = pd.read_sql_query("""
        WITH v AS (
          SELECT substr(view_time,1,7) month,product_id,
                 count(*) view_product_sessions
          FROM grattol_views
          WHERE product_id IN ('5885420','5885419') AND view_time<=?
          GROUP BY 1,2
        ),
        c AS (
          SELECT substr(cart_time,1,7) month,product_id,
                 count(*) cart_product_sessions,
                 sum(x.cart_id IS NOT NULL) purchases_7d,
                 sum(r.cart_id IS NOT NULL) removals_7d
          FROM grattol_carts c
          LEFT JOIN grattol_converted x USING(cart_id)
          LEFT JOIN grattol_removed r USING(cart_id)
          WHERE product_id IN ('5885420','5885419')
          GROUP BY 1,2
        )
        SELECT c.month,c.product_id,v.view_product_sessions,
               c.cart_product_sessions,
               round(100.0*c.cart_product_sessions/
                     nullif(v.view_product_sessions,0),2) view_to_cart_pct,
               c.purchases_7d,
               round(100.0*c.purchases_7d/c.cart_product_sessions,2)
                     cart_to_purchase_pct,
               c.removals_7d
        FROM c LEFT JOIN v USING(month,product_id)
        ORDER BY c.month,c.product_id
    """, con, params=(cutoff,))

    january = pd.read_sql_query("""
        WITH ge AS (
          SELECT e.*,
            CASE WHEN e.product_id IN ('5885420','5885419')
                 THEN 'Target SKU '||e.product_id
                 WHEN b.brand='grattol' THEN 'Other Grattol' END group_label
          FROM events e LEFT JOIN brand_map b
            ON e.product_id=b.product_id AND e.category_id=b.category_id
          WHERE e.category_id='1487580005092295511'
        ),
        raw AS (
          SELECT substr(event_time,1,7) month,group_label,count(*) total_events,
            sum(event_type='view') view_events,
            sum(event_type='cart') cart_events,
            sum(event_type='remove_from_cart') remove_events,
            sum(event_type='purchase') purchase_events,
            count(DISTINCT CASE WHEN event_type='view' THEN user_session END) view_sessions,
            count(DISTINCT CASE WHEN event_type='cart' THEN user_session END) cart_sessions,
            count(DISTINCT CASE WHEN event_type='view' THEN user_id END) view_users,
            count(DISTINCT CASE WHEN event_type='cart' THEN user_id END) cart_users,
            avg(CASE WHEN event_type='cart' THEN price END) avg_cart_price
          FROM ge WHERE group_label IS NOT NULL GROUP BY month,group_label
        ),
        vp AS (
          SELECT substr(view_time,1,7) month,
            CASE WHEN product_id IN ('5885420','5885419')
                 THEN 'Target SKU '||product_id ELSE 'Other Grattol' END group_label,
            count(*) view_product_sessions
          FROM grattol_views WHERE view_time<=? GROUP BY 1,2
        ),
        cp AS (
          SELECT substr(c.cart_time,1,7) month,
            CASE WHEN c.product_id IN ('5885420','5885419')
                 THEN 'Target SKU '||c.product_id ELSE 'Other Grattol' END group_label,
            count(*) qualified_cart_product_sessions,
            sum(x.cart_id IS NOT NULL) matched_purchases_7d,
            sum(r.cart_id IS NOT NULL) matched_cart_removals_7d
          FROM grattol_carts c
          LEFT JOIN grattol_converted x USING(cart_id)
          LEFT JOIN grattol_removed r USING(cart_id)
          GROUP BY 1,2
        )
        SELECT raw.*,vp.view_product_sessions,cp.qualified_cart_product_sessions,
               cp.matched_purchases_7d,cp.matched_cart_removals_7d,
               round(100.0*cp.qualified_cart_product_sessions/
                     nullif(vp.view_product_sessions,0),2) view_to_qualified_cart_pct,
               round(100.0*cp.matched_purchases_7d/
                     nullif(cp.qualified_cart_product_sessions,0),2)
                     qualified_cart_to_purchase_pct
        FROM raw LEFT JOIN vp USING(month,group_label)
                 LEFT JOIN cp USING(month,group_label)
        ORDER BY month,group_label
    """, con, params=(cutoff,))


    # Pair-level monthly activity de-duplicates people/sessions across both SKUs.
    target_pair_monthly = pd.read_sql_query("""
        SELECT month,
               sum(event_type='view') AS raw_view_events,
               count(DISTINCT CASE WHEN event_type='view' THEN user_id END)
                   AS unique_view_users_pair,
               count(DISTINCT CASE WHEN event_type='view' THEN user_session END)
                   AS unique_view_sessions_pair,
               sum(event_type='cart') AS raw_cart_events,
               count(DISTINCT CASE WHEN event_type='cart' THEN user_id END)
                   AS unique_cart_users_pair,
               count(DISTINCT CASE WHEN event_type='cart' THEN user_session END)
                   AS unique_cart_sessions_pair
        FROM events
        WHERE category_id='1487580005092295511'
          AND product_id IN ('5885420','5885419')
        GROUP BY month
    """, con)
    month_labels = {
        "2019-Oct": "2019-10", "2019-Nov": "2019-11",
        "2019-Dec": "2019-12", "2020-Jan": "2020-01",
        "2020-Feb": "2020-02",
    }
    target_pair_monthly["month_ym"] = target_pair_monthly["month"].map(month_labels)
    month_order = {month: index for index, month in enumerate(MONTHS)}
    target_pair_monthly["_month_order"] = target_pair_monthly["month"].map(month_order)
    target_pair_monthly = (
        target_pair_monthly.sort_values("_month_order")
        .drop(columns=["_month_order"]).reset_index(drop=True)
    )

    # January vs the mean of the other four months, preserving the definitions
    # used by the committed per-SKU and Grattol monthly tables.
    target_product_month = (
        target_monthly.groupby("month", as_index=False)
        .agg(
            target_view_product_sessions=("view_product_sessions", "sum"),
            eligible_target_cart_product_sessions=("cart_product_sessions", "sum"),
        )
    )
    other_grattol_views = monthly_grattol.loc[
        monthly_grattol["grp"] == "Other Grattol",
        ["month", "viewed_product_sessions"],
    ].rename(columns={"viewed_product_sessions": "other_grattol_view_product_sessions"})
    storewide_monthly = monthly.rename(columns={
        "total_events": "storewide_total_events",
        "view": "storewide_view_events",
        "cart": "storewide_cart_events",
        "remove_from_cart": "storewide_remove_events",
        "purchase": "storewide_purchase_events",
    })
    january_base = (
        target_pair_monthly
        .merge(target_product_month, left_on="month_ym", right_on="month", how="left",
               suffixes=("", "_product"))
        .merge(other_grattol_views, left_on="month_ym", right_on="month", how="left",
               suffixes=("", "_grattol"))
        .merge(storewide_monthly, on="month", how="left")
    )
    january_rows = [
        ("raw_target_sku_view_events", "raw_view_events"),
        ("raw_target_sku_cart_events", "raw_cart_events"),
        ("target_view_product_sessions", "target_view_product_sessions"),
        ("eligible_target_cart_product_sessions", "eligible_target_cart_product_sessions"),
        ("deduplicated_target_pair_viewers", "unique_view_users_pair"),
        ("deduplicated_target_pair_view_sessions", "unique_view_sessions_pair"),
        ("deduplicated_target_pair_cart_users", "unique_cart_users_pair"),
        ("deduplicated_target_pair_cart_sessions", "unique_cart_sessions_pair"),
        ("other_grattol_view_product_sessions", "other_grattol_view_product_sessions"),
        ("storewide_total_events", "storewide_total_events"),
    ]
    january_record = january_base.loc[january_base["month_ym"] == "2020-01"]
    if len(january_record) != 1:
        raise RuntimeError("Expected exactly one January 2020 row in monthly diagnostics.")
    january_record = january_record.iloc[0]
    comparison_rows = []
    for label, source_col in january_rows:
        jan_value = float(january_record[source_col])
        other_values = january_base.loc[
            january_base["month"] != "2020-Jan", source_col
        ].astype(float)
        other_average = float(other_values.mean())
        comparison_rows.append({
            "measure": label,
            "jan_2020": int(jan_value) if jan_value.is_integer() else jan_value,
            "other_four_months_average": round(other_average, 2),
            "percent_change": round(100 * (jan_value - other_average) / other_average, 1)
                if other_average else None,
        })
    january_pair_comparison = pd.DataFrame(comparison_rows)
    target_pair_monthly = target_pair_monthly.drop(columns=["month_ym"])

    # Storewide volume is calculated from the complete source-file counts in
    # meta (not from the category-filtered SQLite event table).
    storewide_monthly_output = monthly.copy()

    results = {
        "dataset_quality_by_month": monthly,
        "dataset_quality_summary": quality,
        "category_7d_attribution": category,
        "grattol_funnel_comparison": grattol,
        "grattol_significance_check": significance_check,
        "grattol_substitution_summary": substitution_summary,
        "grattol_substitution_cart_outcomes": substitution_cart_outcomes_export,
        "grattol_target_sku_switches": target_sku_switches,
        "grattol_substitution_user_cluster_bootstrap": substitution_user_cluster_bootstrap,
        "grattol_monthly_funnel": monthly_grattol,
        "grattol_product_selection_ranking": ranking,
        "grattol_first_view_cohort": first_view_cohort,
        "target_sku_monthly_funnel": target_monthly,
        "january_diagnostic_by_month": january,
        "target_pair_monthly_raw_activity": target_pair_monthly,
        "january_target_pair_comparison": january_pair_comparison,
        "storewide_monthly_event_volume": storewide_monthly_output,
    }

    for name, frame in results.items():
        frame.to_csv(output_dir / f"{name}.csv", index=False)

    manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "engine": "Python sqlite3 + pandas",
        "source_files": [f"{m}.csv" for m in MONTHS],
        "monthly": meta["monthly"],
        "source_rows": meta["total_events"],
        "unique_users": meta["unique_users"],
        "unique_sessions": meta["unique_sessions"],
        "unique_products": meta["unique_products"],
        "purchase_events_all_categories": meta["purchase_events"],
        "purchase_events": meta["purchase_events"],
        "total_events": meta["total_events"],
        "max_event_time_utc": meta["max_event_time_utc"],
        "full_follow_up_cutoff_utc": cutoff,
        "outputs": list(results),
        "note": (
            "SQLite implementation mirrors the repository DuckDB query logic. "
            "Raw CSVs and the SQLite working database are excluded from Git."
        ),
    }
    (output_dir / "analysis_manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    return results


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    parser.add_argument("--db-path", type=Path, default=Path("data/analysis.sqlite"))
    parser.add_argument(
        "--reuse-db", action="store_true",
        help="Export outputs from an already-built SQLite analysis database.",
    )
    args = parser.parse_args()

    if args.reuse_db:
        meta_path = args.output_dir / "analysis_manifest.json"
        if not args.db_path.is_file():
            raise FileNotFoundError(args.db_path)
        if not meta_path.is_file():
            raise FileNotFoundError(
                f"{meta_path} needed to reuse the database. Run without --reuse-db."
            )
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        con = sqlite3.connect(args.db_path)
        cutoff = build_analysis_tables(con, meta["max_event_time_utc"])
        write_outputs(con, meta, args.output_dir, cutoff)
        con.close()
        return 0

    meta = load_sources(args.data_dir, args.db_path)
    con = sqlite3.connect(args.db_path)
    cutoff = build_analysis_tables(con, meta["max_event_time_utc"])
    write_outputs(con, meta, args.output_dir, cutoff)
    con.close()
    print(f"Saved outputs to {args.output_dir}", flush=True)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
