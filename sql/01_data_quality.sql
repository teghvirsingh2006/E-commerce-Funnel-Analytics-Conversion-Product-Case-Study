-- Replace __DATA_GLOB__ with the five CSV path glob from the notebook.
SELECT event_type,
       COUNT(*) AS total_events,
       COUNT(DISTINCT user_id) AS unique_users,
       COUNT(DISTINCT user_session) AS unique_sessions,
       COUNT(DISTINCT product_id) AS unique_products
FROM read_csv_auto('__DATA_GLOB__', union_by_name=true)
GROUP BY event_type
ORDER BY total_events DESC;
