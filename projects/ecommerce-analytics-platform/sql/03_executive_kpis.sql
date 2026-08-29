-- Daily executive KPI layer. Downstream dashboards should query this model.
SELECT
  order_date,
  SUM(IF(is_commercial_order, order_value, 0)) AS gross_revenue,
  COUNTIF(is_delivered) AS delivered_orders,
  SAFE_DIVIDE(SUM(IF(is_commercial_order, order_value, 0)), COUNTIF(is_delivered)) AS average_order_value,
  AVG(IF(is_delivered, delivery_days, NULL)) AS average_delivery_days,
  SAFE_DIVIDE(COUNTIF(is_delivered AND is_on_time), COUNTIF(is_delivered)) AS on_time_delivery_rate
FROM `portfolio.fct_orders`
GROUP BY 1
ORDER BY 1;
