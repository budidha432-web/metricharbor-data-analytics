-- Snowflake SQL | synthetic retail transaction sample
WITH line_metrics AS (
    SELECT transaction_id, TO_DATE(order_date) AS order_date, region, category, product,
           IFF(is_returned = 1, 0, quantity * unit_price - discount_amount) AS net_sales,
           IFF(is_returned = 1, 0, quantity * (unit_price - unit_cost) - discount_amount) AS gross_profit,
           IFF(is_returned = 1, 0, quantity) AS net_units
    FROM DEMO.RETAIL.RETAIL_SALES
)
SELECT category, SUM(net_sales) AS net_sales, SUM(gross_profit) AS gross_profit,
       SUM(net_units) AS net_units,
       ROUND(100 * SUM(gross_profit) / NULLIF(SUM(net_sales), 0), 2) AS gross_margin_pct
FROM line_metrics
GROUP BY category ORDER BY net_sales DESC;

-- CTE scope is one statement; restate it for the regional breakdown.
WITH line_metrics AS (
    SELECT region, category,
           IFF(is_returned = 1, 0, quantity * unit_price - discount_amount) AS net_sales,
           IFF(is_returned = 1, 0, quantity * (unit_price - unit_cost) - discount_amount) AS gross_profit
    FROM DEMO.RETAIL.RETAIL_SALES
)
SELECT region, category, SUM(net_sales) AS net_sales, SUM(gross_profit) AS gross_profit
FROM line_metrics
GROUP BY region, category
ORDER BY region, net_sales DESC;
