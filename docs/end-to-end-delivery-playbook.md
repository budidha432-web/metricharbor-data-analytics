# End-to-End Analytics Delivery Playbook

## Discover
Clarify business decision, stakeholders, users, pain point, scope, success measure and non-functional needs.

## Define
Document requirements, user stories, source inventory, data grain, source-to-target mapping, business rules, KPI dictionary, refresh SLA and access model.

## Design
Create architecture, dimensional model, data flow, exception paths, security, lineage and report wireframes. Resolve fact-table grain before designing joins.

## Build
Ingest source data, retain raw lineage, standardize, validate, deduplicate, transform, model and create semantic measures. Use version control and code review.

## Test
Perform unit tests, data-quality tests, reconciliation, integration tests, regression, performance, security and UAT. Include null, duplicate, late-arriving, boundary and empty-data cases.

## Release
Obtain business sign-off, deploy through approved environments, document rollback, monitor first refresh and communicate known limitations.

## Operate
Monitor freshness, failures, volume anomalies, query performance, access, cost and data-quality trends. Maintain runbooks and incident records.

## Example RACI
| Activity | Business owner | Analyst | Data engineer | BI developer |
|---|---|---|---|---|
| KPI definition | A | R | C | C |
| Source mapping | C | R | A/R | C |
| Pipeline build | I | C | A/R | I |
| Dashboard build | C | R | C | A/R |
| UAT/sign-off | A | R | C | R |

R=Responsible, A=Accountable, C=Consulted, I=Informed. Adapt per organization.
