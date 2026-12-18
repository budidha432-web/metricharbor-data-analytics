-- MetricHarbor | batch quality and reconciliation checks
-- Replace <BATCH_ID> with the batch under investigation.

-- 1. Raw population and distinct business keys
SELECT batch_id, COUNT(*) AS raw_rows,
       COUNT(DISTINCT transaction_id) AS distinct_transaction_ids,
       COUNT_IF(source_file IS NULL OR source_row_number IS NULL) AS missing_lineage
FROM METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS
WHERE batch_id = '<BATCH_ID>' GROUP BY batch_id;

-- 2. Duplicate business keys in raw input
SELECT transaction_id, COUNT(*) AS row_count
FROM METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS
WHERE batch_id = '<BATCH_ID>'
GROUP BY transaction_id HAVING COUNT(*) > 1;

-- 3. Mandatory keys, date parsing and numeric range checks
SELECT
 COUNT_IF(NULLIF(TRIM(transaction_id),'') IS NULL) AS missing_ids,
 COUNT_IF(TRY_TO_DATE(transaction_date) IS NULL) AS invalid_dates,
 COUNT_IF(TRY_TO_NUMBER(quantity) IS NULL OR TRY_TO_NUMBER(quantity)<=0) AS invalid_qty,
 COUNT_IF(TRY_TO_DECIMAL(unit_price,18,2) IS NULL OR TRY_TO_DECIMAL(unit_price,18,2)<0) AS invalid_price,
 COUNT_IF(TRY_TO_DECIMAL(discount_pct,9,4) NOT BETWEEN 0 AND 1
          OR TRY_TO_DECIMAL(discount_pct,9,4) IS NULL) AS invalid_discount,
 COUNT_IF(source_file IS NULL OR source_row_number IS NULL) AS missing_lineage
FROM METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS
WHERE batch_id = '<BATCH_ID>';

-- 4. Curated batch count and sales control total
SELECT batch_id, COUNT(*) AS curated_rows,
       COUNT(DISTINCT transaction_id) AS unique_transactions,
       SUM(net_sales) AS net_sales
FROM METRICHARBOR_DEMO.CURATED.FACT_TRANSACTIONS
WHERE batch_id = '<BATCH_ID>' GROUP BY batch_id;

-- 5. Duplicate guard in curated target (expected: zero rows)
SELECT transaction_id, COUNT(*) AS row_count
FROM METRICHARBOR_DEMO.CURATED.FACT_TRANSACTIONS
GROUP BY transaction_id HAVING COUNT(*) > 1;

-- Reconciliation: raw = accepted + rejected + documented duplicate/exclusion counts.
-- Persist exact batch audit updates in the orchestration layer.
