-- Cart unit: first cart per user-session-product-category after a same-session view.
-- Each purchase event is credited to its latest eligible preceding cart
-- for the same user/product within 7 days. Each cart counted converted at most once.
-- Complete 7-day observation window required.
WITH events AS MATERIALIZED (
 SELECT row_number() OVER () AS event_id,
        CAST(event_time AS TIMESTAMP) AS event_time,
        event_type, CAST(user_id AS VARCHAR) AS user_id,
        CAST(user_session AS VARCHAR) AS user_session,
        CAST(product_id AS VARCHAR) AS product_id,
        CAST(category_id AS VARCHAR) AS category_id
 FROM read_csv_auto('__DATA_GLOB__', union_by_name=true)
 WHERE user_id IS NOT NULL AND user_session IS NOT NULL
   AND product_id IS NOT NULL AND category_id IS NOT NULL
),
dataset_end AS (SELECT max(event_time) AS max_time FROM events),
views AS (
 SELECT user_id,user_session,product_id,category_id,min(event_time) AS view_time
 FROM events WHERE event_type='view' GROUP BY 1,2,3,4
),
cart_raw AS (
 SELECT c.user_id,c.user_session,c.product_id,c.category_id,min(c.event_time) AS cart_time
 FROM events c JOIN views v
  ON c.user_id=v.user_id AND c.user_session=v.user_session
 AND c.product_id=v.product_id AND c.category_id=v.category_id
 WHERE c.event_type='cart' AND c.event_time>v.view_time
 GROUP BY 1,2,3,4
),
carts AS (
 SELECT row_number() OVER (ORDER BY cart_time,user_id,user_session,product_id) AS cart_id,*
 FROM cart_raw
 WHERE cart_time <= (SELECT max_time-INTERVAL '7 days' FROM dataset_end)
),
purchases AS (
 SELECT event_id AS purchase_id,user_id,product_id,event_time AS purchase_time
 FROM events WHERE event_type='purchase'
),
candidate AS (
 SELECT c.cart_id,p.purchase_id,
  row_number() OVER (PARTITION BY p.purchase_id ORDER BY c.cart_time DESC,c.cart_id DESC) AS rn
 FROM carts c JOIN purchases p
  ON c.user_id=p.user_id AND c.product_id=p.product_id
 AND p.purchase_time>c.cart_time AND p.purchase_time<=c.cart_time+INTERVAL '7 days'
),
converted AS (SELECT DISTINCT cart_id FROM candidate WHERE rn=1)
SELECT c.category_id,count(*) AS carted_product_sessions,
       count(v.cart_id) AS purchased_within_7d,
       count(*)-count(v.cart_id) AS no_matched_purchase_7d,
       round(100.0*count(v.cart_id)/count(*),2) AS purchase_rate_7d_pct
FROM carts c LEFT JOIN converted v USING(cart_id)
GROUP BY c.category_id
HAVING count(*)>=1000
ORDER BY no_matched_purchase_7d DESC;
