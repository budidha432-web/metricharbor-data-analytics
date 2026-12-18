# Business Analysis Toolkit | Requirements to UAT

## Purpose

Show the analysis before a dashboard or data product is built: discovery, requirement definition, source understanding, metric contracts, acceptance criteria and sign-off.

## Requirement lifecycle

1. Identify stakeholders, decisions and pain points.
2. Define scope, exclusions, assumptions and dependencies.
3. Capture current and target process.
4. Inventory sources, owners, refresh frequency and data grain.
5. Create source-to-target mapping and business-rule catalogue.
6. Agree KPI formulas, filters, time logic and exception handling.
7. Write user stories and testable acceptance criteria.
8. Validate with business users through UAT and obtain sign-off.

## Example user story

As a regional sales manager, I want to compare monthly net sales against target by region so that I can identify performance gaps and take corrective action.

## Acceptance criteria

- Selected month and region display net sales and approved target.
- Net sales follows the documented order-line discount and return rules.
- Totals reconcile to the approved source population.
- Missing targets are flagged, not silently treated as zero.
- Refresh timestamp and selected filters are visible.
- Product-level filters do not compare a product subset to the full regional target.

## Requirement template

| Field | Example |
|---|---|
| Requirement ID | BR-001 |
| Objective | Monitor monthly regional sales |
| Source | Transaction-line history and monthly target file |
| Grain | One row per order line; target by month and region |
| Rule | Net sales = quantity × unit price − line discount; returned lines contribute zero |
| KPIs | Net sales, gross profit, gross margin, active orders, target attainment |
| Frequency | Daily refresh; monthly close validation |
| Acceptance | Reconciled totals, correct filters, approved definitions |

## UAT checklist

- [ ] Source row counts and date range validated.
- [ ] Mandatory fields and duplicate rules tested.
- [ ] KPI calculations independently recalculated.
- [ ] Filters, drill-through and totals tested.
- [ ] Null, zero, negative and boundary cases tested.
- [ ] Performance and access permissions checked.
- [ ] Business owner approves definitions and output.

## Supporting artefacts

See [requirements, KPI dictionary and source mapping](requirements-and-mapping.md) and the [Sales Performance case study](../sales-performance/README.md).

This is a synthetic portfolio scenario. No real client requirement, sign-off or production deployment is claimed.
