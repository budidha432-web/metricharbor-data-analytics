# Tableau Build Guide

## 1. Connect
1. Open Tableau Desktop or Tableau Public.
2. Connect to `sample_sales.csv` and `sales_targets.csv`.
3. Set order_date and target_month to Date, measures to numeric types, and is_returned to Boolean.
4. Relate the two logical tables through shared month and region dimensions, or use a pre-aggregated monthly-region extract for the target comparison. Avoid physically joining monthly targets to every order line.

## 2. Create calculated fields

**Net Sales**
`IF [is_returned] THEN 0 ELSE [quantity] * [unit_price] - IFNULL([discount_amount],0) END`

**Gross Profit**
`IF [is_returned] THEN 0 ELSE [quantity] * ([unit_price] - [unit_cost]) - IFNULL([discount_amount],0) END`

**Gross Margin %**
`SUM([Gross Profit]) / SUM([Net Sales])`

**Order Count**
`COUNTD(IF NOT [is_returned] THEN [order_id] END)`

**Average Order Value**
`SUM([Net Sales]) / [Order Count]`

## 3. Worksheets
- KPI strip: Net Sales, Gross Profit, Gross Margin %, Order Count.
- Monthly trend: continuous month on Columns and SUM(Net Sales) on Rows.
- Regional comparison: Region and SUM(Net Sales), color by Gross Margin %.
- Category mix: Category and SUM(Net Sales).
- Product profitability: Net Sales versus Gross Margin % scatter plot.

## 4. Dashboard assembly
Create an executive dashboard with KPI strip, monthly trend, regional comparison and category mix. Add Date, Region and Category filters. Use dashboard filter actions to let a region selection update the product view.

## 5. Validate
- Compare Tableau totals to SQL for the same filters.
- Confirm COUNTD(order_id), not COUNT(order_id).
- Check returned lines are excluded consistently.
- Validate target values at Month + Region grain to avoid duplication.
- Add a note that the dataset is synthetic.

A native Tableau workbook is not included yet; follow this guide to reproduce the analysis in Tableau.
