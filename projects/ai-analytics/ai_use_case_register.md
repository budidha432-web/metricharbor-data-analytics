# AI Analytics | Use Case Register

| Use case | Input | AI-assisted output | Human control | Risk |
|---|---|---|---|---|
| SQL drafting | Approved schema and question | Draft query | Analyst tests results and query plan | Incorrect joins/calculations |
| Data documentation | Approved metadata | Draft dictionary and lineage notes | Data owner validates meaning | Invented definitions |
| Anomaly triage | Aggregated KPI time series | Candidate unusual periods | Analyst investigates source and context | False positives |
| Dashboard narrative | Validated aggregates | Draft trend summary | Analyst checks period, filters and causality | Misleading summary |
| Test generation | Requirements and schema | Draft test cases | QA/business owner approves coverage | Missing edge cases |

## Minimum evaluation set
- Known-answer examples with expected results.
- Null, duplicate, outlier and boundary conditions.
- Prompt injection and untrusted source-content handling.
- Repeatability and traceability to source rows/metrics.
- Human review and override record.

Never send confidential or personal data to an unapproved AI service. Generated code is a draft until reviewed, tested and approved.
