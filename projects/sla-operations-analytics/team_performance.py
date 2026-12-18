"""Team-level SLA analysis using synthetic ticket and team-assignment data."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent

def analyze(tickets_path=None, teams_path=None):
    tickets_path = tickets_path or BASE / "sample_tickets.csv"
    teams_path = teams_path or BASE / "team_assignments.csv"
    tickets = pd.read_csv(tickets_path)
    teams = pd.read_csv(teams_path)
    if tickets.ticket_id.duplicated().any() or teams.ticket_id.duplicated().any():
        raise ValueError("Ticket IDs must be unique in both input files")
    if set(tickets.ticket_id) != set(teams.ticket_id):
        raise ValueError("Every ticket must have exactly one team assignment")
    df = tickets.merge(teams, on="ticket_id", how="left", validate="one_to_one")
    resolved = df[df.status.eq("Resolved")].copy()
    resolved["sla_met"] = resolved.resolution_hours <= resolved.sla_target_hours
    result = resolved.groupby("team").agg(
        resolved_tickets=("ticket_id", "count"),
        sla_met_tickets=("sla_met", "sum"),
        avg_resolution_hours=("resolution_hours", "mean"),
        reopened_tickets=("reopened_flag", "sum"),
    )
    result["sla_compliance_pct"] = (
        100 * result.sla_met_tickets / result.resolved_tickets
    ).round(2)
    return result.sort_values("sla_compliance_pct")

if __name__ == "__main__":
    print(analyze().to_string())
