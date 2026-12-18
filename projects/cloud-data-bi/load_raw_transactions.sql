-- MetricHarbor | Load one S3 batch into the Snowflake RAW layer
-- Prerequisites:
--   1. Create the storage integration and stage using warehouse_setup.sql.
--   2. Replace the example batch identifier.
--   3. Confirm the source CSV column order matches sample_transactions.csv.
--   4. Run with an approved role in a sandbox account.
--
-- METADATA$FILENAME and METADATA$FILE_ROW_NUMBER preserve row-level lineage.
-- FORCE=FALSE uses Snowflake load metadata to avoid loading the same staged
-- file repeatedly; batch-level replay behavior must still be managed by the
-- orchestrator and verified through COPY_HISTORY and reconciliation.

SET run_batch_id = 'BATCH_2026_01_01_001';

COPY INTO METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS (
  transaction_id, transaction_date, customer_id, product_id, region,
  quantity, unit_price, discount_pct, source_updated_at,
  source_file, source_row_number, batch_id, loaded_at
)
FROM (
  SELECT
    $1::VARCHAR, $2::VARCHAR, $3::VARCHAR, $4::VARCHAR, $5::VARCHAR,
    $6::VARCHAR, $7::VARCHAR, $8::VARCHAR, $9::VARCHAR,
    METADATA$FILENAME, METADATA$FILE_ROW_NUMBER, $run_batch_id,
    CURRENT_TIMESTAMP()::TIMESTAMP_NTZ
  FROM @METRICHARBOR_DEMO.RAW.S3_TRANSACTION_STAGE
)
FILE_FORMAT = (FORMAT_NAME = METRICHARBOR_DEMO.RAW.TRANSACTION_CSV)
ON_ERROR = 'ABORT_STATEMENT'
FORCE = FALSE;
