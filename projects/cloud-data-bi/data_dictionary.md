# Cloud Pipeline Data Dictionary

## Grain

- RAW: one row per source file row, identified by source file + source row number within a batch.
- CURATED: one current accepted record per transaction business key.
- If the source is actually transaction-line grain, use a composite business key such as transaction_id + line_id instead.

| Field | Meaning | Type | Rule |
|---|---|---|---|
| transaction_id | Transaction business key | VARCHAR | Mandatory, unique in curated |
| transaction_date | Business event date | DATE | Mandatory valid date |
| customer_id | Customer reference | VARCHAR | Nullable only if source contract allows |
| product_id | Product reference | VARCHAR | Nullable only if source contract allows |
| region | Sales region | VARCHAR | Uppercase standardized value |
| quantity | Units sold | NUMBER | Greater than zero |
| unit_price | Price per unit | NUMBER(18,2) | Zero or greater |
| discount_pct | Discount fraction | NUMBER(9,4) | 0 through 1 |
| net_sales | Discounted transaction amount | NUMBER(18,2) | quantity × unit_price × (1 − discount_pct) |
| source_file | Originating staged file key | VARCHAR | Required lineage; canonical file path |
| source_row_number | Row position within source file | NUMBER | Required lineage and deterministic tie-breaker |
| batch_id | Pipeline run identifier | VARCHAR | Mandatory audit key |
| loaded_at | Warehouse ingestion time | TIMESTAMP_NTZ | Captured during RAW load |
| source_updated_at | Source update timestamp | TIMESTAMP_NTZ | Preferred latest-record ordering field |
| source_loaded_at | Load timestamp of selected source row | TIMESTAMP_NTZ | Stored in curated for replay/version comparison |

## Open design decisions

Confirm timezone, currency, tax treatment, returns/refunds, transaction grain, late-arriving updates, hard deletes and source-system precedence with business owners before production use. The SQL uses source timestamp, load time, file key and source row number as a technical ordering rule; replace it with an authoritative source sequence/version when one exists.
