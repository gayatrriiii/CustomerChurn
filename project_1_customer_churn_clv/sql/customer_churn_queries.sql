-- 1. Basic cleaning view
CREATE VIEW clean_customers AS
SELECT
  customer_id,
  DATE(signup_date) AS signup_date,
  DATE(last_purchase_date) AS last_purchase_date,
  total_orders,
  COALESCE(avg_order_value, (SELECT AVG(avg_order_value) FROM customer_subscriptions WHERE avg_order_value IS NOT NULL)) AS avg_order_value,
  website_visits,
  support_tickets,
  email_open_rate,
  value_segment,
  churned
FROM customer_subscriptions;

-- 2. CLV by customer
SELECT customer_id,
       total_orders * avg_order_value AS estimated_clv,
       churned
FROM clean_customers
ORDER BY estimated_clv DESC;

-- 3. Churn rate by value segment
SELECT value_segment,
       COUNT(*) AS customers,
       ROUND(AVG(churned) * 100, 2) AS churn_rate_pct,
       ROUND(AVG(total_orders * avg_order_value), 2) AS avg_clv
FROM clean_customers
GROUP BY value_segment
ORDER BY avg_clv DESC;

-- 4. High-value customers at risk
SELECT customer_id, value_segment, total_orders * avg_order_value AS estimated_clv,
       support_tickets, email_open_rate
FROM clean_customers
WHERE value_segment = 'High'
  AND (support_tickets >= 2 OR email_open_rate < 0.20 OR churned = 1)
ORDER BY estimated_clv DESC;
