-- First Grattol product view per user in category 1487580005092295511.
-- Outcome: same-product purchase within 7 days of first eligible view.
WITH events AS MATERIALIZED (
 SELECT row_number() OVER () event_id,CAST(event_time AS TIMESTAMP) event_time,event_type,
 CAST(user_id AS VARCHAR) user_id,CAST(product_id AS VARCHAR) product_id,
 CAST(category_id AS VARCHAR) category_id,lower(trim(brand)) brand
 FROM read_csv_auto('__DATA_GLOB__',union_by_name=true)
 WHERE user_id IS NOT NULL AND product_id IS NOT NULL AND category_id IS NOT NULL
),
brand_counts AS (
 SELECT product_id,category_id,brand,count(*) n FROM events
 WHERE brand IS NOT NULL AND brand<>'' GROUP BY 1,2,3
),
products AS (
 SELECT product_id,category_id FROM (
  SELECT *,row_number() OVER (PARTITION BY product_id,category_id ORDER BY n DESC,brand) rn
  FROM brand_counts
 ) WHERE rn=1 AND brand='grattol' AND category_id='1487580005092295511'
),
dataset_end AS (SELECT max(event_time) max_time FROM events),
first_view AS (
 SELECT user_id,product_id first_product_id,event_time exposure_time
 FROM (
  SELECT e.*,row_number() OVER (PARTITION BY user_id ORDER BY event_time,event_id) rn
  FROM events e JOIN products p USING(product_id,category_id)
  WHERE event_type='view'
 ) WHERE rn=1
),
eligible AS (
 SELECT * FROM first_view
 WHERE exposure_time <= (SELECT max_time-INTERVAL '7 days' FROM dataset_end)
),
outcomes AS (
 SELECT e.user_id,e.first_product_id,
 CASE WHEN EXISTS (
  SELECT 1 FROM events p WHERE p.user_id=e.user_id AND p.product_id=e.first_product_id
   AND p.event_type='purchase' AND p.event_time>e.exposure_time
   AND p.event_time<=e.exposure_time+INTERVAL '7 days'
 ) THEN 1 ELSE 0 END purchased
 FROM eligible e
)
SELECT CASE WHEN first_product_id IN ('5885420','5885419') THEN 'Target products'
            ELSE 'Other Grattol products' END scope,
 count(*) unique_users,sum(purchased) same_product_purchases,
 round(100.0*sum(purchased)/count(*),2) conversion_pct
FROM outcomes GROUP BY 1
UNION ALL
SELECT 'All Grattol',count(*),sum(purchased),round(100.0*sum(purchased)/count(*),2)
FROM outcomes;
