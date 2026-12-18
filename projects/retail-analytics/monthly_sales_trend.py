"""Monthly retail sales trend analysis using a separate synthetic 6-month sample."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent

def analyze(path=None):
    path = path or BASE / "sample_retail_sales_trend.csv"
    df = pd.read_csv(path)
    required = {"transaction_id", "order_date", "quantity", "unit_price",
                "unit_cost", "discount_amount", "is_returned", "category"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.transaction_id.isna().any() or df.transaction_id.duplicated().any():
        raise ValueError("transaction_id must be populated and unique")
    df["order_date"] = pd.to_datetime(df.order_date, errors="raise")
    for col in ["quantity", "unit_price", "unit_cost", "discount_amount", "is_returned"]:
        df[col] = pd.to_numeric(df[col], errors="raise")
    if not df.is_returned.isin([0, 1]).all():
        raise ValueError("is_returned must be 0 or 1")
    active = df.is_returned.eq(0)
    df["net_sales"] = (df.quantity * df.unit_price - df.discount_amount).where(active, 0)
    df["gross_profit"] = (df.quantity * (df.unit_price - df.unit_cost) - df.discount_amount).where(active, 0)
    df["sales_month"] = df.order_date.dt.to_period("M").astype(str)
    monthly = df.groupby("sales_month", as_index=False).agg(
        net_sales=("net_sales", "sum"),
        gross_profit=("gross_profit", "sum"),
        transaction_lines=("transaction_id", "count"),
    )
    monthly["gross_margin_pct"] = (
        100 * monthly.gross_profit / monthly.net_sales
    ).round(2)
    monthly["mom_sales_change_pct"] = monthly.net_sales.pct_change().mul(100).round(2)
    return monthly

if __name__ == "__main__":
    print(analyze().to_string(index=False))
