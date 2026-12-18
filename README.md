# MetricHarbor | Data, BI & Analytics Portfolio

**Portfolio repository:** [@budidha432-web](https://github.com/budidha432-web)  
**Focus areas:** Data Analytics · Business Analysis · Business Intelligence · Analytics Engineering · Data Products

> Turning raw data into traceable metrics, useful reporting and better business decisions.

## Featured projects

- [Sales Performance & BI](projects/sales-performance/README.md) — synthetic sales and targets, SQL, Python companion analysis, Power BI DAX measures and Tableau/Power BI build guides.
- [SLA & Service Operations Analytics](projects/sla-operations-analytics/README.md) — synthetic support tickets plus team mapping, SLA compliance, team performance, priority diagnostics, Python/Pandas, Snowflake SQL and Power BI DAX.
- [Retail Analytics](projects/retail-analytics/README.md) — synthetic retail transactions, category revenue/margin, returns handling and a separate six-month dataset for monthly sales trends, with Python/Pandas, Snowflake SQL and Power BI DAX.
- [Cloud Data & BI](projects/cloud-data-bi/README.md) — S3-to-Snowflake reference architecture, mapping, sample input, validation SQL and operational runbook.
- [Business Analysis](projects/business-analysis/README.md) — requirement lifecycle, KPI definition, source mapping and UAT examples.
- [SQL Analytics](projects/sql-analytics/README.md) — query patterns for joins, windows, deduplication, reconciliation and performance analysis.
- [Python Analytics](projects/python-analytics/README.md) — runnable pandas analysis with unit tests and verified sample outputs.

## Resume-to-portfolio evidence map

The [resume-to-portfolio evidence map](docs/resume-to-portfolio-evidence.md) links each project claim to its datasets, SQL, Python, DAX and documentation.

## Native Tableau workbooks

Editable Tableau workbook source files (.twb) are included for all three case studies. Open each file in Tableau Desktop/Public and verify the adjacent CSV connection. These are workbook sources, not captured screenshots. Native Power BI .pbix files are not included.

- [Sales Performance Tableau workbook](projects/sales-performance/tableau_workbook.twb)
- [SLA & Operations Tableau workbook](projects/sla-operations-analytics/tableau_workbook.twb)
- [Retail Analytics Tableau workbook](projects/retail-analytics/tableau_workbook.twb)

## BI dashboard gallery

Browse all six Power BI-style and Tableau-style dashboard design previews in the [BI Dashboard Gallery](DASHBOARD_GALLERY.md). It covers Sales Performance, SLA & Operations, and Retail Analytics, with links to each project's source measures and build documentation. These are generated design previews, not native-tool screenshots.

## Dashboard preview gallery

These six portfolio visuals are generated dashboard design previews based on synthetic datasets. They document the intended Power BI and Tableau report layouts; they are **not captured from the Power BI or Tableau desktop applications**.

### Sales Performance

**Power BI**

![Sales Performance Power BI dashboard preview](projects/sales-performance/assets/powerbi-dashboard-preview.svg)

**Tableau**

![Sales Performance Tableau dashboard preview](projects/sales-performance/assets/tableau-dashboard-preview.svg)

### SLA & Operations

**Power BI**

![SLA Operations Power BI dashboard preview](projects/sla-operations-analytics/assets/powerbi-dashboard-preview.svg)

**Tableau**

![SLA Operations Tableau dashboard preview](projects/sla-operations-analytics/assets/tableau-dashboard-preview.svg)

### Retail Analytics

**Power BI**

![Retail Analytics Power BI dashboard preview](projects/retail-analytics/assets/powerbi-dashboard-preview.svg)

**Tableau**

![Retail Analytics Tableau dashboard preview](projects/retail-analytics/assets/tableau-dashboard-preview.svg)

[Open the full dashboard gallery](DASHBOARD_GALLERY.md). Genuine application-captured screenshots and native Power BI PBIX files are not included.

## Evidence and implementation status

| Capability | Included evidence | Honest status |
|---|---|---|
| SQL | Snowflake analysis, transformations, validation and query patterns | Source files included; live warehouse execution is not claimed |
| Power BI | DAX measure files, build guides and generated Power BI-style previews for Sales, SLA and Retail | DAX source and reproducible build specifications included; no native PBIX or genuine Power BI Desktop screenshots |
| Tableau | Tableau workbook source files, build guides and generated Tableau-style previews | .twb sources included but not validated in Tableau Desktop/Public; no genuine application screenshots |
| Python | pandas analysis scripts, sample CSVs and automated tests | Runnable code included; test coverage varies by project |
| Business analysis | Requirements, business rules, source mapping and UAT examples | Documentation and template artefacts |
| AWS S3 + Snowflake | Architecture, DDL, load example, transformations, checks and runbook | Reference design; no live cloud deployment is claimed |
| SLA operations | Ticket-level sample, synthetic team mapping, SLA logic, priority/team analysis and DAX | Synthetic case study; targets and team assignments are illustrative |
| Retail analytics | Transaction sample, return/discount rules, six-month trend sample and category/monthly analysis | Synthetic case study; limited sample size and period |

## Additional domain briefs

These folders contain business-question and KPI-design briefs, not complete end-to-end implementations:
- [Healthcare operations analytics](projects/healthcare-analytics/README.md)
- [Supply chain analytics](projects/supply-chain-analytics/README.md)
- [Finance & MIS](projects/finance-mis/README.md)
- [HR analytics](projects/hr-analytics/README.md)
- [Marketing analytics](projects/marketing-analytics/README.md)
- [AI-assisted analytics](projects/ai-analytics/README.md)

## Browser dashboard demo

The [dashboard HTML source](dashboard-demo.html) reads committed synthetic CSV files and calculates KPIs in the browser. To run it locally from the repository root, start a static server with python -m http.server 8000 and open http://localhost:8000/dashboard-demo.html. Opening the HTML directly with file:// blocks its CSV fetch. GitHub Pages is not enabled, so no public hosted dashboard URL is claimed.

## Reproducibility

Install dependencies and run:
    python -m pip install -r requirements.txt
    python projects/python-analytics/analyze_sales.py
    python projects/sla-operations-analytics/analyze_sla.py
    python projects/sla-operations-analytics/team_performance.py
    python projects/retail-analytics/analyze_retail.py
    python projects/retail-analytics/monthly_sales_trend.py
    python -m unittest discover -s tests -v

GitHub Actions runs the repository's configured sample analyses and automated tests on pushes and pull requests to main.

## Portfolio integrity

- All sample datasets are synthetic and clearly labelled.
- No employer, customer or production data is represented.
- Sample calculations are not professional achievements or claimed business impact.
- A source SQL file, DAX measure, design guide, generated preview and deployed dashboard are different evidence levels; the repository labels them separately.
- No currency is inferred where the sample data does not define one.
- No credentials or production secrets are stored in this repository.

See [portfolio integrity and review notes](docs/portfolio-integrity-and-review.md) and [portfolio skills matrix](docs/portfolio-skills-matrix.md).
