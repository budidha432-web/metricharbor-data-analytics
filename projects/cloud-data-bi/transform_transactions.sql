-- MetricHarbor | Type standardization and deterministic deduplication
-- Assumes RAW.RAW_TRANSACTIONS has been loaded for the selected batch.
SET run_batch_id = '<BATCH_ID>';

CREATE OR REPLACE TEMP TABLE TXN_TYPED AS
SELECT
  NULLIF(TRIM(transaction_id), '') AS transaction_id,
  TRY_TO_DATE(transaction_date) AS transaction_date,
  NULLIF(TRIM(customer_id), '') AS customer_id,
  NULLIF(TRIM(product_id), '') AS product_id,
  UPPER(TRIM(region)) AS region,
  TRY_TO_NUMBER(quantity) AS quantity,
  TRY_TO_DECIMAL(unit_price, 18, 2) AS unit_price,
  TRY_TO_DECIMAL(discount_pct, 9, 4) AS discount_pct,
  TRY_TO_TIMESTAMP_NTZ(source_updated_at) AS source_updated_at,
  source_file, batch_id, loaded_at
FROM METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS
WHERE batch_id = $run_batch_id;

-- Rejected records are retained for diagnosis; adapt reason rules to the source contract.
INSERT INTO METRICHARBOR_DEMO.STAGING.REJECTED_TRANSACTIONS
  (transaction_id, batch_id, source_file, reject_reason)
SELECT transaction_id, batch_id, source_file,
  CASE
    WHEN transaction_id IS NULL THEN 'MISSING_TRANSACTION_ID'
    WHEN transaction_date IS NULL THEN 'INVALID_TRANSACTION_DATE'
    WHEN quantity IS NULL OR quantity <= 0 THEN 'INVALID_QUANTITY'
    WHEN unit_price IS NULL OR unit_price < 0 THEN 'INVALID_UNIT_PRICE'
    WHEN discount_pct IS NULL OR discount_pct < 0 OR discount_pct > 1 THEN 'INVALID_DISCOUNT_PCT'
    ELSE 'OTHER_VALIDATION_FAILURE'
  END
FROM TXN_TYPED
WHERE transaction_id IS NULL OR transaction_date IS NULL
   OR quantity IS NULL OR quantity <= 0
   OR unit_price IS NULL OR unit_price < 0
   OR discount_pct IS NULL OR discount_pct < 0 OR discount_pct > 1;

CREATE OR REPLACE TEMP TABLE TXN_VALID AS
SELECT * FROM TXN_TYPED
WHERE transaction_id IS NOT NULL AND transaction_date IS NOT NULL
  AND quantity > 0 AND unit_price >= 0
  AND discount_pct BETWEEN 0 AND 1
QUALIFY ROW_NUMBER() OVER (
  PARTITION BY transaction_id
  ORDER BY source_updated_at DESC NULLS LAST, loaded_at DESC
) = 1;

CREATE TABLE IF NOT EXISTS METRICHARBOR_DEMO.CURATED.FACT_TRANSACTIONS (
  transaction_id VARCHAR, transaction_date DATE, customer_id VARCHAR,
  product_id VARCHAR, region VARCHAR, quantity NUMBER,
  unit_price NUMBER(18,2), discount_pct NUMBER(9,4),
  net_sales NUMBER(18,2), source_file VARCHAR, batch_id VARCHAR,
  source_updated_at TIMESTAMP_NTZ, curated_at TIMESTAMP_NTZ
);

MERGE INTO METRICHARBOR_DEMO.CURATED.FACT_TRANSACTIONS t
USING (
  SELECT transaction_id, transaction_date, customer_id, product_id, region,
         quantity, unit_price, discount_pct,
         ROUND(quantity * unit_price * (1 - discount_pct), 2) AS net_sales,
         source_file, batch_id, source_updated_at
  FROM TXN_VALID
) s
ON t.transaction_id = s.transaction_id
WHEN MATCHED AND (
  s.source_updated_at > t.source_updated_at
  OR (t.source_updated_at IS NULL AND s.source_updated_at IS NOT NULL)
) THEN UPDATE SET
  transaction_date=s.transaction_date, customer_id=s.customer_id,
  product_id=s.product_id, region=s.region, quantity=s.quantity,
  unit_price=s.unit_price, discount_pct=s.discount_pct,
  net_sales=s.net_sales, source_file=s.source_file, batch_id=s.batch_id,
  source_updated_at=s.source_updated_at, curated_at=CURRENT_TIMESTAMP()
WHEN NOT MATCHED THEN INSERT (
  transaction_id, transaction_date, customer_id, product_id, region,
  quantity, unit_price, discount_pct, net_sales, source_file, batch_id,
  source_updated_at, curated_at
) VALUES (
  s.transaction_id, s.transaction_date, s.customer_id, s.product_id, s.region,
  s.quantity, s.unit_price, s.discount_pct, s.net_sales, s.source_file, s.batch_id,
  s.source_updated_at, CURRENT_TIMESTAMP()
);
