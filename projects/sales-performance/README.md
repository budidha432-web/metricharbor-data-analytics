# Sales Performance & Business Intelligence

**Project type:** End-to-end BI case study  
**Business question:** What is driving sales, profitability and target performance across regions and product categories?

## 1. Business context

A fictional multi-region retailer wants a reliable view of sales performance. Business leaders need to identify growth drivers, margin pressure and underperforming regions, then decide where to focus commercial action.

**Dataset:** Synthetic demonstration records only. This is not employer or production data.

## 2. Business requirements

- Provide monthly revenue, gross profit and gross margin.
- Compare actual revenue against monthly targets.
- Compare regions and product categories.
- Identify the best and weakest products by revenue and margin.
- Track order volume and average order value.
- Surface data-quality issues before publishing metrics.

## 3. KPI definitions

| KPI | Definition |
|---|---|
| Gross sales | Sum of quantity × unit price before discounts |
| Net sales | Gross sales − discount amount; returned orders excluded from this demo |
| Gross profit | Net sales − quantity × unit cost |
| Gross margin % | Gross profit ÷ net sales |
| Orders | Distinct count of order IDs |
| Average order value | Net sales ÷ distinct orders |
| Target attainment % | Net sales ÷ sales target |
| Variance to target | Net sales − sales target |

**Important modelling rule:** The sample file has one row per order line. Count distinct orders, not rows, when calculating order volume.

## 4. Data model

- `sample_sales.csv`: one row per order line.
- `sales_targets.csv`: one row per month and region.
- Join the target table to a shared Month and Region reporting grain; do not join monthly targets directly to order lines without controlling for duplication.
- Recommended star schema: FactSales, FactSalesTargets, DimDate, DimRegion, DimProduct.

See [data dictionary](data_dictionary.md).

## 5. Project files

- [Synthetic sales data](sample_sales.csv)
- [Monthly regional targets](sales_targets.csv)
- [SQL analysis and validation](sales_analysis.sql)
- [Power BI DAX measures](powerbi_dax_measures.dax)
- [Power BI build guide](powerbi_guide.md)
- [Tableau build guide](tableau_guide.md)
- [Data dictionary](data_dictionary.md)

## 6. Dashboard design

**Page 1 — Executive overview**
- Net sales, gross profit, gross margin, orders, AOV and target attainment.
- Monthly sales trend and target comparison.
- Region and category contribution.

**Page 2 — Regional performance**
- Sales and margin by region.
- Actual versus target.
- Monthly regional trend and variance.

**Page 3 — Product performance**
- Category and product ranking.
- Sales versus gross margin scatter plot.
- Products with high sales but weak margin.

## 7. Analysis approach

1. Profile the source data and validate row grain.
2. Check null keys, invalid quantities, negative prices and duplicate line IDs.
3. Calculate sales and profit at order-line level.
4. Aggregate to month and region before comparing to monthly targets.
5. Build a semantic model with reusable measures.
6. Validate dashboard totals against SQL outputs.
7. Explain the business implication of each finding.

## 8. Recommendations framework

Use the completed dashboard to identify:
- Regions below target for multiple periods.
- Categories contributing revenue but eroding margin.
- Products with high sales and low profitability.
- Changes in order volume and average order value.

Recommendations must be based on the actual calculated results, not assumed in advance.

## 9. Limitations and integrity

- All records and targets are fictional and created for portfolio practice.
- The dataset is small and is not suitable for forecasting or statistical claims.
- The project documents a reproducible demonstration workflow, not a production deployment.
- Power BI and Tableau implementation guides are supplied; native PBIX and Tableau workbook files are not included yet.
