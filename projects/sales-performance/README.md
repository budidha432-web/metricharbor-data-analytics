# Sales Performance & Business Intelligence

**Project type:** Reproducible synthetic BI case study  
**Business question:** What is driving sales, profitability and target performance across regions and product categories?

## 1. Business context

A fictional multi-region retailer needs a reliable view of sales performance to identify growth drivers, margin pressure and regional target gaps.

**Data integrity:** The sales and target CSVs are synthetic. They are not employer, client or production data. Currency is intentionally unspecified; amounts are sample units.

## 2. Business requirements

- Report monthly net sales, gross profit and gross margin.
- Compare actual sales against monthly regional targets.
- Compare regions and product categories.
- Identify product revenue and margin patterns.
- Track active order volume and average order value.
- Surface data-quality issues before publishing metrics.

## 3. Dataset grain and business rules

- `sample_sales.csv`: one row per order line.
- `sales_targets.csv`: one row per calendar month + region.
- Net sales = quantity × unit price − line discount; returned lines contribute zero.
- Gross profit = quantity × (unit price − unit cost) − line discount; returned lines contribute zero.
- Active orders = distinct orders with at least one non-returned line.
- Average order value = net sales ÷ active orders.
- Target attainment = net sales ÷ target at month + region grain.
- Aggregate sales to month + region before joining monthly targets; never repeat a monthly target across order lines.
- A product filter must not compare a product subset of sales to the full regional target.

See [data dictionary](data_dictionary.md).

## 4. Reproducible sample results

The Python implementation and automated tests calculate the following from the committed synthetic CSVs:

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

These are calculated outputs from the included sample, not market benchmarks or claims of business impact. Reproduce them using the [Python analysis](../python-analytics/README.md).

## 5. Project artefacts

- [Synthetic sales data](sample_sales.csv)
- [Monthly regional targets](sales_targets.csv)
- [Snowflake SQL analysis and validation](sales_analysis.sql)
- [Power BI DAX measures](powerbi_dax_measures.dax)
- [Power BI build guide](powerbi_guide.md)
- [Tableau build guide](tableau_guide.md)
- [Data dictionary](data_dictionary.md)

## 6. Dashboard design

**Page 1 — Executive overview**
- Net Sales, Gross Profit, Gross Margin %, Order Count, AOV and Target Attainment.
- Monthly sales trend and target comparison.
- Region and category contribution.

**Page 2 — Regional performance**
- Sales and margin by region.
- Actual versus target at month + region grain.
- Monthly regional trend and variance.

**Page 3 — Product performance**
- Category and product ranking.
- Sales versus gross margin scatter plot.
- Products with high sales but weaker margin.

## 7. Analysis and QA approach

1. Profile source row count, key uniqueness, nulls and numeric ranges.
2. Validate the one-row-per-order-line grain.
3. Apply return and discount rules consistently.
4. Calculate line-level sales and profit before aggregation.
5. Aggregate actuals to month + region before target comparison.
6. Reconcile SQL, Python and BI outputs using identical filters.
7. Test missing, duplicate, invalid, zero and boundary values.

## 8. Implementation status and limitations

- Python analysis and unit tests are runnable and included.
- SQL scripts are written for Snowflake but have not been executed against a live Snowflake account in this repository.
- DAX measures and build instructions are included; a native PBIX is not included.
- Tableau calculations and build instructions are included; a native TWB/TWBX is not included.
- The small synthetic dataset is for demonstrating logic, not forecasting or statistical inference.
- Recommendations must be derived from validated results, not assumed in advance.
