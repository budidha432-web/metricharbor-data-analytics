# SQL Analytics Practice | Foundations to Advanced Patterns

This learning and demonstration area covers SQL concepts used in analytics engineering and BI. Query examples should be run against synthetic or approved sandbox data.

## Coverage
- SELECT, filtering, sorting, CASE, NULL handling and data types.
- Aggregation, GROUP BY, HAVING and conditional aggregation.
- INNER/LEFT/RIGHT/FULL joins and join cardinality.
- Subqueries, CTEs, recursive CTE concepts.
- Window functions: ROW_NUMBER, RANK, LAG, LEAD and running totals.
- Date/time analysis, cohort logic and period comparisons.
- Deduplication, data profiling and reconciliation.
- Query plans, pruning, indexes/partitioning concepts by platform, and Snowflake warehouse/query-profile tuning.

## Common analytics patterns
```sql
-- Deduplicate: retain latest record per business key
SELECT *
FROM source_events
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY business_key
  ORDER BY updated_at DESC, ingested_at DESC
) = 1;

-- Running total
SELECT account_id, transaction_date, amount,
       SUM(amount) OVER (
         PARTITION BY account_id ORDER BY transaction_date
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_amount
FROM transactions;

-- Find join fanout before aggregating
SELECT order_id, COUNT(*) AS joined_rows
FROM order_lines l
JOIN product_dimension p ON l.product_id = p.product_id
GROUP BY order_id HAVING COUNT(*) > COUNT(DISTINCT l.line_id);
```

## Optimization checklist
Filter early where semantically valid, project only needed columns, inspect join cardinality, avoid functions on filter keys when they prevent pruning, avoid unnecessary DISTINCT, use appropriate warehouse sizing, inspect query profile and scan volume, and benchmark before/after on comparable workloads.
