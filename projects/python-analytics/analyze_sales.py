"""Reproducible sales analysis for the MetricHarbor synthetic portfolio dataset.

Run from the repository root:
    python projects/python-analytics/analyze_sales.py

Optional paths:
    python projects/python-analytics/analyze_sales.py path/to/sales.csv --targets path/to/targets.csv

Requires pandas. All included data is synthetic.
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import pandas as pd

REQUIRED_SALES_COLUMNS = {
    "order_line_id", "order_id", "order_date", "region", "product_category",
    "product_name", "quantity", "unit_price", "unit_cost", "discount_amount",
    "is_returned",
}
REQUIRED_TARGET_COLUMNS = {"target_month", "region", "sales_target"}
TRUE_VALUES = {"true", "1", "yes", "y"}
FALSE_VALUES = {"false", "0", "no", "n"}


def _parse_boolean(series: pd.Series) -> pd.Series:
    normalized = series.astype("string").str.strip().str.lower()
    mapping = {value: True for value in TRUE_VALUES}
    mapping.update({value: False for value in FALSE_VALUES})
    return normalized.map(mapping).astype("boolean")


def load_sales(path: str | Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return accepted rows with metrics and all source rows with reject reasons."""
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"Sales input file not found: {source}")

    raw = pd.read_csv(source, dtype={"order_line_id": "string", "order_id": "string"})
    missing = REQUIRED_SALES_COLUMNS.difference(raw.columns)
    if missing:
        raise ValueError(f"Sales file is missing required columns: {sorted(missing)}")

    df = raw.copy()
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    for column in ("quantity", "unit_price", "unit_cost", "discount_amount"):
        df[column] = pd.to_numeric(df[column], errors="coerce")
    df["is_returned"] = _parse_boolean(df["is_returned"])

    gross_sales = df["quantity"] * df["unit_price"]
    df["reject_reason"] = ""
    checks = [
        (df["order_line_id"].isna() | df["order_line_id"].str.strip().eq(""), "MISSING_ORDER_LINE_ID"),
        (df["order_id"].isna() | df["order_id"].str.strip().eq(""), "MISSING_ORDER_ID"),
        (df["region"].isna() | df["region"].astype("string").str.strip().eq(""), "MISSING_REGION"),
        (df["order_date"].isna(), "INVALID_ORDER_DATE"),
        (df["quantity"].isna() | df["quantity"].le(0), "INVALID_QUANTITY"),
        (df["unit_price"].isna() | df["unit_price"].lt(0), "INVALID_UNIT_PRICE"),
        (df["unit_cost"].isna() | df["unit_cost"].lt(0), "INVALID_UNIT_COST"),
        (df["discount_amount"].isna() | df["discount_amount"].lt(0), "INVALID_DISCOUNT"),
        (df["discount_amount"].gt(gross_sales), "DISCOUNT_EXCEEDS_GROSS_SALES"),
        (df["is_returned"].isna(), "INVALID_RETURN_FLAG"),
    ]
    for mask, reason in checks:
        df.loc[mask & df["reject_reason"].eq(""), "reject_reason"] = reason

    duplicate_key = df["order_line_id"].notna() & df["order_line_id"].duplicated(keep=False)
    df.loc[duplicate_key & df["reject_reason"].eq(""), "reject_reason"] = "DUPLICATE_ORDER_LINE_ID"

    accepted = df.loc[df["reject_reason"].eq("")].copy()
    is_returned = accepted["is_returned"].astype(bool)
    accepted["gross_sales"] = accepted["quantity"] * accepted["unit_price"]
    accepted["net_sales"] = (
        accepted["gross_sales"] - accepted["discount_amount"]
    ).where(~is_returned, 0)
    accepted["gross_profit"] = (
        accepted["quantity"] * (accepted["unit_price"] - accepted["unit_cost"])
        - accepted["discount_amount"]
    ).where(~is_returned, 0)
    return accepted, df


def load_targets(path: str | Path) -> pd.DataFrame:
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"Targets input file not found: {source}")
    targets = pd.read_csv(source)
    missing = REQUIRED_TARGET_COLUMNS.difference(targets.columns)
    if missing:
        raise ValueError(f"Targets file is missing required columns: {sorted(missing)}")

    targets = targets.copy()
    targets["target_month"] = pd.to_datetime(targets["target_month"], errors="coerce")
    targets["region"] = targets["region"].astype("string").str.strip()
    targets["sales_target"] = pd.to_numeric(targets["sales_target"], errors="coerce")
    if targets[["target_month", "region", "sales_target"]].isna().any().any():
        raise ValueError("Targets contain a missing or invalid month, region or target.")
    if targets["sales_target"].lt(0).any():
        raise ValueError("Sales targets cannot be negative.")
    targets["sales_month"] = targets["target_month"].dt.to_period("M").dt.to_timestamp()
    if targets.duplicated(["sales_month", "region"]).any():
        raise ValueError("Targets must be unique at month + region grain.")
    return targets


