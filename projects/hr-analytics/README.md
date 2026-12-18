# HR Analytics | Workforce, Hiring & Retention

## Objective
Demonstrate responsible workforce reporting for headcount, recruitment funnel, tenure and attrition.

## KPI definitions
| KPI | Definition |
|---|---|
| Headcount | Active employees at a defined snapshot date |
| Hires | Employees with hire date in selected period |
| Separations | Employees with separation date in selected period |
| Attrition rate | Separations / average headcount, denominator convention documented |
| Time to fill | Accepted offer date − requisition approval date |
| Offer acceptance rate | Accepted offers / offers extended |

## Model
FactEmployeeSnapshot, FactRecruitingEvent and FactSeparation with Date, Department, JobFamily and Location dimensions. Snapshot measures are semi-additive.

## Dashboard
Workforce overview, hiring funnel, attrition trends, tenure distribution and data-quality page.

Use aggregated reporting, suppress small cohorts, restrict access, avoid protected-class inference and do not use dashboard metrics alone for employment decisions. Synthetic data only.
