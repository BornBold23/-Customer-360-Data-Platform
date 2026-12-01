-- 1. Top 10 Customers by Total Spending

SELECT
    user_id,
    COUNT(*) AS total_purchases,
    ROUND(SUM(price)::NUMERIC, 2) AS total_spent
FROM customer_events
WHERE event_type = 'purchase'
GROUP BY user_id
ORDER BY total_spent DESC
LIMIT 10;


-- 2. Revenue by Brand

SELECT
    brand,
    COUNT(*) AS total_purchases,
    ROUND(SUM(price)::NUMERIC, 2) AS total_revenue
FROM customer_events
WHERE event_type = 'purchase'
GROUP BY brand
ORDER BY total_revenue DESC
LIMIT 10;


-- 3. Monthly Revenue

SELECT
    DATE_TRUNC('month', event_time) AS purchase_month,
    COUNT(*) AS total_purchases,
    ROUND(SUM(price)::NUMERIC, 2) AS monthly_revenue
FROM customer_events
WHERE event_type = 'purchase'
GROUP BY DATE_TRUNC('month', event_time)
ORDER BY purchase_month;


-- 4. Customer Preferred Brand

WITH customer_brand_ranking AS (
    SELECT
        user_id,
        brand,
        COUNT(*) AS purchase_count,
        ROW_NUMBER() OVER (
            PARTITION BY user_id
            ORDER BY COUNT(*) DESC
        ) AS brand_rank
    FROM customer_events
    WHERE event_type = 'purchase'
    GROUP BY user_id, brand
)
SELECT
    user_id,
    brand AS preferred_brand,
    purchase_count
FROM customer_brand_ranking
WHERE brand_rank = 1
ORDER BY purchase_count DESC
LIMIT 20;