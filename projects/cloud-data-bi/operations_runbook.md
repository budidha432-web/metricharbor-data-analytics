# Pipeline Operations & Troubleshooting Runbook

## Incident response sequence
1. Confirm the impacted pipeline, environment, batch ID, source file and business impact.
2. Check orchestration history and identify the first failed task—not just the final downstream failure.
3. Inspect S3 object existence, key/prefix, arrival time, file size, encryption and access policy.
4. Review Snowflake COPY history and load errors.
5. Check schema/header drift, type conversion failures, null business keys and duplicate keys.
6. Compare source, raw, accepted, rejected and curated counts plus financial control totals.
7. Correct the root cause, preserve evidence, and rerun only the safe/idempotent scope.
8. Verify downstream metrics and communicate recovery and any data gap.

## Diagnostic matrix
| Symptom | Likely causes | Checks | Safe response |
|---|---|---|---|
| File not found | Wrong prefix, late delivery, upstream delay | S3 object key, event, manifest | Confirm source delivery; do not load a different file |
| Access denied | IAM or storage integration policy | Role, trust policy, integration grants | Escalate to cloud/security owner; never paste credentials |
| COPY errors | Header drift, malformed CSV, invalid encoding | COPY validation and load error details | Quarantine file; agree schema change |
| Row count mismatch | Filtering, duplicate handling, partial file | Batch counts at every layer | Reconcile exclusions and rejected records |
| Duplicate business keys | Replayed file, multiple updates | Key counts and update timestamps | Apply deterministic dedupe and idempotent MERGE |
| Null/invalid values | Source defects or conversion issues | TRY_TO_* results and reject reasons | Retain rejected rows; request source correction |
| Slow transformation | Large scan, poor pruning, skew, oversized joins | Query profile, bytes scanned, join cardinality | Filter early, reduce columns, optimize model/warehouse |
| Dashboard mismatch | Different metric definition, stale refresh | Semantic model, refresh time, reconciliation | Align KPI contract and refresh only after checks pass |

## Snowflake diagnostics
```sql
-- Recent loads (adjust database/schema and privileges)
SELECT *
FROM TABLE(INFORMATION_SCHEMA.COPY_HISTORY(
  TABLE_NAME=>'RAW_TRANSACTIONS',
  START_TIME=>DATEADD('hour', -24, CURRENT_TIMESTAMP())
))
ORDER BY LAST_LOAD_TIME DESC;

-- Inspect failed queries in the current session/account history
SELECT query_id, execution_status, error_code, error_message, start_time
FROM TABLE(INFORMATION_SCHEMA.QUERY_HISTORY(
  END_TIME_RANGE_START=>DATEADD('hour', -24, CURRENT_TIMESTAMP())
))
WHERE execution_status = 'FAIL'
ORDER BY start_time DESC;

-- Check duplicate keys in the current batch
SELECT transaction_id, COUNT(*) AS row_count
FROM METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS
WHERE batch_id = '<BATCH_ID>'
GROUP BY transaction_id HAVING COUNT(*) > 1;
```

## Rerun safety
- Never blindly truncate production tables.
- Confirm whether the failed step is safe to replay.
- Use immutable source files, capture METADATA$FILENAME and METADATA$FILE_ROW_NUMBER, and assign unique batch IDs.
- Prefer MERGE/upsert keyed by a stable business key.
- Record retry attempt and operator/change reference in audit history.
- Reconcile after replay before marking the incident resolved.

## Incident communication template
**Impact:** affected reports, business teams and time window.  
**Detection:** alert or user report and first observed failure.  
**Cause:** confirmed root cause; label unknowns as under investigation.  
**Recovery:** corrective action, rerun scope and validation evidence.  
**Prevention:** monitoring, contract or test change and owner.
