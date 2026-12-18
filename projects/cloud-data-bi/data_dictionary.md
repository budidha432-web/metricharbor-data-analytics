# Cloud Pipeline Data Dictionary

## Grain
One row per source transaction in the raw layer; one current accepted record per transaction business key in the curated fact. If the source is actually transaction-line grain, use a composite key such as transaction_id + line_id instead.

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
| source_file | Originating file | VARCHAR | Lineage |
| batch_id | Pipeline run identifier | VARCHAR | Mandatory audit key |
| loaded_at | Warehouse ingestion time | TIMESTAMP | System-generated |
| source_updated_at | Source update timestamp | TIMESTAMP | Used for deterministic latest-record selection |

## Open design decisions
Confirm timezone, currency, tax treatment, returns/refunds, transaction grain, late-arriving updates, hard deletes and source-system precedence with business owners before production use.
