-- Monthly diagnostic for the January 2020 target-product cart-volume anomaly.
-- Compares each target SKU, all other Grattol products in category 1487580005092295511,
-- and storewide event volume. This is a tracking/engagement diagnostic only:
-- the REES46 event files contain no inventory snapshots or stock-status field, so
-- these events cannot prove that either product was out of stock.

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
    WHERE product_id IS NOT NULL AND category_id = '1487580005092295511'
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
grattol_events AS (
    SELECT r.*,
           CASE
             WHEN r.product_id IN ('5885420', '5885419') THEN 'Target SKU ' || r.product_id
             WHEN b.brand = 'grattol' THEN 'Other Grattol'
           END AS group_label
    FROM raw r
    LEFT JOIN brand_map b
      ON r.product_id = b.product_id
     AND r.category_id = b.category_id
    WHERE r.category_id = '1487580005092295511'
),
target_and_peer AS (
    SELECT
        month,
        group_label,
        count(*) AS total_events,
        sum(CASE WHEN event_type = 'view' THEN 1 ELSE 0 END) AS view_events,
        sum(CASE WHEN event_type = 'cart' THEN 1 ELSE 0 END) AS cart_events,
        sum(CASE WHEN event_type = 'remove_from_cart' THEN 1 ELSE 0 END) AS remove_events,
        sum(CASE WHEN event_type = 'purchase' THEN 1 ELSE 0 END) AS purchase_events,
        count(DISTINCT user_session) FILTER (WHERE event_type = 'view') AS view_sessions,
        count(DISTINCT user_session) FILTER (WHERE event_type = 'cart') AS cart_sessions,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'view') AS view_users,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'cart') AS cart_users,
        median(price) FILTER (WHERE event_type = 'cart') AS median_cart_event_price,
        avg(price) FILTER (WHERE event_type = 'cart') AS average_cart_event_price
    FROM grattol_events
    WHERE group_label IS NOT NULL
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
        count(DISTINCT user_session) FILTER (WHERE event_type = 'cart') AS cart_sessions,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'view') AS view_users,
        count(DISTINCT user_id) FILTER (WHERE event_type = 'cart') AS cart_users,
        median(price) FILTER (WHERE event_type = 'cart') AS median_cart_event_price,
        avg(price) FILTER (WHERE event_type = 'cart') AS average_cart_event_price
    FROM raw
    GROUP BY 1
),
combined AS (
    SELECT * FROM target_and_peer
    UNION ALL
    SELECT * FROM storewide
),
month_order AS (
    SELECT * FROM (VALUES
        ('2019-Oct', 1), ('2019-Nov', 2), ('2019-Dec', 3),
        ('2020-Jan', 4), ('2020-Feb', 5)
    ) AS m(month, month_sort)
)
SELECT c.month, c.group_label,
       c.total_events, c.view_events, c.cart_events, c.remove_events, c.purchase_events,
       c.view_sessions, c.cart_sessions, c.view_users, c.cart_users,
       round(c.median_cart_event_price, 2) AS median_cart_event_price,
       round(c.average_cart_event_price, 2) AS average_cart_event_price
FROM combined c
JOIN month_order m USING (month)
ORDER BY m.month_sort,
         CASE
           WHEN c.group_label = 'Target SKU 5885419' THEN 1
           WHEN c.group_label = 'Target SKU 5885420' THEN 2
           WHEN c.group_label = 'Other Grattol' THEN 3
           ELSE 4
         END;
