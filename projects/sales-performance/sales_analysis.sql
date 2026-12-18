-- Monthly regional sales
SELECT DATE_TRUNC('MONTH', order_date) AS order_month, region,
       SUM(quantity * unit_price - COALESCE(discount_amount, 0)) AS net_sales,
       COUNT(DISTINCT order_id) AS orders
FROM sales
WHERE COALESCE(is_returned, FALSE) = FALSE
GROUP BY 1,2 ORDER BY 1,2;

-- Top products
SELECT product_name,
       SUM(quantity * unit_price - COALESCE(discount_amount, 0)) AS net_sales
FROM sales GROUP BY product_name ORDER BY net_sales DESC LIMIT 10;