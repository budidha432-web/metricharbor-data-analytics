# Retail Analytics | Store, Product & Customer Performance

**Project type:** Reproducible synthetic retail sales case study  
**Business problem:** Retail managers need to compare product-category revenue and margin, understand regional contribution, and account for returns and discounts consistently.

> **Data notice:** The included 12-row transaction sample is synthetic and illustrative. It is not customer, employer or production data. Amounts are sample units; currency is unspecified.

## Dataset and grain

[Sample retail sales CSV](sample_retail_sales.csv) — one row per transaction line, with date, region, category, product, quantity, unit price, unit cost, discount and return flag.

**Business rules**
- Net sales = quantity × unit price − discount; returned lines contribute zero.
- Gross profit = quantity × (unit price − unit cost) − discount; returned lines contribute zero.
- Net units exclude returned lines.
- Category and region summaries are calculated after line-level return/discount handling.

## Three findings from the included sample

Calculated from the committed CSV using the Python analysis:

1. **Electronics leads revenue:** 3,120 sample units, approximately 76.2% of total net sales (4,095).
2. **Home has the stronger category margin:** 488 gross profit on 975 net sales, approximately 50.05%, compared with Electronics at approximately 31.09%.
3. **Returns affect reported volume:** one of 12 transaction lines is flagged as returned; net units are 27 and gross profit is 1,458 after applying the return rule.

These findings describe only this small synthetic sample. They are not market insights or evidence of commercial impact.

## KPI definitions

| KPI | Definition |
|---|---|
| Net sales | Sales after line discounts and returns |
| Gross profit | Net sales less cost of goods sold |
| Gross margin % | Gross profit / net sales |
| Net units | Units excluding returned lines |
| Category contribution % | Category net sales / total net sales |

## Project artefacts

- [Synthetic dataset](sample_retail_sales.csv)
- [Python / pandas analysis](analyze_retail.py)
- [Snowflake SQL category analysis](retail_analysis.sql)

## Visual preview

![Retail analytics sample dashboard preview](assets/retail-preview.svg)

This is a generated visual summary of synthetic calculations, not a screenshot of a native Power BI report.

### Dashboard design previews

**Power BI-style layout**

![Retail Power BI dashboard design preview](assets/powerbi-dashboard-preview.svg)

**Tableau-style layout**

![Retail Tableau dashboard design preview](assets/tableau-dashboard-preview.svg)

These are generated design previews based on the synthetic sample, not screenshots captured from Power BI Desktop or Tableau Desktop. An editable Tableau `.twb` workbook source is included: [tableau_workbook.twb](tableau_workbook.twb). Open it in Tableau Desktop/Public and verify the CSV connection. A native Power BI `.pbix` is not included.

## Dashboard design

An executive page should show net sales, gross profit, gross margin and net units; category revenue/margin comparison; regional sales contribution; and transaction detail. A second page can add product ranking and return analysis.

## Run locally

From the repository root:
    python -m pip install -r requirements.txt
    python projects/retail-analytics/analyze_retail.py

## Limitations

The dataset is intentionally small and has no customer, inventory, promotion, store-cost or target tables. It cannot support repeat-customer, stockout, sell-through, promotion-lift or same-store-sales claims. SQL is a Snowflake example and has not been executed in a live warehouse. No native PBIX/TWBX dashboard is included.
