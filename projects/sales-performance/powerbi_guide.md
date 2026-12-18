# Power BI Build Guide

## 1. Load the data
1. Open Power BI Desktop.
2. Select **Get data → Text/CSV**.
3. Load `sample_sales.csv` and `sales_targets.csv`.
4. Set order_date and target_month to Date; set prices, costs, discounts and targets to Decimal Number; set quantity to Whole Number.

## 2. Create the model
Recommended star schema:
- FactSales: sales line records.
- FactSalesTargets: monthly regional target records.
- DimDate: continuous calendar table.
- DimRegion: unique region list.
- DimProduct: product and category attributes.

Create one-to-many, single-direction relationships from dimensions to facts. Relate both fact tables to shared Date and Region dimensions. Do not create a direct many-to-many relationship between the two fact tables.

## 3. Add measures
Copy measures from [powerbi_dax_measures.dax](powerbi_dax_measures.dax). Check that your model uses the same field names and Boolean type. If the CSV import converts is_returned to text, convert it to True/False in Power Query first.

## 4. Build report pages

### Executive overview
- KPI cards: Net Sales, Gross Profit, Gross Margin %, Order Count, Average Order Value, Target Attainment %.
- Line chart: Net Sales by month.
- Clustered bar: Net Sales by region.
- Donut or bar: Net Sales by product category.
- Slicers: Date, Region, Category.

### Regional performance
- Matrix: Region × Month with Net Sales, Target, Variance and Attainment.
- Bar chart: Gross Margin % by region.
- Conditional formatting for negative variance.

### Product performance
- Bar chart: Top products by Net Sales.
- Scatter: Net Sales against Gross Margin %.
- Table: Product, Category, Net Sales, Gross Profit and Margin.

## 5. Quality assurance
- Reconcile Net Sales to SQL for the same filter context.
- Confirm order count uses DISTINCTCOUNT(order_id).
- Confirm targets do not multiply when product filters are applied.
- Check totals, blanks, date filters and returned-line treatment.
- Label all figures as synthetic demonstration data.

A native PBIX is not included in this repository yet; this guide and DAX file make the report reproducible in Power BI Desktop.
