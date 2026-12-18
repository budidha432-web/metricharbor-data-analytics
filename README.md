# MetricHarbor | Data, BI & Analytics Portfolio

**Portfolio repository:** [@budidha432-web](https://github.com/budidha432-web)  
**Focus areas:** Data Analytics · Business Analysis · Business Intelligence · Analytics Engineering · Data Products

> Turning raw data into traceable metrics, useful reporting and better business decisions.

## Start here

- [Sales Performance](projects/sales-performance/README.md) — synthetic dataset, Snowflake SQL analysis, DAX measures, and Power BI/Tableau build guides.
- [Cloud Data & BI](projects/cloud-data-bi/README.md) — S3-to-Snowflake reference architecture, mapping, sample input, validation SQL and operational runbook.
- [Business Analysis](projects/business-analysis/README.md) — requirement lifecycle, KPI definition, source mapping and UAT examples.
- [SQL Analytics](projects/sql-analytics/README.md) — query patterns for joins, windows, deduplication, reconciliation and performance analysis.
- [Python Analytics](projects/python-analytics/README.md) — runnable pandas analysis with unit tests and verified sample outputs.

## What is actually included

| Capability | Repository evidence | Status |
|---|---|---|
| SQL analytics | Snowflake SQL scripts, query patterns and synthetic data | Source files included; validate in Snowflake before production use |
| Power BI | DAX measures and a detailed build guide | No native PBIX file is included |
| Tableau | Calculated-field and dashboard build guide | No native TWB/TWBX workbook is included |
| Python | Runnable pandas script and automated tests | Included; tests run in GitHub Actions |
| Business analysis | Requirements, business rules, mapping and UAT examples | Documentation/template artefacts included |
| AWS S3 + Snowflake | Architecture, DDL, transformations, quality checks and runbook | Reference design; no live cloud deployment is claimed |
| AI-assisted analytics | Use-case register and review guardrails | Concept and evaluation guidance, not a deployed AI product |

## Additional domain briefs

The following folders contain business-question and KPI-design briefs. They are not presented as fully implemented dashboards or end-to-end projects:

- [Retail analytics](projects/retail-analytics/README.md)
- [Healthcare operations analytics](projects/healthcare-analytics/README.md)
- [Supply chain analytics](projects/supply-chain-analytics/README.md)
- [Finance & MIS](projects/finance-mis/README.md)
- [HR analytics](projects/hr-analytics/README.md)
- [Marketing analytics](projects/marketing-analytics/README.md)
- [AI-assisted analytics](projects/ai-analytics/README.md)

## Browser dashboard demo

The [dashboard HTML source](dashboard-demo.html) reads the committed synthetic CSV files and calculates the KPIs in the browser. To run it locally from the repository root, start a static server with `python -m http.server 8000` and open `http://localhost:8000/dashboard-demo.html`. Opening the HTML directly with `file://` will block its CSV fetch. GitHub Pages is not enabled for this repository, so no public hosted dashboard URL is claimed.

## Reproducibility

Install dependencies and run the Python example:

```bash
python -m pip install -r requirements.txt
python projects/python-analytics/analyze_sales.py
python -m unittest discover -s tests -v
```

The GitHub Actions workflow repeats these checks on pushes and pull requests to `main`.

## Delivery playbooks

- [Portfolio skills and evidence map](docs/portfolio-skills-matrix.md)
- [Data governance and quality playbook](docs/data-governance-and-quality.md)
- [End-to-end analytics delivery playbook](docs/end-to-end-delivery-playbook.md)
- [Portfolio integrity and review notes](docs/portfolio-integrity-and-review.md)

## Data integrity and professional transparency

- Synthetic and illustrative data is labelled as such.
- No employer, customer, patient or production data is represented.
- Documentation, sample code, a reference design and a deployed product are different levels of evidence; this repository labels them separately.
- No professional experience, certification, business impact or production deployment is claimed by virtue of these portfolio exercises.
- Native BI project files are not claimed where they are not present.
- Currency, timezone, KPI definitions and source assumptions must be agreed before real-world use.

## Contact

GitHub: [github.com/budidha432-web](https://github.com/budidha432-web)

---
*MetricHarbor is the portfolio project name. The repository demonstrates sample work and learning artefacts; it is not a claim of commercial client delivery.*
