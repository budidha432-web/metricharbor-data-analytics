# Cloud Data & BI Pipeline
**Scenario:** Transaction history lands in cloud object storage (such as S3), loads into a warehouse (such as Snowflake), is transformed and exposed to BI consumers.

## High-level flow
Source files → landing zone → schema/file validation → raw tables → standardized staging → business transformations → curated data marts → semantic model → Power BI/Tableau reports.

## Operational controls
File arrival and naming checks; schema drift validation; duplicate and late-arriving record handling; row-count/control-total reconciliation; batch audit table; retry and idempotent reprocessing; alerts, ownership and SLA tracking.

## Failure triage
1. Identify failed task and batch ID.
2. Check source arrival, permissions and file format.
3. Review orchestration and warehouse query errors.
4. Compare source and target row counts.
5. Inspect rejected records and transformation logic.
6. Reprocess safely after root-cause correction.
7. Record impact, resolution and prevention.

See [pipeline validation SQL](pipeline_checks.sql).