-- Batch-level reconciliation
SELECT batch_id, COUNT(*) AS target_rows,
       COUNT(DISTINCT transaction_id) AS distinct_transactions
FROM curated_transactions
WHERE batch_id = :batch_id GROUP BY batch_id;

-- Duplicate business keys
SELECT transaction_id, COUNT(*) AS row_count
FROM raw_transactions GROUP BY transaction_id HAVING COUNT(*) > 1;

-- Null key checks
SELECT COUNT_IF(transaction_id IS NULL) AS null_transaction_ids,
       COUNT_IF(transaction_date IS NULL) AS null_transaction_dates
FROM raw_transactions WHERE batch_id = :batch_id;