# SLA & Service Operations Analytics

**Project type:** Reproducible synthetic IT-support operations case study  
**Business problem:** A support manager needs to understand whether tickets are resolved within priority-based service targets, where breaches occur, and whether repeat work affects service quality.

> **Data notice:** All 20 tickets are synthetic. They do not represent an employer, customer, service desk or production SLA. Targets are illustrative assumptions, not contractual commitments.

## Dataset and grain

[Sample ticket dataset](sample_tickets.csv) has one row per ticket ID. Fields include created date, priority, intake channel, issue type, first-response hours, resolution hours, status, SLA target hours, CSAT and reopen flag.

**Metric definitions**
- Resolution SLA compliance = resolved tickets whose resolution duration is at or below target, divided by all resolved tickets.
- Open tickets are excluded from the resolution-SLA denominator and reported separately.
- Average response and resolution times use resolved tickets.
- Reopened count is the number of resolved tickets with the reopen flag set; it is not a count of reopen events.
- This example uses elapsed hours, not business-hours calendars or paused SLA clocks.

## Three findings from this sample

Calculated from the included CSV using the Python script:

1. **Resolution SLA compliance is 55.56%:** 10 of 18 resolved tickets met the illustrative target; 8 missed it.
2. **P1 tickets need attention:** 3 of 6 resolved P1 tickets met target (50.00%); average P1 resolution time was 4.33 hours against a 4-hour target.
3. **Repeat work is a quality signal:** 5 of 18 resolved tickets were marked reopened (27.78%). Two additional tickets remain open and are shown separately.

These are findings about this synthetic sample only, not claims about actual service performance or business impact.

## Project artefacts

- [Synthetic ticket data](sample_tickets.csv)
- [Python / pandas analysis](analyze_sla.py)
- [Snowflake SQL analysis](sla_analysis.sql)
- [Power BI DAX measures](powerbi_dax_measures.dax)

## Visual preview

![SLA operations sample dashboard preview](assets/sla-preview.svg)

This is a generated visual summary of synthetic calculations, not a screenshot of a native Power BI report.

### Dashboard design previews

**Power BI-style layout**

![SLA Power BI dashboard design preview](assets/powerbi-dashboard-preview.svg)

**Tableau-style layout**

![SLA Tableau dashboard design preview](assets/tableau-dashboard-preview.svg)

These are generated design previews based on the synthetic sample, not screenshots captured from Power BI Desktop or Tableau Desktop. An editable Tableau `.twb` workbook source is included: [tableau_workbook.twb](tableau_workbook.twb). Open it in Tableau Desktop/Public and verify the CSV connection. A native Power BI `.pbix` is not included.

## Dashboard specification

Executive view: total tickets, resolved tickets, open backlog, resolution SLA compliance, average first response, average resolution, reopen rate and CSAT.

Operations drill-down: SLA compliance by priority, issue type and channel; breach counts; daily ticket trend; ticket-level detail with breach flag.

Suggested visuals: KPI cards, daily volume/compliance trend, priority matrix, channel/issue-type bar charts and a ticket detail table.

## Run locally

Install the repository requirements, then run:
    python projects/sla-operations-analytics/analyze_sla.py

## QA and limitations

- Ticket IDs must be populated and unique; targets must be positive.
- Negative elapsed hours are invalid.
- Resolved tickets require resolution duration; open tickets must not have a final duration.
- SQL is authored for Snowflake but has not been executed in a live account.
- DAX measures are source artefacts; a native PBIX is not included.
- Business-hour calendars, holidays, pause rules, severity overrides and contractual exclusions require stakeholder approval before operational use.
