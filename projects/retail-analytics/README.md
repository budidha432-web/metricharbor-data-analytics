# Retail Analytics | Store, Product & Customer Performance

## Business objective
Understand sales trends, product mix, store performance, promotion effectiveness and repeat customer behavior.

## Questions answered
Which stores/categories contribute most to revenue and margin? Are growth and margin moving together? Which products are slow-moving or out of stock? Do promotions lift sales without destroying margin? What share of customers return?

## KPI contract
| KPI | Definition |
|---|---|
| Net sales | Gross line amount less discounts and returns |
| Gross margin | Net sales less cost of goods sold |
| Gross margin % | Gross margin / net sales |
| Units sold | Sum of net units after returns |
| Average basket value | Net sales / distinct baskets |
| Sell-through % | Units sold / (units sold + ending inventory), if approved |
| Stockout rate | Out-of-stock store-product-days / eligible store-product-days |
| Repeat customer rate | Customers with 2+ qualifying purchases / purchasing customers |

## Model
Star schema: FactSales, FactInventory, DimDate, DimStore, DimProduct, DimCustomer and DimPromotion. Define grain before joining facts; aggregate facts independently to avoid fanout.

## Dashboard pages
1. Executive overview: sales, margin, growth, target attainment.
2. Store comparison: ranking and same-store trend.
3. Product/category: mix, margin, returns and slow movers.
4. Inventory: stockout, days of cover and replenishment risk.
5. Promotion: pre/post comparison and margin impact.

## SQL pattern
```sql
SELECT d.month_start, s.store_region, p.category,
       SUM(f.net_sales) AS net_sales,
       SUM(f.net_sales - f.unit_cost * f.net_units) AS gross_margin,
       COUNT(DISTINCT f.order_id) AS orders
FROM fact_sales f
JOIN dim_date d ON f.date_key=d.date_key
JOIN dim_store s ON f.store_key=s.store_key
JOIN dim_product p ON f.product_key=p.product_key
GROUP BY 1,2,3;
```

Validate return sign conventions, basket grain, inventory snapshot timing, promotion attribution and comparable-store definitions. Synthetic examples only.
