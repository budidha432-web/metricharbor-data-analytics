# Cloud Data Engineering & Warehouse Pipeline

## Executive summary

Reference design for ingesting transaction CSV files from Amazon S3 into Snowflake, validating, transforming and publishing curated BI data. The sample data is synthetic. No live AWS or Snowflake deployment is claimed.

## Business requirements

- Preserve immutable source files and batch/file/row lineage.
- Load source-shaped data into RAW without losing original values.
- Validate keys, dates, numeric ranges, duplicates and schema drift.
- Route invalid rows to quarantine with reason codes.
- Standardize and deduplicate with an explicit, reviewable ordering rule.
- MERGE accepted records into curated tables idempotently.
- Reconcile source, accepted, rejected and target counts and control totals.
- Publish only after quality gates pass.

## Reference architecture

```mermaid
flowchart LR
 A[Transaction CSV] --> B[S3 landing]
 B --> C[Snowflake stage]
 C --> D[RAW load with file and row metadata]
 D --> E[Quality checks]
 E -->|valid| F[Standardize and deduplicate]
 E -->|invalid| G[Quarantine]
 F --> H[Curated facts]
 H --> I[Power BI / Tableau]
 D --> J[Batch audit and reconciliation]
 E --> J
 H --> J
```

## Layer design

| Layer | Responsibility | Controls |
|---|---|---|
| S3 landing | Immutable received files | naming, encryption, access, retention |
| RAW | Source-shaped rows | batch ID, file, file row number, loaded timestamp |
| STAGING | Standardize and apply rules | null, format, range, duplicate checks |
| CURATED | Trusted facts/dimensions | business keys, version ordering, referential integrity |
| MART | BI-ready metrics | KPI contract, reconciliation |

## Deliverables

- [Warehouse setup SQL](warehouse_setup.sql)
- [S3 stage-to-RAW load example](load_raw_transactions.sql)
- [Transformation and MERGE SQL](transform_transactions.sql)
- [Pipeline quality checks](pipeline_checks.sql)
- [Source-to-target mapping](source_to_target_mapping.csv)
- [Synthetic sample input](sample_transactions.csv)
- [Data dictionary](data_dictionary.md)
- [Operations runbook](operations_runbook.md)

## Operational workflow

1. Assign a batch ID and validate file arrival, naming, size and header.
2. Load to RAW and capture S3 file name, source row number, batch ID and COPY results.
3. Run quality checks and quarantine invalid rows with reason codes.
4. Deduplicate by source update timestamp, load timestamp and stable file/row metadata. Confirm the ordering rule with the source owner.
5. MERGE accepted rows to curated tables using the business key and source-version ordering.
6. Reconcile counts and financial control totals.
7. Publish only after quality gates pass; record audit status.

## Failure handling

Triage missing files, IAM/storage integration errors, COPY failures, schema drift, duplicates, late updates, transformation errors, warehouse pressure and reconciliation mismatch using the [operations runbook](operations_runbook.md).

## Security and governance

Use least-privilege IAM/storage integrations, encrypted storage, role-based Snowflake access, masking where needed, audit logs and approved retention. Never store credentials in Git.

## Acceptance criteria

Every source row is traceable; replays do not create duplicate curated keys; invalid rows are measurable; accepted + rejected + documented exclusions reconcile to source; KPI totals reconcile to curated detail; failed batches cannot silently publish partial data.

## Implementation boundaries and validation

This is a portfolio reference implementation with SQL and synthetic data. SQL has not been executed against a live Snowflake account here. Before real use, validate Snowflake syntax and grants in a sandbox, confirm the stage metadata fields and COPY behavior, test duplicate/replay scenarios, and agree source-version precedence with the business owner. A live implementation also requires approved AWS/Snowflake configuration, orchestration, monitoring, CI/CD, secrets management and security review.
