-- MetricHarbor | SQL analytics patterns
-- Adapt data types and syntax to your database platform.

-- 1. Latest record per business key
SELECT *
FROM source_events
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY business_key
  ORDER BY source_updated_at DESC NULLS LAST, ingested_at DESC
) = 1;

-- 2. Identify duplicate keys
SELECT business_key, COUNT(*) AS row_count
FROM source_events
GROUP BY business_key
HAVING COUNT(*) > 1;

-- 3. Running total by account
SELECT account_id, transaction_date, amount,
       SUM(amount) OVER (
         PARTITION BY account_id ORDER BY transaction_date
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_amount
FROM transactions;

-- 4. Month-over-month comparison
WITH monthly AS (
  SELECT DATE_TRUNC('MONTH', transaction_date) AS month_start,
         SUM(net_sales) AS net_sales
  FROM fact_sales
  GROUP BY 1
)
SELECT month_start, net_sales,
       LAG(net_sales) OVER (ORDER BY month_start) AS previous_month_sales,
       net_sales - LAG(net_sales) OVER (ORDER BY month_start) AS change_amount
FROM monthly;

-- 5. Avoid fanout: aggregate transaction lines before joining to other facts.
WITH sales_by_product AS (
  SELECT product_id, SUM(net_sales) AS net_sales
  FROM fact_sales GROUP BY product_id
)
SELECT p.category, SUM(s.net_sales) AS category_sales
FROM sales_by_product s
JOIN dim_product p ON p.product_id=s.product_id
GROUP BY p.category;

-- 6. Null and domain profiling
SELECT COUNT(*) AS rows_total,
       COUNT_IF(customer_id IS NULL) AS missing_customer,
       COUNT_IF(quantity <= 0) AS invalid_quantity,
       COUNT(DISTINCT transaction_id) AS distinct_transactions
FROM fact_sales;

-- 7. Anti-join to find orphan fact keys
SELECT f.product_id
FROM fact_sales f
LEFT JOIN dim_product d ON f.product_id=d.product_id
WHERE d.product_id IS NULL
GROUP BY f.product_id;
