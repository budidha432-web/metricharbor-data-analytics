# Data Governance, Quality & Reconciliation Playbook

## Governance foundations
- Data owner approves business meaning; technical owner manages implementation.
- Maintain a source inventory, data dictionary, lineage and classification.
- Apply least privilege, approved retention and access reviews.
- Define handling for personal, confidential and regulated data before ingestion.
- Version business rules and KPI definitions with effective dates.

## Data quality dimensions
| Dimension | Example control |
|---|---|
| Completeness | Mandatory transaction ID/date not null |
| Uniqueness | One curated row per agreed business key |
| Validity | Date parses; quantity > 0; discount within allowed range |
| Consistency | Region and currency values follow approved reference lists |
| Accuracy | Sample records agree with source evidence |
| Timeliness | Batch arrives and publishes within agreed SLA |
| Integrity | Fact foreign keys resolve to dimensions |

## Reconciliation framework
Track counts and, where relevant, monetary totals at each boundary:
1. Source file rows
2. Warehouse raw rows
3. Accepted rows
4. Rejected rows
5. Duplicate/excluded rows
6. Curated rows
7. BI semantic model totals

Do not assume raw count must equal curated count: document all exclusions, duplicates and rejected records. Reconcile using the same grain, date range, currency, status filters and timezone.

## Defect management
Record defect ID, batch, source, affected metric, severity, evidence, root cause, owner, fix, retest and prevention. Distinguish source defect, pipeline defect, metric-definition issue and visualization issue.

## Release gate
No publish until mandatory quality tests pass, reconciliation differences are explained, security is approved, refresh metadata is visible and business owners accept KPI definitions.
