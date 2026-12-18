# Business Analysis Case Study
**Scenario:** An operations team needs a unified performance report because teams reconcile multiple spreadsheets manually.

## Problem
KPI definitions differ, refresh timing is unclear and users cannot trace report values to source records.

## Requirements
- BR-01: Consolidated daily operational view.
- BR-02: Filters for date, region, product/service and team.
- BR-03: KPI definition, refresh timestamp and exception count.
- BR-04: Drill-through from summary to authorized transaction detail.

## User story
As an operations manager, I want to compare SLA performance by team and date so I can identify recurring bottlenecks.

## Acceptance criteria
KPI totals reconcile to approved sources; filters update all visuals; missing/late data is flagged; restricted users cannot view sensitive details.

## UAT
Test totals, filters, empty states, boundary dates, duplicates, refresh failures and role-based access.

See [requirements and mapping](requirements-and-mapping.md).