def summarize(accepted: pd.DataFrame, targets: pd.DataFrame | None = None) -> dict[str, Any]:
    returned_lines = int(accepted["is_returned"].astype(bool).sum())
    total_sales = float(accepted["net_sales"].sum())
    total_profit = float(accepted["gross_profit"].sum())
    active_orders = int(
        accepted.loc[~accepted["is_returned"].astype(bool), "order_id"].nunique()
    )

    monthly = (
        accepted.assign(sales_month=accepted["order_date"].dt.to_period("M").dt.to_timestamp())
        .groupby("sales_month", as_index=False)
        .agg(net_sales=("net_sales", "sum"), gross_profit=("gross_profit", "sum"))
        .sort_values("sales_month")
    )
    regional = (
        accepted.groupby("region", as_index=False)
        .agg(net_sales=("net_sales", "sum"), gross_profit=("gross_profit", "sum"))
        .sort_values("region")
    )
    regional["gross_margin_pct"] = (
        regional["gross_profit"] / regional["net_sales"].where(regional["net_sales"].ne(0))
    )

    target_comparison = None
    if targets is not None:
        actuals = (
            accepted.assign(sales_month=accepted["order_date"].dt.to_period("M").dt.to_timestamp())
            .groupby(["sales_month", "region"], as_index=False)
            .agg(net_sales=("net_sales", "sum"))
        )
        target_comparison = actuals.merge(
            targets[["sales_month", "region", "sales_target"]],
            on=["sales_month", "region"],
            how="outer",
            validate="one_to_one",
            indicator=True,
        )
        target_comparison["variance_to_target"] = (
            target_comparison["net_sales"] - target_comparison["sales_target"]
        )
        target_comparison["target_attainment_pct"] = (
            target_comparison["net_sales"]
            / target_comparison["sales_target"].where(target_comparison["sales_target"].ne(0))
        )

    return {
        "accepted_rows": len(accepted),
        "returned_lines": returned_lines,
        "net_sales": total_sales,
        "gross_profit": total_profit,
        "gross_margin_pct": total_profit / total_sales if total_sales else None,
        "active_orders": active_orders,
        "average_order_value": total_sales / active_orders if active_orders else None,
        "monthly": monthly,
        "regional": regional,
        "target_comparison": target_comparison,
    }


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    parser = argparse.ArgumentParser(description="Analyze the synthetic MetricHarbor sales dataset.")
    parser.add_argument(
        "sales_path", nargs="?",
        default=repo_root / "projects/sales-performance/sample_sales.csv",
        help="Path to the sales CSV (defaults to the included synthetic sample).",
    )
    parser.add_argument(
        "--targets",
        default=repo_root / "projects/sales-performance/sales_targets.csv",
        help="Path to the monthly regional targets CSV.",
    )
    args = parser.parse_args()

    accepted, profiled = load_sales(args.sales_path)
    targets = load_targets(args.targets)
    results = summarize(accepted, targets)
    rejected = profiled.loc[profiled["reject_reason"].ne("")]

    print("METRICHARBOR | SYNTHETIC SALES ANALYSIS")
    print(f"Source rows: {len(profiled)}")
    print(f"Accepted rows: {len(accepted)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Returned lines (zeroed in sales/profit): {results['returned_lines']}")
    print(f"Active orders: {results['active_orders']}")
    print(f"Net sales: {results['net_sales']:,.2f}")
    print(f"Gross profit: {results['gross_profit']:,.2f}")
    if results["gross_margin_pct"] is not None:
        print(f"Gross margin: {results['gross_margin_pct']:.2%}")
    if results["average_order_value"] is not None:
        print(f"Average order value: {results['average_order_value']:,.2f}")

    print("\nMonthly performance:")
    print(results["monthly"].to_string(index=False, formatters={
        "net_sales": "{:,.2f}".format, "gross_profit": "{:,.2f}".format
    }))
    print("\nRegional performance:")
    print(results["regional"].to_string(index=False, formatters={
        "net_sales": "{:,.2f}".format, "gross_profit": "{:,.2f}".format,
        "gross_margin_pct": "{:.2%}".format
    }))
    print("\nActual vs target (month + region grain):")
    print(results["target_comparison"].to_string(index=False, formatters={
        "net_sales": lambda x: "" if pd.isna(x) else f"{x:,.2f}",
        "sales_target": lambda x: "" if pd.isna(x) else f"{x:,.2f}",
        "variance_to_target": lambda x: "" if pd.isna(x) else f"{x:,.2f}",
        "target_attainment_pct": lambda x: "" if pd.isna(x) else f"{x:.2%}",
    }))
    if not rejected.empty:
        print("\nRejected-row reasons:")
        print(rejected["reject_reason"].value_counts().to_string())


if __name__ == "__main__":
    main()
