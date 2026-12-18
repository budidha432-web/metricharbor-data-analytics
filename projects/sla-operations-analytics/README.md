# SLA & Service Operations Analytics

**Project type:** Reproducible synthetic IT-support operations case study  
**Business problem:** A support manager needs to understand whether tickets are resolved within priority-based service targets, where breaches occur, how teams perform and whether repeat work affects service quality.

> **Data notice:** All 20 tickets and team assignments are synthetic. They do not represent an employer, customer, service desk or production SLA. Targets are illustrative assumptions, not contractual commitments.

## Dataset and grain

[Sample ticket dataset](sample_tickets.csv) has one row per ticket ID. Fields include created date, priority, intake channel, issue type, first-response hours, resolution hours, status, SLA target hours, CSAT and reopen flag.

[Team assignment dataset](team_assignments.csv) maps each ticket to one fictional support team. It is a separate one-to-one mapping file joined by ticket_id, preserving the ticket fact grain.

**Metric definitions**
- Resolution SLA compliance = resolved tickets whose resolution duration is at or below target, divided by all resolved tickets.
- Open tickets are excluded from the resolution-SLA denominator and reported separately.
- Average response and resolution times use resolved tickets.
- Reopened count is the number of resolved tickets with the reopen flag set; it is not a count of reopen events.
- Team-level measures are grouped using the synthetic team assignment mapping.
- This example uses elapsed hours, not business-hours calendars or paused SLA clocks.

## Three findings from this sample

Calculated from the included CSV using the Python analysis:

1. **Resolution SLA compliance is 55.56%:** 10 of 18 resolved tickets met the illustrative target; 8 missed it.
2. **P1 tickets need attention:** 3 of 6 resolved P1 tickets met target (50.00%); average P1 resolution time was 4.33 hours against a 4-hour target.
3. **Repeat work is a quality signal:** 5 of 18 resolved tickets were marked reopened (27.78%). Two additional tickets remain open and are shown separately.

Team-level findings are generated separately by team_performance.py and are based on the synthetic ticket-to-team mapping. These results describe this synthetic sample only, not actual service performance or business impact.

## Project artefacts

- [Synthetic ticket data](sample_tickets.csv)
- [Synthetic ticket-to-team mapping](team_assignments.csv)
- [Python / pandas ticket analysis](analyze_sla.py)
- [Python / pandas team performance analysis](team_performance.py)
- [Snowflake SQL ticket analysis](sla_analysis.sql)
- [Snowflake SQL team analysis](team_performance.sql)
- [Power BI DAX measures](powerbi_dax_measures.dax)
- [Power BI team-level DAX measures](team_performance_dax.dax)

## Visual preview

![SLA operations sample dashboard preview](assets/sla-preview.svg)

This is a generated visual summary of synthetic calculations, not a screenshot of a native Power BI report.

### Dashboard design previews

**Power BI-style layout**

![SLA Power BI dashboard design preview](assets/powerbi-dashboard-preview.svg)

**Tableau-style layout**

![SLA Tableau dashboard design preview](assets/tableau-dashboard-preview.svg)

These are generated design previews based on the synthetic sample, not screenshots captured from Power BI Desktop or Tableau Desktop. An editable Tableau .twb workbook source is included: [tableau_workbook.twb](tableau_workbook.twb). Open it in Tableau Desktop/Public and verify the CSV connection. A native Power BI .pbix is not included.

## Dashboard specification

Executive view: total tickets, resolved tickets, open backlog, resolution SLA compliance, average first response, average resolution, reopen rate and CSAT.

Operations drill-down: SLA compliance by priority, issue type, channel and team; breach counts; daily ticket trend; ticket-level detail with breach flag.

Suggested visuals: KPI cards, daily volume/compliance trend, priority matrix, team ranking, channel/issue-type bar charts and a ticket detail table.

## Run locally

From the repository root:
    python projects/sla-operations-analytics/analyze_sla.py
    python projects/sla-operations-analytics/team_performance.py

## QA and limitations

- Ticket IDs must be populated and unique; team assignments must map one-to-one to ticket IDs.
- Targets must be positive; negative elapsed hours are invalid.
- Resolved tickets require resolution duration; open tickets must not have a final duration.
- SQL is authored for Snowflake but has not been executed in a live account.
- DAX measures are source artefacts; a native PBIX is not included.
- Business-hour calendars, holidays, pause rules, severity overrides and contractual exclusions require stakeholder approval before operational use.
