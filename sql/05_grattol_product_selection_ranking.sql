-- Reproducible Grattol SKU selection / ranking.
-- Scope: category 1487580005092295511, October 2019-February 2020.
-- Product universe is selected by the most frequent non-empty brand label per
-- product/category. A cart is the first cart in a user-session-product after a
-- same-session view. Each purchase is assigned to the latest eligible preceding
-- same-user/same-product cart within seven days. Only fully matured carts count.
-- The peer baseline is volume-weighted (other SKUs' purchases / other SKUs' carts).
-- The gap-close column is a descriptive scenario, not a forecast or causal estimate.

WITH events AS MATERIALIZED (
    SELECT
        row_number() OVER (ORDER BY CAST(event_time AS TIMESTAMP), event_type, user_id, user_session, product_id) AS event_id,
        CAST(event_time AS TIMESTAMP) AS event_time,
        event_type,
        CAST(user_id AS VARCHAR) AS user_id,
        CAST(user_session AS VARCHAR) AS user_session,
        CAST(product_id AS VARCHAR) AS product_id,
        CAST(category_id AS VARCHAR) AS category_id,
        lower(trim(brand)) AS brand
    FROM read_csv_auto('__DATA_GLOB__', union_by_name = true)
    WHERE user_id IS NOT NULL
      AND user_session IS NOT NULL
      AND product_id IS NOT NULL
      AND category_id IS NOT NULL
),
brand_counts AS (
    SELECT product_id, category_id, brand, count(*) AS brand_events
    FROM events
    WHERE brand IS NOT NULL AND brand <> ''
    GROUP BY 1, 2, 3
),
brand_map AS (
    SELECT product_id, category_id, brand
    FROM (
        SELECT *,
               row_number() OVER (
                   PARTITION BY product_id, category_id
                   ORDER BY brand_events DESC, brand
               ) AS rn
        FROM brand_counts
    )
    WHERE rn = 1
),
grattol_products AS (
    SELECT product_id, category_id
    FROM brand_map
    WHERE brand = 'grattol'
      AND category_id = '1487580005092295511'
),
dataset_end AS (
    SELECT max(event_time) AS max_time FROM events
),
views AS (
    SELECT e.user_id, e.user_session, e.product_id, e.category_id,
           min(e.event_time) AS view_time
    FROM events e
    JOIN grattol_products p USING (product_id, category_id)
    WHERE e.event_type = 'view'
    GROUP BY 1, 2, 3, 4
),
eligible_views AS (
    SELECT *
    FROM views
    WHERE view_time <= (SELECT max_time - INTERVAL '7 days' FROM dataset_end)
),
cart_raw AS (
    SELECT c.user_id, c.user_session, c.product_id, c.category_id,
           min(c.event_time) AS cart_time
    FROM events c
    JOIN eligible_views v
      ON c.user_id = v.user_id
     AND c.user_session = v.user_session
     AND c.product_id = v.product_id
     AND c.category_id = v.category_id
    WHERE c.event_type = 'cart'
      AND c.event_time > v.view_time
    GROUP BY 1, 2, 3, 4
),
carts AS (
    SELECT row_number() OVER (ORDER BY cart_time, user_id, user_session, product_id) AS cart_id,
           *
    FROM cart_raw
    WHERE cart_time <= (SELECT max_time - INTERVAL '7 days' FROM dataset_end)
),
purchases AS (
    SELECT event_id AS purchase_id, user_id, product_id, event_time AS purchase_time
    FROM events
    WHERE event_type = 'purchase'
),
candidate_matches AS (
    SELECT c.cart_id, p.purchase_id,
           row_number() OVER (
               PARTITION BY p.purchase_id
               ORDER BY c.cart_time DESC, c.cart_id DESC
           ) AS purchase_match_rank
    FROM carts c
    JOIN purchases p
      ON c.user_id = p.user_id
     AND c.product_id = p.product_id
     AND p.purchase_time > c.cart_time
     AND p.purchase_time <= c.cart_time + INTERVAL '7 days'
),
converted_carts AS (
    SELECT DISTINCT cart_id
    FROM candidate_matches
    WHERE purchase_match_rank = 1
),
view_counts AS (
    SELECT product_id, count(*) AS viewed_product_sessions
    FROM eligible_views
    GROUP BY 1
),
cart_counts AS (
    SELECT c.product_id,
           count(*) AS carted_product_sessions,
           count(v.cart_id) AS purchases_7d
    FROM carts c
    LEFT JOIN converted_carts v USING (cart_id)
    GROUP BY 1
),
product_metrics AS (
    SELECT p.product_id,
           coalesce(v.viewed_product_sessions, 0) AS viewed_product_sessions,
           c.carted_product_sessions,
           c.purchases_7d,
           100.0 * c.carted_product_sessions /
               nullif(coalesce(v.viewed_product_sessions, 0), 0) AS view_to_cart_pct,
           100.0 * c.purchases_7d /
               nullif(c.carted_product_sessions, 0) AS cart_to_purchase_pct
    FROM cart_counts c
    JOIN grattol_products p USING (product_id)
    LEFT JOIN view_counts v USING (product_id)
),
rankable AS (
    SELECT *
    FROM product_metrics
    WHERE carted_product_sessions >= 50
),
peer_rates AS (
    SELECT *,
           (sum(purchases_7d) OVER () - purchases_7d) /
           nullif(sum(carted_product_sessions) OVER () - carted_product_sessions, 0)::DOUBLE
               AS leave_one_out_peer_rate
    FROM rankable
),
scored AS (
    SELECT *,
           greatest(leave_one_out_peer_rate - purchases_7d /
                    nullif(carted_product_sessions, 0)::DOUBLE, 0)
               * carted_product_sessions AS gap_close_purchase_scenario
    FROM peer_rates
)
SELECT
    row_number() OVER (
        ORDER BY gap_close_purchase_scenario DESC, carted_product_sessions DESC, product_id
    ) AS rank_by_gap_close_scenario,
    product_id,
    viewed_product_sessions,
    carted_product_sessions,
    purchases_7d,
    round(view_to_cart_pct, 2) AS view_to_cart_pct,
    round(cart_to_purchase_pct, 2) AS cart_to_purchase_pct,
    round(100.0 * leave_one_out_peer_rate, 2) AS leave_one_out_peer_conversion_pct,
    round(cart_to_purchase_pct - 100.0 * leave_one_out_peer_rate, 2) AS delta_vs_peers_pp,
    round(gap_close_purchase_scenario, 1) AS gap_close_purchase_scenario,
    product_id IN ('5885420', '5885419') AS is_current_target
FROM scored
ORDER BY rank_by_gap_close_scenario;
