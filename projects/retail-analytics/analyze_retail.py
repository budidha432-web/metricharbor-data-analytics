"""Small reproducible retail analysis using pandas and synthetic data."""
from pathlib import Path
import pandas as pd

REQUIRED = {"transaction_id", "order_date", "region", "category", "product",
            "quantity", "unit_price", "unit_cost", "discount_amount", "is_returned"}

def analyze(path=None):
    path = path or Path(__file__).with_name("sample_retail_sales.csv")
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.transaction_id.isna().any() or df.transaction_id.duplicated().any():
        raise ValueError("transaction_id must be populated and unique")
    df["order_date"] = pd.to_datetime(df["order_date"], errors="raise")
    for col in ["quantity", "unit_price", "unit_cost", "discount_amount", "is_returned"]:
        df[col] = pd.to_numeric(df[col], errors="raise")
    if (df[["quantity", "unit_price", "unit_cost", "discount_amount"]] < 0).any().any():
        raise ValueError("Quantity, prices, costs and discounts cannot be negative")
    if not df.is_returned.isin([0, 1]).all():
        raise ValueError("is_returned must be 0 or 1")
    df["net_sales"] = (df.quantity * df.unit_price - df.discount_amount).where(df.is_returned.eq(0), 0)
    df["gross_profit"] = (df.quantity * (df.unit_price - df.unit_cost) - df.discount_amount).where(df.is_returned.eq(0), 0)
    category = df.groupby("category").agg(net_sales=("net_sales", "sum"), gross_profit=("gross_profit", "sum"))
    category["gross_margin_pct"] = (100 * category.gross_profit / category.net_sales).round(2)
    return {"transactions": len(df), "returned_lines": int(df.is_returned.sum()),
            "net_units": int(df.loc[df.is_returned.eq(0), "quantity"].sum()),
            "net_sales": round(df.net_sales.sum(), 2),
            "gross_profit": round(df.gross_profit.sum(), 2),
            "gross_margin_pct": round(100 * df.gross_profit.sum() / df.net_sales.sum(), 2),
            "category": category}

if __name__ == "__main__":
    for name, value in analyze().items():
        print(f"\n{name}:\n{value}")
