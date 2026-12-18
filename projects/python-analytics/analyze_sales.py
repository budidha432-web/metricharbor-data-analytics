"""MetricHarbor synthetic sales analysis example.

Run from this folder with:
    python analyze_sales.py ../sales-performance/sample_sales.csv

Requires pandas. Input is synthetic portfolio data.
"""
from pathlib import Path
import sys
import pandas as pd


def main() -> None:
    default_path = Path(__file__).resolve().parents[1] / "sales-performance" / "sample_sales.csv"
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else default_path
    if not source.exists():
        raise SystemExit(f"Input file not found: {source}")

    df = pd.read_csv(source)
    required = {"order_id", "order_date", "quantity", "unit_price"}
    missing = required.difference(df.columns)
    if missing:
        raise SystemExit(f"Missing required columns: {sorted(missing)}")

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for col in ("quantity", "unit_price"):
        df[col] = pd.to_numeric(df[col], errors="coerce")

    print("Rows:", len(df))
    print("Missing values by column:")
    print(df.isna().sum().to_string())

    duplicate_rows = int(df.duplicated().sum())
    duplicate_order_ids = int(df["order_id"].duplicated().sum())
    print(f"Exact duplicate rows: {duplicate_rows}")
    print(f"Repeated order IDs (may be valid line items): {duplicate_order_ids}")

    valid = (
        df["order_id"].notna()
        & df["order_date"].notna()
        & df["quantity"].gt(0)
        & df["unit_price"].ge(0)
    )
    clean = df.loc[valid].copy()
    clean["gross_sales"] = clean["quantity"] * clean["unit_price"]
    print("\nMonthly gross sales:")
    print(
        clean.assign(month=clean["order_date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)["gross_sales"].sum()
        .to_string(index=False)
    )
    print(f"Accepted rows: {len(clean)}; rejected rows: {len(df) - len(clean)}")


if __name__ == "__main__":
    main()
