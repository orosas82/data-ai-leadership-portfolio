-- Example governed mart: one row per customer and calendar month.
-- BigQuery Standard SQL; source models represent tested, standardized data.
CREATE OR REPLACE TABLE `portfolio.mart_customer_revenue_monthly` AS
SELECT
  DATE_TRUNC(order_date, MONTH) AS revenue_month,
  customer_id,
  COUNT(DISTINCT order_id) AS delivered_orders,
  SUM(order_value) AS gross_revenue,
  AVG(order_value) AS average_order_value,
  MAX(order_date) AS most_recent_order_date
FROM `portfolio.fct_orders`
WHERE is_delivered
  AND is_commercial_order
GROUP BY 1, 2;
