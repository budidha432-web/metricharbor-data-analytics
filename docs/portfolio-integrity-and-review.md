# Portfolio Integrity & Technical Review Notes

## Purpose

This repository is a public portfolio of synthetic analytics exercises and design artefacts. Its purpose is to show reasoning, reproducible code and awareness of data delivery controls without implying work that was not performed.

## Evidence boundaries

| Area | What is present | What is not claimed |
|---|---|---|
| Sales analytics | Synthetic sales and target CSVs, SQL, DAX, Tableau/Power BI build guides, Python analysis and a browser dashboard demo | Real customer data, market performance, business impact, native PBIX or Tableau workbook |
| Python | Runnable pandas script and unit tests | Production ETL service or deployed application |
| Snowflake | Reference DDL, transformations, quality checks and runbook | Execution in a live Snowflake account or production readiness |
| AWS S3 | Architecture and configuration guidance | Deployed buckets, IAM roles, storage integrations or orchestration |
| Business analysis | Example requirements, mapping and UAT documentation | Signed-off requirements from a real client |
| Domain briefs | KPI definitions and modelling considerations | Fully built dashboards or validated operational outcomes |

## Reproducible Python checks

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python projects/python-analytics/analyze_sales.py
```

The tests check sample totals, monthly and regional reconciliation, duplicate-key handling, invalid input handling and target-grain uniqueness. GitHub Actions is configured to run the same checks on pushes and pull requests to `main`.

## Metric definitions that must remain explicit

- Sales source grain is one row per order line.
- Target grain is one row per month + region.
- Returned lines contribute zero net sales and gross profit in the sales demonstration.
- Active orders count distinct order IDs with at least one non-returned line.
- Target comparisons aggregate actual sales to month + region before joining targets.
- Currency is unspecified in the synthetic source data; do not label sample units as INR or another currency.
- Product-level filtering must not compare a product subset of sales to the full regional target.

## Platform validation still required before real-world reuse

- Execute Snowflake SQL in a sandbox and validate object names, grants, source metadata and SQL behavior against the target account.
- Build and reconcile the native Power BI report using the included DAX and model guide.
- Build and reconcile the Tableau workbook using the included calculation guide.
- Agree source grain, key, timezone, currency, returns, tax, late-arriving update and target-allocation rules with business owners.
- Review security, privacy, secrets, retention, access controls and deployment process before any real data is used.

## Professional representation

This repository demonstrates sample work and learning artefacts. Do not represent its synthetic scenarios as client delivery, employment experience, certifications, production deployments or quantified business outcomes.
