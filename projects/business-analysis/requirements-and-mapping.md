# Business Analysis | Sales Reporting Requirements & Source Mapping

## Scenario

A fictional multi-region retailer wants a monthly sales report comparing actual net sales with approved targets by region. This is a portfolio example using synthetic data, not a signed-off client requirement.

## Business objective

Help regional sales managers monitor net sales, gross profit, gross margin, order volume and target variance using consistent definitions.

## Stakeholders and decisions

| Stakeholder | Decision supported |
|---|---|
| Sales leadership | Which regions are above or below target? |
| Regional manager | Which months and categories need investigation? |
| Finance | Do reported totals reconcile to the agreed sales basis? |
| BI / data team | Are source data, transformation rules and report filters reliable? |

## Source-to-target mapping

| Source file | Source field | Target field | Transformation / business rule | Validation |
|---|---|---|---|---|
| sample_sales.csv | order_line_id | FactSales.order_line_id | Preserve as order-line key | Mandatory and unique |
| sample_sales.csv | order_id | FactSales.order_id | Preserve; repeats across order lines | Mandatory |
| sample_sales.csv | order_date | DimDate.date | Parse as date; map to date key | Valid date |
| sample_sales.csv | region | DimRegion.region | Trim and standardize approved region labels | Mandatory; reference list |
| sample_sales.csv | product_category | DimProduct.category | Preserve approved category | Not blank |
| sample_sales.csv | quantity | FactSales.quantity | Numeric units | Greater than zero |
| sample_sales.csv | unit_price | FactSales.unit_price | Numeric unit selling price | Zero or greater |
| sample_sales.csv | unit_cost | FactSales.unit_cost | Numeric unit cost | Zero or greater |
| sample_sales.csv | discount_amount | FactSales.discount_amount | Total discount at order-line grain | Zero or greater; not above gross line sales |
| sample_sales.csv | is_returned | FactSales.is_returned | Parse to Boolean | Valid Boolean |
| Derived | quantity × unit_price − discount_amount | FactSales.net_sales | Set to zero when is_returned = true | Recalculate independently |
| Derived | quantity × (unit_price − unit_cost) − discount_amount | FactSales.gross_profit | Set to zero when is_returned = true | Recalculate independently |
| sales_targets.csv | target_month + region | FactSalesTargets.month + region | One target per calendar month and region | Unique at month + region grain |
| Derived | net_sales ÷ sales_target | Target Attainment % | Calculate after actuals aggregate to month + region | Handle zero/missing target |

## KPI dictionary

| KPI | Definition |
|---|---|
| Net sales | Quantity × unit price − line discount; returned lines contribute zero |
| Gross profit | Quantity × (unit price − unit cost) − line discount; returned lines contribute zero |
| Gross margin % | Gross profit ÷ net sales |
| Active orders | Distinct orders with at least one non-returned line |
| Average order value | Net sales ÷ active orders |
| Target variance | Actual net sales − target |
| Target attainment % | Actual net sales ÷ target |

Currency is unspecified in the synthetic files. Business owners must confirm currency, tax treatment, return timing, target ownership and fiscal calendar before real-world use.

## User story

As a regional sales manager, I want to compare monthly net sales with the approved target for my region so that I can identify performance gaps and investigate the underlying products and orders.

## Acceptance criteria

- The selected month and region display net sales and the approved target.
- Actuals are aggregated to month + region before target comparison.
- Target values are not multiplied by order-line joins.
- Returned lines are excluded consistently from sales, profit and active-order calculations.
- Missing targets are flagged and are not silently converted to zero.
- Report totals reconcile to independently calculated SQL/Python results.
- Refresh timestamp, selected filters and currency basis are visible.
- Users see only data permitted by their access role.

## UAT checklist

- [ ] Source row count, date range and order-line grain are validated.
- [ ] Mandatory fields, duplicate keys and invalid numeric values are tested.
- [ ] Return and discount rules are independently recalculated.
- [ ] Month + region targets are unique and reconcile.
- [ ] Product filters do not create misleading target comparisons.
- [ ] Null, zero, negative and boundary cases are tested.
- [ ] Report totals match SQL/Python for identical filters.
- [ ] Access roles, refresh status and error handling are reviewed.
- [ ] Business owner approves definitions before release.

## Deliverables in this portfolio

This folder provides requirement and mapping examples. The synthetic source data, SQL, DAX and reproducible Python checks are in the [Sales Performance project](../sales-performance/README.md). No real business sign-off is implied.
