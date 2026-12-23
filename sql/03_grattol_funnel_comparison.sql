-- Focused Grattol comparison within category 1487580005092295511.
-- Dominant non-null brand per product/category identifies the product set.
-- Seven-day purchases are attributed to latest eligible preceding same-user/product cart.
WITH events AS MATERIALIZED (
 SELECT row_number() OVER () AS event_id,CAST(event_time AS TIMESTAMP) AS event_time,
  event_type,CAST(user_id AS VARCHAR) AS user_id,
  CAST(user_session AS VARCHAR) AS user_session,CAST(product_id AS VARCHAR) AS product_id,
  CAST(category_id AS VARCHAR) AS category_id,lower(trim(brand)) AS brand,
  try_cast(price AS DOUBLE) AS price
 FROM read_csv_auto('__DATA_GLOB__',union_by_name=true)
 WHERE user_id IS NOT NULL AND user_session IS NOT NULL
  AND product_id IS NOT NULL AND category_id IS NOT NULL
),
brand_counts AS (
 SELECT product_id,category_id,brand,count(*) n FROM events
 WHERE brand IS NOT NULL AND brand<>'' GROUP BY 1,2,3
),
brand_map AS (
 SELECT product_id,category_id,brand FROM (
  SELECT *,row_number() OVER (PARTITION BY product_id,category_id ORDER BY n DESC,brand) rn
  FROM brand_counts
 ) WHERE rn=1
),
products AS (
 SELECT product_id,category_id FROM brand_map
 WHERE brand='grattol' AND category_id='1487580005092295511'
),
dataset_end AS (SELECT max(event_time) max_time FROM events),
views AS (
 SELECT e.user_id,e.user_session,e.product_id,e.category_id,min(e.event_time) view_time
 FROM events e JOIN products p USING(product_id,category_id)
 WHERE e.event_type='view' GROUP BY 1,2,3,4
),
eligible_views AS (
 SELECT * FROM views WHERE view_time <= (SELECT max_time-INTERVAL '7 days' FROM dataset_end)
),
cart_raw AS (
 SELECT c.user_id,c.user_session,c.product_id,c.category_id,min(c.event_time) cart_time,
        avg(c.price) cart_price
 FROM events c JOIN eligible_views v
  ON c.user_id=v.user_id AND c.user_session=v.user_session
 AND c.product_id=v.product_id AND c.category_id=v.category_id
 WHERE c.event_type='cart' AND c.event_time>v.view_time GROUP BY 1,2,3,4
),
carts AS (
 SELECT row_number() OVER (ORDER BY cart_time,user_id,user_session,product_id) cart_id,*
 FROM cart_raw WHERE cart_time <= (SELECT max_time-INTERVAL '7 days' FROM dataset_end)
),
purchases AS (
 SELECT event_id purchase_id,user_id,product_id,event_time purchase_time
 FROM events WHERE event_type='purchase'
),
candidate AS (
 SELECT c.cart_id,p.purchase_id,
  row_number() OVER (PARTITION BY p.purchase_id ORDER BY c.cart_time DESC,c.cart_id DESC) rn
 FROM carts c JOIN purchases p ON c.user_id=p.user_id AND c.product_id=p.product_id
 AND p.purchase_time>c.cart_time AND p.purchase_time<=c.cart_time+INTERVAL '7 days'
),
converted AS (SELECT DISTINCT cart_id FROM candidate WHERE rn=1),
removed AS (
 SELECT DISTINCT c.cart_id FROM carts c JOIN events r
 ON c.user_id=r.user_id AND c.user_session=r.user_session AND c.product_id=r.product_id
 WHERE r.event_type='remove_from_cart' AND r.event_time>c.cart_time
 AND r.event_time<=c.cart_time+INTERVAL '7 days'
),
views_summary AS (
 SELECT CASE WHEN product_id IN ('5885420','5885419') THEN 'Target Grattol' ELSE 'Other Grattol' END grp,
        count(*) viewed_sessions FROM eligible_views GROUP BY 1
),
cart_summary AS (
 SELECT CASE WHEN c.product_id IN ('5885420','5885419') THEN 'Target Grattol' ELSE 'Other Grattol' END grp,
        count(*) carted_sessions,sum(CASE WHEN x.cart_id IS NOT NULL THEN 1 ELSE 0 END) purchases_7d,
        sum(CASE WHEN r.cart_id IS NOT NULL THEN 1 ELSE 0 END) removals_7d,avg(c.cart_price) avg_cart_price
 FROM carts c LEFT JOIN converted x USING(cart_id) LEFT JOIN removed r USING(cart_id)
 GROUP BY 1
)
SELECT v.grp,v.viewed_sessions,c.carted_sessions,
 round(100.0*c.carted_sessions/nullif(v.viewed_sessions,0),2) view_to_cart_pct,
 c.purchases_7d,round(100.0*c.purchases_7d/nullif(c.carted_sessions,0),2) cart_to_purchase_pct,
 c.removals_7d,round(100.0*c.removals_7d/nullif(c.carted_sessions,0),2) cart_removal_pct,
 round(c.avg_cart_price,2) avg_cart_price
FROM views_summary v JOIN cart_summary c USING(grp) ORDER BY grp;
