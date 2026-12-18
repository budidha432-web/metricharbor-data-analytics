"""Reproducible SLA analysis for synthetic support-ticket data."""
from pathlib import Path
import argparse
import pandas as pd

REQUIRED = {"ticket_id", "created_date", "priority", "channel", "issue_type",
            "first_response_hours", "resolution_hours", "status",
            "sla_target_hours", "csat_score", "reopened_flag"}

def analyze(path):
    df = pd.read_csv(path)
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if df.ticket_id.isna().any() or df.ticket_id.duplicated().any():
        raise ValueError("ticket_id must be populated and unique")
    df["created_date"] = pd.to_datetime(df["created_date"], errors="raise")
    for col in ["first_response_hours", "resolution_hours", "sla_target_hours", "csat_score"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["reopened_flag"] = pd.to_numeric(df["reopened_flag"], errors="raise")
    if not df["reopened_flag"].isin([0, 1]).all():
        raise ValueError("reopened_flag must be 0 or 1")
    for col in ["first_response_hours", "resolution_hours"]:
        if (df[col].dropna() < 0).any():
            raise ValueError(f"{col} cannot be negative")
    if df["sla_target_hours"].isna().any() or (df["sla_target_hours"] <= 0).any():
        raise ValueError("sla_target_hours must be positive")
    if not df["status"].isin(["Resolved", "Open"]).all():
        raise ValueError("status must be Resolved or Open")
    resolved = df[df.status.eq("Resolved")].copy()
    if resolved.resolution_hours.isna().any():
        raise ValueError("Resolved tickets require resolution_hours")
    if df.loc[df.status.eq("Open"), "resolution_hours"].notna().any():
        raise ValueError("Open tickets must not have final resolution_hours")
    resolved["sla_met"] = resolved.resolution_hours <= resolved.sla_target_hours
    by_priority = resolved.groupby("priority").agg(
        resolved=("ticket_id", "count"),
        sla_met=("sla_met", "sum"),
        avg_resolution_hours=("resolution_hours", "mean"))
    by_priority["sla_compliance_pct"] = (100 * by_priority.sla_met / by_priority.resolved).round(2)
    return {
        "tickets": len(df), "resolved": len(resolved),
        "open": int(df.status.eq("Open").sum()),
        "sla_met": int(resolved.sla_met.sum()),
        "sla_compliance_pct": round(100 * resolved.sla_met.mean(), 2),
        "avg_first_response_hours": round(resolved.first_response_hours.mean(), 2),
        "avg_resolution_hours": round(resolved.resolution_hours.mean(), 2),
        "reopened_resolved_tickets": int(resolved.reopened_flag.sum()),
        "priority": by_priority
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default=str(Path(__file__).with_name("sample_tickets.csv")))
    args = parser.parse_args()
    for key, value in analyze(args.input).items():
        print(f"\n{key}:\n{value}")
