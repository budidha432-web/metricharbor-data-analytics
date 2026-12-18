-- MetricHarbor | Sales Performance case study
-- Dialect: Snowflake SQL
-- Grain: one row per order line
-- Source: synthetic sample_sales.csv

-- 1. Source profile
SELECT
    COUNT(*) AS row_count,
    COUNT(DISTINCT order_line_id) AS distinct_order_lines,
    COUNT(DISTINCT order_id) AS distinct_orders,
    COUNT_IF(order_line_id IS NULL) AS null_line_ids,
    COUNT_IF(order_id IS NULL) AS null_order_ids,
    COUNT_IF(order_date IS NULL) AS null_order_dates,
    COUNT_IF(quantity <= 0) AS invalid_quantities,
    COUNT_IF(unit_price < 0 OR unit_cost < 0) AS invalid_prices_or_costs
FROM sales;

-- 2. Duplicate order-line keys (expected result: zero rows)
SELECT order_line_id, COUNT(*) AS duplicate_count
FROM sales
GROUP BY order_line_id
HAVING COUNT(*) > 1;

-- 3. Line-level business metrics
-- Returned orders are excluded from net sales and gross profit.
WITH line_metrics AS (
    SELECT
        order_line_id,
        order_id,
        TO_DATE(order_date) AS order_date,
        region,
        product_category,
        product_name,
        quantity,
        unit_price,
        unit_cost,
        discount_amount,
        is_returned,
        CASE WHEN is_returned THEN 0
             ELSE quantity * unit_price - COALESCE(discount_amount, 0)
        END AS net_sales,
        CASE WHEN is_returned THEN 0
             ELSE quantity * (unit_price - unit_cost) - COALESCE(discount_amount, 0)
        END AS gross_profit
    FROM sales
)
SELECT *
FROM line_metrics
ORDER BY order_date, order_id, order_line_id;

-- 4. Monthly sales by region
WITH line_metrics AS (
    SELECT
        DATE_TRUNC('MONTH', TO_DATE(order_date)) AS sales_month,
        region,
        order_id,
        CASE WHEN is_returned THEN 0
             ELSE quantity * unit_price - COALESCE(discount_amount, 0)
        END AS net_sales,
        CASE WHEN is_returned THEN 0
             ELSE quantity * (unit_price - unit_cost) - COALESCE(discount_amount, 0)
        END AS gross_profit
    FROM sales
)
SELECT
    sales_month,
    region,
    SUM(net_sales) AS net_sales,
    SUM(gross_profit) AS gross_profit,
    SUM(gross_profit) / NULLIF(SUM(net_sales), 0) AS gross_margin_pct,
    COUNT(DISTINCT IFF(net_sales > 0, order_id, NULL)) AS orders,
    SUM(net_sales) / NULLIF(COUNT(DISTINCT IFF(net_sales > 0, order_id, NULL)), 0) AS average_order_value
FROM line_metrics
GROUP BY sales_month, region
ORDER BY sales_month, region;

-- 5. Actual versus target
-- Aggregate sales to month + region before joining targets.
WITH actuals AS (
    SELECT
        DATE_TRUNC('MONTH', TO_DATE(order_date)) AS sales_month,
        region,
        SUM(CASE WHEN is_returned THEN 0
                 ELSE quantity * unit_price - COALESCE(discount_amount, 0)
            END) AS net_sales
    FROM sales
    GROUP BY 1, 2
)
SELECT
    a.sales_month,
    a.region,
    a.net_sales,
    t.sales_target,
    a.net_sales - t.sales_target AS variance_to_target,
    a.net_sales / NULLIF(t.sales_target, 0) AS target_attainment_pct
FROM actuals a
LEFT JOIN sales_targets t
    ON a.sales_month = t.target_month
   AND a.region = t.region
ORDER BY a.sales_month, a.region;

-- 6. Product profitability
SELECT
    product_name,
    product_category,
    SUM(CASE WHEN is_returned THEN 0
             ELSE quantity * unit_price - COALESCE(discount_amount, 0)
        END) AS net_sales,
    SUM(CASE WHEN is_returned THEN 0
             ELSE quantity * (unit_price - unit_cost) - COALESCE(discount_amount, 0)
        END) AS gross_profit,
    gross_profit / NULLIF(net_sales, 0) AS gross_margin_pct
FROM sales
GROUP BY product_name, product_category
ORDER BY net_sales DESC;

-- 7. Monthly trend with previous month comparison
WITH monthly AS (
    SELECT
        DATE_TRUNC('MONTH', TO_DATE(order_date)) AS sales_month,
        SUM(CASE WHEN is_returned THEN 0
                 ELSE quantity * unit_price - COALESCE(discount_amount, 0)
            END) AS net_sales
    FROM sales
    GROUP BY 1
)
SELECT
    sales_month,
    net_sales,
    LAG(net_sales) OVER (ORDER BY sales_month) AS previous_month_sales,
    (net_sales - previous_month_sales)
        / NULLIF(previous_month_sales, 0) AS month_over_month_growth
FROM monthly
ORDER BY sales_month;

-- 8. Reconciliation: compare source line count to distinct line key count.
SELECT
    COUNT(*) AS source_rows,
    COUNT(DISTINCT order_line_id) AS unique_order_lines,
    COUNT(*) - COUNT(DISTINCT order_line_id) AS duplicate_line_difference
FROM sales;
