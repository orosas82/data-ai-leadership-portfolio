-- Governed order-grain fact table. One row per order_id.
CREATE OR REPLACE TABLE `portfolio.fct_orders` AS
WITH deduplicated AS (
  SELECT * EXCEPT(row_number)
  FROM (
    SELECT
      *,
      ROW_NUMBER() OVER (PARTITION BY order_id ORDER BY paid_date DESC) AS row_number
    FROM `portfolio.stg_orders`
  )
  WHERE row_number = 1
)
SELECT
  order_id,
  order_date,
  paid_date,
  delivered_date,
  promised_date,
  order_status,
  order_value,
  item_count,
  channel,
  order_status = 'delivered' AS is_delivered,
  order_status NOT IN ('cancelled', 'refunded') AS is_commercial_order,
  DATE_DIFF(delivered_date, order_date, DAY) AS delivery_days,
  delivered_date <= promised_date AS is_on_time
FROM deduplicated
WHERE order_value >= 0;
