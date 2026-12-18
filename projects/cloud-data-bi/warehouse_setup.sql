-- MetricHarbor | Snowflake reference setup
-- Execute only in a sandbox account after reviewing roles and naming standards.
CREATE DATABASE IF NOT EXISTS METRICHARBOR_DEMO;
CREATE SCHEMA IF NOT EXISTS METRICHARBOR_DEMO.RAW;
CREATE SCHEMA IF NOT EXISTS METRICHARBOR_DEMO.STAGING;
CREATE SCHEMA IF NOT EXISTS METRICHARBOR_DEMO.CURATED;
CREATE SCHEMA IF NOT EXISTS METRICHARBOR_DEMO.AUDIT;

CREATE OR REPLACE FILE FORMAT METRICHARBOR_DEMO.RAW.TRANSACTION_CSV
  TYPE = CSV SKIP_HEADER = 1 FIELD_OPTIONALLY_ENCLOSED_BY = '"'
  EMPTY_FIELD_AS_NULL = TRUE NULL_IF = ('NULL', 'null');

-- Configure the storage integration and stage with an administrator.
-- Do not embed AWS access keys in a stage definition or repository.
-- CREATE STAGE METRICHARBOR_DEMO.RAW.S3_TRANSACTION_STAGE
--   URL='s3://<approved-bucket>/<approved-prefix>/'
--   STORAGE_INTEGRATION=<approved_storage_integration>
--   FILE_FORMAT=METRICHARBOR_DEMO.RAW.TRANSACTION_CSV;

CREATE TABLE IF NOT EXISTS METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS (
  transaction_id VARCHAR, transaction_date VARCHAR, customer_id VARCHAR,
  product_id VARCHAR, region VARCHAR, quantity VARCHAR, unit_price VARCHAR,
  discount_pct VARCHAR, source_updated_at VARCHAR,
  source_file VARCHAR, source_row_number NUMBER, batch_id VARCHAR,
  loaded_at TIMESTAMP_NTZ
);

ALTER TABLE METRICHARBOR_DEMO.RAW.RAW_TRANSACTIONS ADD COLUMN IF NOT EXISTS source_row_number NUMBER;

CREATE TABLE IF NOT EXISTS METRICHARBOR_DEMO.AUDIT.BATCH_AUDIT (
  batch_id VARCHAR, source_file VARCHAR, started_at TIMESTAMP_NTZ,
  completed_at TIMESTAMP_NTZ, source_rows NUMBER, accepted_rows NUMBER,
  rejected_rows NUMBER, status VARCHAR, error_message VARCHAR
);

CREATE TABLE IF NOT EXISTS METRICHARBOR_DEMO.STAGING.REJECTED_TRANSACTIONS (
  transaction_id VARCHAR, batch_id VARCHAR, source_file VARCHAR,
  source_row_number NUMBER, reject_reason VARCHAR,
  rejected_at TIMESTAMP_NTZ DEFAULT CURRENT_TIMESTAMP()
);

-- Safe additive migration for a pre-existing quarantine table.
ALTER TABLE METRICHARBOR_DEMO.STAGING.REJECTED_TRANSACTIONS
  ADD COLUMN IF NOT EXISTS source_row_number NUMBER;
