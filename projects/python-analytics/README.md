# Python for Analytics | Reproducible Data Workflows

## Scope
Python and pandas can support profiling, cleaning, exploratory analysis, reconciliation and repeatable reporting. This portfolio section is a learning/demo scope unless runnable notebooks or scripts are added.

## Workflow
1. Read source files with explicit dtypes and date parsing.
2. Inspect shape, schema, nulls, uniqueness and distributions.
3. Standardize strings, dates and numeric fields.
4. Flag invalid records; do not silently discard them.
5. Deduplicate with a documented business key and tie-breaker.
6. Calculate metrics and compare against independent SQL totals.
7. Export clean outputs and a quality summary.

## Example
```python
import pandas as pd

df = pd.read_csv("sample_transactions.csv")
df["transaction_date"] = pd.to_datetime(df["transaction_date"], errors="coerce")
df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
df["discount_pct"] = pd.to_numeric(df["discount_pct"], errors="coerce")

valid = (
    df["transaction_id"].notna()
    & df["transaction_date"].notna()
    & df["quantity"].gt(0)
    & df["unit_price"].ge(0)
    & df["discount_pct"].between(0, 1)
)
accepted = df.loc[valid].copy()
accepted["net_sales"] = (
    accepted["quantity"] * accepted["unit_price"]
    * (1 - accepted["discount_pct"])
).round(2)
rejected = df.loc[~valid].copy()
```

## Responsible practice
Keep credentials out of notebooks, avoid personal/sensitive data, pin dependencies for reproducibility and record assumptions and data lineage.
