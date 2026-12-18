# Power BI Build Guide — Retail Analytics

## Status
This is a build specification and DAX source, not a native Power BI report or screenshot. The source dataset is synthetic and amounts are sample units with no defined currency.

## 1. Load data
Import `sample_retail_sales.csv` into Power BI Desktop. Rename the table to `FactRetailSales`. Set transaction date to Date, quantity to Whole Number, price/cost/discount to Decimal Number, and return flag to True/False. If the CSV uses a different return-field spelling, rename it consistently before adding measures.

## 2. Model
For this single-table sample, measures can be used directly. For an extensible star schema, create:
- `DimDate[Date]` 1-to-many `FactRetailSales[transaction_date]`
- `DimRegion[region]` 1-to-many fact
- `DimProductCategory[category]` 1-to-many fact
- `DimProduct[product]` 1-to-many fact

Use single-direction filtering from dimensions to fact. Avoid fact-to-fact relationships.

## 3. Add measures
Copy the measures from [powerbi_dax_measures.dax](powerbi_dax_measures.dax). Confirm the source field names and boolean representation in Power Query before pasting.

## 4. Report pages
**Page 1 — Executive overview**
- KPI cards: Net Sales, Gross Profit, Gross Margin %, Net Units, Return Line Rate %.
- Clustered column: Net Sales by Category.
- Combo chart: Net Sales and Gross Margin % by Category.
- Bar chart: Net Sales by Region.
- Slicers: Date, Region, Category.

**Page 2 — Product and returns**
- Matrix: Category > Product with Net Sales, Gross Profit, Gross Margin %, Net Units.
- Bar chart: Returned Lines by Category.
- Detail table: transaction date, region, category, product, quantity, return flag.

## 5. Validate
Reconcile net sales, gross profit, net units, and returned-line count to `analyze_retail.py` output. Test a returned line, a zero-discount line, and category/region slicers. Returned lines must contribute zero to net sales, gross profit and net units under the stated rule.

## 6. Capture genuine evidence
After building and opening the report in Power BI Desktop, capture the report canvas using the operating system screenshot tool. Save the unaltered image under `assets/powerbi-page-1.png` and update this README to embed it. Do not label generated SVGs or mockups as Power BI screenshots.
