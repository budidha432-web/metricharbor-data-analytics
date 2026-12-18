# Sales Performance & Business Intelligence

**Project type:** Reproducible synthetic BI case study  
**Business question:** What is driving sales, profitability and target performance across regions and product categories?

## Business context

A fictional multi-region retailer needs a reliable view of sales performance to identify growth drivers, margin pressure and regional target gaps.

**Data integrity:** The sales and target CSVs are synthetic. They are not employer, client or production data. Currency is intentionally unspecified; amounts are sample units.

## Business requirements

- Report monthly net sales, gross profit and gross margin.
- Compare actual sales against monthly regional targets.
- Compare regions and product categories.
- Identify product revenue and margin patterns.
- Track active order volume and average order value.
- Surface data-quality issues before publishing metrics.

## Dataset grain and business rules

- sample_sales.csv: one row per order line.
- sales_targets.csv: one row per calendar month + region.
- Net sales = quantity × unit price − line discount; returned lines contribute zero.
- Gross profit = quantity × (unit price − unit cost) − line discount; returned lines contribute zero.
- Active orders = distinct orders with at least one non-returned line.
- Average order value = net sales ÷ active orders.
- Target attainment = net sales ÷ target at month + region grain.
- Aggregate sales to month + region before joining monthly targets; never repeat a monthly target across order lines.
- A product filter must not compare a product subset of sales to the full regional target.

See [data dictionary](data_dictionary.md).

## Three findings from the included sample

1. **Profitability:** Net sales of 91,700 and gross profit of 35,720 produce a gross margin of 38.95%.
2. **Target comparison:** Sample net sales of 91,700 against monthly regional targets totalling 48,500 produce overall attainment of 189.07%. This is a sample arithmetic result, not a forecast or business-impact claim.
3. **Returns and order activity:** One order line is returned; the sample has 22 active orders and an average order value of 4,168.18.

These results are calculated from the included synthetic files; amounts are sample units, not a specified currency.

## Reproducible sample results

| Measure | Result |
|---|---:|
| Source order lines | 24 |
| Accepted / rejected lines | 24 / 0 |
| Returned order lines | 1 |
| Active orders | 22 |
| Net sales | 91,700.00 |
| Gross profit | 35,720.00 |
| Gross margin | 38.95% |
| Average order value | 4,168.18 |
| Sum of monthly regional targets | 48,500.00 |
| Overall target attainment | 189.07% |

## Project artefacts

- [Synthetic sales data](sample_sales.csv)
- [Monthly regional targets](sales_targets.csv)
- [Snowflake SQL analysis and validation](sales_analysis.sql)
- [Power BI DAX measures](powerbi_dax_measures.dax)
- [Power BI build guide](powerbi_guide.md)
- [Tableau build guide](tableau_guide.md)
- [Data dictionary](data_dictionary.md)

## BI dashboard previews

The following visual assets document the intended report layouts for both BI tools. They are generated previews based on the synthetic case-study metrics, **not screenshots captured from Power BI Desktop or Tableau**, and they are not native workbook files.

### Power BI
![Power BI sales dashboard design preview](assets/powerbi-dashboard-preview.svg)

- [Open Power BI dashboard preview](assets/powerbi-dashboard-preview.svg)
- [Power BI build guide](powerbi_guide.md)
- [Power BI DAX measures](powerbi_dax_measures.dax)

### Tableau
![Tableau sales dashboard design preview](assets/tableau-dashboard-preview.svg)

- [Open Tableau dashboard preview](assets/tableau-dashboard-preview.svg)
- [Tableau build guide](tableau_guide.md)

**Native workbook:** [Open the editable Tableau workbook](tableau_workbook.twb). It is a generated `.twb` workbook source connected to the adjacent synthetic CSV; open it in Tableau Desktop/Public and verify the connection and views. A native Power BI `.pbix` is not included; use the DAX and build guide to create it in Power BI Desktop.

## Existing calculation preview

![Sales performance sample dashboard preview](assets/sales-preview.svg)

This is a generated visual summary of synthetic calculations, not a screenshot of a native Power BI report.

## Dashboard design

**Page 1 — Executive overview:** Net Sales, Gross Profit, Gross Margin %, Order Count, AOV and Target Attainment; monthly sales trend and target comparison; region and category contribution.

**Page 2 — Regional performance:** Sales and margin by region; actual versus target at month + region grain; monthly regional trend and variance.

**Page 3 — Product performance:** Category and product ranking; sales versus gross margin scatter plot; products with high sales but weaker margin.

## Analysis and QA approach

1. Profile source row count, key uniqueness, nulls and numeric ranges.
2. Validate the one-row-per-order-line grain.
3. Apply return and discount rules consistently.
4. Calculate line-level sales and profit before aggregation.
5. Aggregate actuals to month + region before target comparison.
6. Reconcile SQL, Python and BI outputs using identical filters.
7. Test missing, duplicate, invalid, zero and boundary values.

## Implementation status and limitations

- Python analysis and unit tests are runnable and included.
- SQL scripts are written for Snowflake but have not been executed against a live Snowflake account in this repository.
- DAX measures and build instructions are included; a native PBIX is not included.
- Tableau calculations and build instructions are included; a native TWB/TWBX is not included.
- The small synthetic dataset is for demonstrating logic, not forecasting or statistical inference.
- Recommendations must be derived from validated results, not assumed in advance.
