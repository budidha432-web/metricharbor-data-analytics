# Retail Analytics | Store, Product & Customer Performance

**Project type:** Reproducible synthetic retail sales case study  
**Business problem:** Retail managers need to compare product-category revenue and margin, understand regional contribution, analyse monthly sales movement, and account for returns and discounts consistently.

> **Data notice:** Both included retail datasets are synthetic and illustrative. The original 12-row transaction sample and the separate six-month trend sample are not customer, employer or production data. Amounts are sample units; currency is unspecified.

## Datasets and grain

- [Core retail sales sample](sample_retail_sales.csv) — one row per transaction line, with date, region, category, product, quantity, unit price, unit cost, discount and return flag.
- [Six-month retail trend sample](sample_retail_sales_trend.csv) — a separate 24-row synthetic dataset spanning June–November 2026 for monthly sales trend and month-over-month analysis.

**Business rules**
- Net sales = quantity × unit price − discount; returned lines contribute zero.
- Gross profit = quantity × (unit price − unit cost) − discount; returned lines contribute zero.
- Net units exclude returned lines.
- Category and region summaries are calculated after line-level return/discount handling.
- Monthly sales trends use the separate six-month dataset and do not establish real-world seasonality.

## Three findings from the core sample

Calculated from the committed core CSV using the Python analysis:

1. **Electronics leads revenue:** 3,120 sample units, approximately 76.2% of total net sales (4,095).
2. **Home has the stronger category margin:** 488 gross profit on 975 net sales, approximately 50.05%, compared with Electronics at approximately 31.09%.
3. **Returns affect reported volume:** one of 12 transaction lines is flagged as returned; net units are 27 and gross profit is 1,458 after applying the return rule.

These findings describe only the small core synthetic sample. They are not market insights or evidence of commercial impact.

## Monthly sales trend analysis

The separate six-month dataset supports month-level sales reporting and month-over-month comparison.

- [Six-month trend dataset](sample_retail_sales_trend.csv)
- [Python / pandas monthly trend analysis](monthly_sales_trend.py)
- [Snowflake SQL monthly trend analysis](monthly_sales_trend.sql)
- [Power BI DAX monthly trend measures](monthly_sales_trend_dax.dax)

Run the trend analysis to calculate monthly net sales, gross profit, gross margin and month-over-month sales change. The six-month period is illustrative and must not be described as proof of seasonal behaviour.

## KPI definitions

| KPI | Definition |
|---|---|
| Net sales | Sales after line discounts and returns |
| Gross profit | Net sales less cost of goods sold |
| Gross margin % | Gross profit / net sales |
| Net units | Units excluding returned lines |
| Category contribution % | Category net sales / total net sales |
| Monthly sales change % | Current month net sales compared with prior month |

## Project artefacts

- [Core synthetic dataset](sample_retail_sales.csv)
- [Python / pandas core analysis](analyze_retail.py)
- [Snowflake SQL category analysis](retail_analysis.sql)
- [Power BI DAX measures](powerbi_dax_measures.dax)
- [Power BI build guide](powerbi_guide.md)
- [Tableau build guide](tableau_guide.md)

## Visual preview

![Retail analytics sample dashboard preview](assets/retail-preview.svg)

This is a generated visual summary of synthetic calculations, not a screenshot of a native Power BI report.

### Dashboard design previews

**Power BI-style layout**

![Retail Power BI dashboard design preview](assets/powerbi-dashboard-preview.svg)

**Tableau-style layout**

![Retail Tableau dashboard design preview](assets/tableau-dashboard-preview.svg)

These are generated design previews based on the synthetic sample, not screenshots captured from Power BI Desktop or Tableau Desktop. An editable Tableau .twb workbook source is included: [tableau_workbook.twb](tableau_workbook.twb). Open it in Tableau Desktop/Public and verify the CSV connection. A native Power BI .pbix is not included.

## Dashboard design

An executive page should show net sales, gross profit, gross margin and net units; category revenue/margin comparison; regional sales contribution; and transaction detail. A monthly trend page should show net sales, gross profit and month-over-month movement from the six-month trend dataset. Product ranking and return analysis can be used as drill-downs.

## Run locally

From the repository root:
    python -m pip install -r requirements.txt
    python projects/retail-analytics/analyze_retail.py
    python projects/retail-analytics/monthly_sales_trend.py

## Limitations

The core dataset is intentionally small and has no customer, inventory, promotion, store-cost or target tables. It cannot support repeat-customer, stockout, sell-through, promotion-lift or same-store-sales claims. The six-month trend sample demonstrates monthly analysis only; it is not evidence of seasonality. SQL is authored for Snowflake and has not been executed in a live warehouse. No native PBIX dashboard is included.
