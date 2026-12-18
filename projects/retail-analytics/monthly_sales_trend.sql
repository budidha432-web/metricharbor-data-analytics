-- Snowflake SQL | monthly trend using the separate six-month synthetic dataset
WITH line_metrics AS (
    SELECT DATE_TRUNC('MONTH', TO_DATE(order_date)) AS sales_month,
           transaction_id,
           IFF(is_returned = 1, 0, quantity * unit_price - discount_amount) AS net_sales,
           IFF(is_returned = 1, 0, quantity * (unit_price - unit_cost) - discount_amount) AS gross_profit
    FROM DEMO.RETAIL.RETAIL_SALES_TREND
),
monthly AS (
    SELECT sales_month, SUM(net_sales) AS net_sales,
           SUM(gross_profit) AS gross_profit,
           COUNT(*) AS transaction_lines
    FROM line_metrics
    GROUP BY sales_month
)
SELECT sales_month, net_sales, gross_profit, transaction_lines,
       ROUND(100 * gross_profit / NULLIF(net_sales, 0), 2) AS gross_margin_pct,
       LAG(net_sales) OVER (ORDER BY sales_month) AS prior_month_sales,
       ROUND(100 * (net_sales - LAG(net_sales) OVER (ORDER BY sales_month))
           / NULLIF(LAG(net_sales) OVER (ORDER BY sales_month), 0), 2) AS mom_sales_change_pct
FROM monthly
ORDER BY sales_month;
