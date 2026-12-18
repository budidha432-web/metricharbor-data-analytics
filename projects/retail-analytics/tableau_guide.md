# Retail Analytics — Tableau Dashboard Build Guide

## Purpose
Build a retail performance dashboard from the synthetic retail transaction sample. The companion six-month dataset supports monthly sales trend analysis.

## Data sources
- Core view: sample_retail_sales.csv
- Monthly trend view: sample_retail_sales_trend.csv

Use one source per data model unless you intentionally append the two files. They are different sample datasets and should not be blindly unioned because the core sample is a 12-row illustrative snapshot and the trend file is a separate six-month scenario.

## Recommended fields and calculations
Create calculated fields using the same business rules as the SQL and Power BI measures:
- Net Sales: if returned, zero; otherwise quantity * unit price - discount amount.
- Gross Profit: if returned, zero; otherwise quantity * (unit price - unit cost) - discount amount.
- Gross Margin %: SUM(Gross Profit) / SUM(Net Sales).
- Net Units: sum quantity for non-returned rows.
- Sales Month: month of order_date.
- Monthly Sales Change %: compare current month's net sales with prior month's net sales using a table calculation or a month-level scaffold.

## Suggested dashboard sheets
1. Executive KPI strip: Net Sales, Gross Profit, Gross Margin %, Net Units and Returned Lines.
2. Category performance: category net sales and gross margin.
3. Regional performance: net sales by region and category.
4. Product ranking: products ranked by net sales and gross profit.
5. Monthly trend: month-level net sales and gross profit from the six-month trend dataset, with month-over-month movement.

## Validation
- Confirm returned lines contribute zero to net sales, gross profit and net units.
- Reconcile category and regional totals with retail_analysis.sql and analyze_retail.py.
- Reconcile monthly totals with monthly_sales_trend.sql and monthly_sales_trend.py.
- Keep amounts labelled as sample units; no currency is specified.
- Do not infer seasonality from this six-month synthetic sample.

## Workbook source
The editable Tableau workbook source is [tableau_workbook.twb](tableau_workbook.twb). Open it in Tableau Desktop/Public and verify its CSV connection and worksheet definitions. The workbook has not been validated in Tableau Desktop/Public. This guide and the generated dashboard preview are not evidence of a captured application screenshot.
