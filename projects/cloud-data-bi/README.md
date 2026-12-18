# Cloud Data Engineering & Warehouse Pipeline

## Executive summary
Reference design for ingesting transaction files from Amazon S3 into Snowflake, validating, transforming and publishing curated BI data. Synthetic demonstration only; no live AWS/Snowflake deployment is claimed.

## Business requirements
- Preserve immutable source files and batch/file lineage.
- Load source-shaped data into RAW without losing original values.
- Validate keys, dates, numeric ranges, duplicates and schema drift.
- Route invalid rows to quarantine with reason codes.
- Standardize and deduplicate deterministically.
- MERGE accepted records into curated tables idempotently.
- Reconcile source, accepted, rejected and target counts and control totals.
- Publish only after quality gates pass.

## Reference architecture
```mermaid
flowchart LR
 A[Transaction CSV] --> B[S3 landing]
 B --> C[Snowflake stage]
 C --> D[RAW load]
 D --> E[Quality checks]
 E -->|valid| F[Standardize and deduplicate]
 E -->|invalid| G[Quarantine]
 F --> H[Curated facts and dimensions]
 H --> I[Power BI / Tableau]
 D --> J[Batch audit and reconciliation]
 E --> J
 H --> J
```

## Layer design
| Layer | Responsibility | Controls |
|---|---|---|
| S3 landing | Immutable received files | naming, encryption, access, retention |
| RAW | Source-shaped rows | batch ID, file, loaded timestamp |
| STAGING | Standardize and apply rules | null, format, range, duplicate checks |
| CURATED | Trusted facts/dimensions | keys, referential integrity |
| MART | BI-ready metrics | KPI contract, reconciliation |

## Deliverables
- [Warehouse setup SQL](warehouse_setup.sql)
- [Transformation and MERGE SQL](transform_transactions.sql)
- [Pipeline quality checks](pipeline_checks.sql)
- [Source-to-target mapping](source_to_target_mapping.csv)
- [Synthetic sample input](sample_transactions.csv)
- [Data dictionary](data_dictionary.md)
- [Operations runbook](operations_runbook.md)

## Operational workflow
1. Assign batch ID and validate file arrival, naming, size and header.
2. Load to RAW and capture file metadata and COPY results.
3. Run quality checks and quarantine invalid records.
4. Deduplicate by business key using source update timestamp and deterministic tie-breaker.
5. MERGE accepted rows to curated tables.
6. Reconcile counts and financial totals.
7. Publish only after quality gates pass; record audit status.

## Failure handling
Triage missing files, IAM/storage integration errors, COPY failures, schema drift, duplicates, late updates, transformation errors, warehouse pressure and reconciliation mismatch using the runbook.

## Security and governance
Use least-privilege IAM/storage integrations, encrypted storage, role-based Snowflake access, masking where needed, audit logs and approved retention. Never store credentials in Git.

## Acceptance criteria
Every file is traceable; replays do not duplicate curated keys; invalid rows are measurable; accepted + rejected + documented exclusions reconcile to source; KPI totals reconcile to curated detail; failed batches cannot silently publish partial data.

## Important implementation boundary
This is a portfolio reference implementation with SQL and synthetic data. A live implementation still requires approved AWS/Snowflake configuration, orchestration, monitoring, CI/CD, secrets management and security review.
