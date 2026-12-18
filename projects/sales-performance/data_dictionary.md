# Data Dictionary — Sales Performance

## sample_sales.csv

**Grain:** one record per order line. An order may contain multiple lines.

| Column | Type | Description |
|---|---|---|
| order_line_id | Text | Unique order-line business key |
| order_id | Text | Order identifier; repeats across lines |
| order_date | Date | Order date (YYYY-MM-DD) |
| region | Text | Sales region |
| product_category | Text | Product category |
| product_name | Text | Product description |
| quantity | Integer | Units sold; positive in this sample |
| unit_price | Decimal | Selling price per unit |
| unit_cost | Decimal | Cost per unit |
| discount_amount | Decimal | Total line discount amount |
| is_returned | Boolean | Whether the order line is returned |

## sales_targets.csv

**Grain:** one record per calendar month and region.

| Column | Type | Description |
|---|---|---|
| target_month | Date | First day of target month |
| region | Text | Region matching the sales data |
| sales_target | Decimal | Monthly net-sales target |

## Business rules

- Net sales = quantity × unit price − discount amount.
- Returned lines contribute zero net sales and zero gross profit in this simplified case study.
- Gross profit = quantity × (unit price − unit cost) − discount amount.
- Gross margin % = gross profit ÷ net sales.
- Order count is a distinct count of order IDs, not a count of order lines.
- Monthly targets must be joined after sales are aggregated to month + region. Joining the target directly to individual order lines repeats the target and overstates it.
