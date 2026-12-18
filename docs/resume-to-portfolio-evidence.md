# Resume-to-Portfolio Evidence Map

This document maps the analytics-project statements in the resume to repository evidence. All project datasets are synthetic and are independent practice—not employer work.

| Resume project statement | Portfolio evidence |
|---|---|
| Sales SQL analysis of synthetic sales and targets | projects/sales-performance/sample_sales.csv, sales_targets.csv, sales_analysis.sql |
| Sales Python/Pandas cleaning and analysis | projects/sales-performance Python analysis and repository sales analysis tests |
| Sales Power BI DAX and regional/product/trend reporting | projects/sales-performance/powerbi_dax_measures.dax, powerbi_guide.md, tableau_guide.md, dashboard previews |
| SLA compliance, ticket volume and operational trends | projects/sla-operations-analytics/sample_tickets.csv, analyze_sla.py, sla_analysis.sql, powerbi_dax_measures.dax |
| SLA team performance | team_assignments.csv, team_performance.py, team_performance.sql, team_performance_dax.dax |
| Retail product/category and returns analysis | sample_retail_sales.csv, analyze_retail.py, retail_analysis.sql, powerbi_dax_measures.dax |
| Retail monthly sales patterns | sample_retail_sales_trend.csv, monthly_sales_trend.py, monthly_sales_trend.sql, monthly_sales_trend_dax.dax |

## Reproducibility and evidence limits

- The SLA team assignment file is a synthetic one-to-one mapping joined to the synthetic ticket file. Team-level results are illustrative.
- The retail trend file is a separate six-month synthetic dataset created specifically to demonstrate month-level analysis. It does not establish real seasonal behaviour.
- Power BI DAX and build guides are source artefacts, not a published PBIX report.
- Dashboard preview images are generated design previews, not screenshots captured from Power BI Desktop or Tableau Desktop.
- Tableau .twb files are included as workbook source files but have not been validated in Tableau Desktop/Public.
- Snowflake SQL is authored for Snowflake syntax; no live Snowflake execution is claimed.
