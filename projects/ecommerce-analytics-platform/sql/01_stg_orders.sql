-- Standardize raw ecommerce order events. BigQuery Standard SQL.
-- Replace `portfolio.raw_orders` with the loaded source table.
CREATE OR REPLACE TABLE `portfolio.stg_orders` AS
SELECT
  CAST(order_id AS STRING) AS order_id,
  DATE(order_date) AS order_date,
  DATE(paid_date) AS paid_date,
  DATE(delivered_date) AS delivered_date,
  DATE(promised_date) AS promised_date,
  LOWER(TRIM(order_status)) AS order_status,
  SAFE_CAST(order_value AS NUMERIC) AS order_value,
  SAFE_CAST(item_count AS INT64) AS item_count,
  LOWER(TRIM(channel)) AS channel
FROM `portfolio.raw_orders`
WHERE order_id IS NOT NULL;
