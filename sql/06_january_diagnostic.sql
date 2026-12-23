-- Monthly diagnostic for the January 2020 target-product volume anomaly.
-- Compare target SKUs, other Grattol in category 1487580005092295511, and storewide.
-- Product-session views/carts use the same full-window, same-session view -> first-cart
-- anchor used by the Grattol funnel. Raw event counts are shown separately.
-- The REES46 event data contains no stock snapshots or stock-status field; this
-- analysis can identify exposure/tracking patterns but cannot prove a stockout.

WITH raw AS MATERIALIZED (
    SELECT
        regexp_extract(filename, '(2019-Oct|2019-Nov|2019-Dec|2020-Jan|2020-Feb)', 1) AS month,
        CAST(event_time AS TIMESTAMP) AS event_time,
        event_type,
        CAST(user_id AS VARCHAR) AS user_id,
        CAST(user_session AS VARCHAR) AS user_session,
        CAST(product_id AS VARCHAR) AS product_id,
        CAST(category_id AS VARCHAR) AS category_id,
        lower(trim(brand)) AS brand,
        try_cast(price AS DOUBLE) AS price
    FROM read_csv_auto('__DATA_GLOB__', union_by_name = true, filename = true)
),
brand_counts AS (
    SELECT product_id, category_id, brand, count(*) AS brand_events
    FROM raw
    WHERE category_id = '1487580005092295511'
      AND brand IS NOT NULL AND brand <> ''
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
product_labels AS (
    SELECT
        e.product_id,
        e.category_id,
        CASE
            WHEN e.product_id IN ('5885420', '5885419')
                THEN 'Target SKU ' || e.product_id
            ELSE 'Other Grattol'
        END AS group_label
    FROM raw e
    LEFT JOIN brand_map b USING (product_id, category_id)
    WHERE e.category_id = '1487580005092295511'
      AND (b.brand = 'grattol' OR e.product_id IN ('5885420', '5885419'))
    GROUP BY 1, 2, 3
),
grattol_events AS (
    SELECT r.*, p.group_label
    FROM raw r
    JOIN product_labels p USING (product_id, category_id)
),
raw_event_summary AS (
    SELECT
        month,
        group_label,
        count(*) AS total_events,
        sum(CASE WHEN event_type = 'view' THEN 1 ELSE 0 END) AS view_events,
        sum(CASE WHEN event_type = 'cart' THEN 1 ELSE 0 END) AS cart_events,
        sum(CASE WHEN event_type = 'remove_from_cart' THEN 1 ELSE 0 END) AS remove_events,
        sum(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) AS purchase_events,
        count(DISTINCT user_session) FILTER (WHERE event_type = 'view') AS view_sessions,
        count(DISTINCT user_session) FILTER (WHERE event_type = 'cart') AS raw_cart_sessions,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'view') AS view_users,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'cart') AS raw_cart_users,
        median(price) FILTER (WHERE event_type = 'cart') AS median_cart_event_price,
        avg(price) FILTER (WHERE event_type = 'cart') AS average_cart_event_price
    FROM grattol_events
    GROUP BY 1, 2
),
dataset_end AS (
    SELECT max(event_time) AS max_event_time
    FROM raw
),
first_product_views AS (
    SELECT
        e.user_id,
        e.user_session,
        e.product_id,
        e.category_id,
        p.group_label,
        min(e.event_time) AS view_time
    FROM grattol_events e
    WHERE e.event_type = 'view'
    GROUP BY 1, 2, 3, 4, 5
),
eligible_views AS (
    SELECT *
    FROM first_product_views
    WHERE view_time <= (
        SELECT max_event_time - INTERVAL '7 days'
        FROM dataset_end
    )
),
first_carts AS (
    SELECT
        c.user_id,
        c.user_session,
        c.product_id,
        c.category_id,
        v.group_label,
        min(c.event_time) AS cart_time
    FROM grattol_events c
    JOIN eligible_views v
      ON c.user_id = v.user_id
     AND c.user_session = v.user_session
     AND c.product_id = v.product_id
     AND c.category_id = v.category_id
    WHERE c.event_type = 'cart'
      AND c.event_time > v.view_time
    GROUP BY 1, 2, 3, 4, 5
),
eligible_carts AS (
    SELECT *
    FROM first_carts
    WHERE cart_time <= (
        SELECT max_event_time - INTERVAL '7 days'
        FROM dataset_end
    )
),
carts AS (
    SELECT
        row_number() OVER (
            ORDER BY cart_time, user_id, user_session, product_id
        ) AS cart_id,
        *
    FROM eligible_carts
),
purchases AS (
    SELECT
        row_number() OVER (ORDER BY event_time, user_id, product_id) AS purchase_id,
        user_id,
        product_id,
        event_time AS purchase_time
    FROM raw
    WHERE event_type = 'purchase'
),
candidate_matches AS (
    SELECT
        c.cart_id,
        p.purchase_id,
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
removed_carts AS (
    SELECT DISTINCT c.cart_id
    FROM carts c
    JOIN raw r
      ON c.user_id = r.user_id
     AND c.user_session = r.user_session
     AND c.product_id = r.product_id
    WHERE r.event_type = 'remove_from_cart'
      AND r.event_time > c.cart_time
      AND r.event_time <= c.cart_time + INTERVAL '7 days'
),
product_session_summary AS (
    SELECT
        v.month,
        v.group_label,
        count(*) AS view_product_sessions,
        count(c.cart_id) AS qualified_cart_product_sessions,
        count(x.cart_id) AS matched_purchases_7d,
        count(r.cart_id) AS matched_cart_removals_7d
    FROM (
        SELECT
            strftime(view_time, '%Y-%m') AS month_iso,
            CASE strftime(view_time, '%m')
                WHEN '10' THEN 'Oct'
                WHEN '11' THEN 'Nov'
                WHEN '12' THEN 'Dec'
                WHEN '01' THEN 'Jan'
                WHEN '02' THEN 'Feb'
            END AS month_name,
            CASE strftime(view_time, '%Y')
                WHEN '2019' THEN '2019'
                WHEN '2020' THEN '2020'
            END AS year_name,
            *
        FROM eligible_views
    ) v
    LEFT JOIN carts c
      ON v.user_id = c.user_id
     AND v.user_session = c.user_session
     AND v.product_id = c.product_id
     AND v.category_id = c.category_id
    LEFT JOIN converted_carts x ON c.cart_id = x.cart_id
    LEFT JOIN removed_carts r ON c.cart_id = r.cart_id
    GROUP BY 1, 2
),
storewide AS (
    SELECT
        month,
        'Storewide' AS group_label,
        count(*) AS total_events,
        sum(CASE WHEN event_type = 'view' THEN 1 ELSE 0 END) AS view_events,
        sum(CASE WHEN event_type = 'cart' THEN 1 ELSE 0 END) AS cart_events,
        sum(CASE WHEN event_type = 'remove_from_cart' THEN 1 ELSE 0 END) AS remove_events,
        sum(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) AS purchase_events,
        count(DISTINCT user_session) FILTER (WHERE event_type = 'view') AS view_sessions,
        count(DISTINCT user_session) FILTER (WHERE event_type = 'cart') AS raw_cart_sessions,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'view') AS view_users,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'cart') AS raw_cart_users,
        median(price) FILTER (WHERE event_type = 'cart') AS median_cart_event_price,
        avg(price) FILTER (WHERE event_type = 'cart') AS average_cart_event_price
    FROM raw
    GROUP BY 1
),
combined AS (
    SELECT
        e.month,
        e.group_label,
        e.total_events,
        e.view_events,
        e.cart_events,
        e.remove_events,
        e.purchase_events,
        e.view_sessions,
        e.raw_cart_sessions,
        e.view_users,
        e.raw_cart_users,
        e.median_cart_event_price,
        e.average_cart_event_price,
        p.view_product_sessions,
        p.qualified_cart_product_sessions,
        p.matched_purchases_7d,
        p.matched_cart_removals_7d
    FROM raw_event_summary e
    LEFT JOIN product_session_summary p
      ON e.month = p.month AND e.group_label = p.group_label
    UNION ALL
    SELECT
        month, group_label, total_events, view_events, cart_events, remove_events,
        purchase_events, view_sessions, raw_cart_sessions, view_users, raw_cart_users,
        median_cart_event_price, average_cart_event_price,
        NULL, NULL, NULL, NULL
    FROM storewide
),
month_order AS (
    SELECT * FROM (VALUES
        ('2019-Oct', 1), ('2019-Nov', 2), ('2019-Dec', 3),
        ('2020-Jan', 4), ('2020-Feb', 5)
    ) AS m(month, month_sort)
)
SELECT
    c.month,
    c.group_label,
    c.total_events,
    c.view_events,
    c.cart_events,
    c.remove_events,
    c.purchase_events,
    c.view_sessions,
    c.raw_cart_sessions,
    c.view_users,
    c.raw_cart_users,
    round(c.median_cart_event_price, 2) AS median_cart_event_price,
    round(c.average_cart_event_price, 2) AS average_cart_event_price,
    c.view_product_sessions,
    c.qualified_cart_product_sessions,
    c.matched_purchases_7d,
    c.matched_cart_removals_7d,
    round(100.0 * c.qualified_cart_product_sessions /
          nullif(c.view_product_sessions, 0), 2) AS view_to_qualified_cart_pct,
    round(100.0 * c.matched_purchases_7d /
          nullif(c.qualified_cart_product_sessions, 0), 2) AS cart_to_purchase_pct
FROM combined c
JOIN month_order m USING (month)
ORDER BY m.month_sort,
    CASE
        WHEN c.group_label = 'Target SKU 5885419' THEN 1
        WHEN c.group_label = 'Target SKU 5885420' THEN 2
        WHEN c.group_label = 'Other Grattol' THEN 3
        ELSE 4
    END;
