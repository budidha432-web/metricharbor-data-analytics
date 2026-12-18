# Finance & MIS Analytics | Budget, Actuals & Forecast

## Objective
Create consistent management reporting for financial performance, budget tracking and forecast variance.

## KPI definitions
| KPI | Definition |
|---|---|
| Actual | Posted amount for selected accounting period |
| Budget variance | Actual − budget |
| Budget variance % | (Actual − budget) / ABS(budget), with zero-budget handling |
| Forecast variance | Actual − forecast |
| Run rate | Actual to date / elapsed period × full period length, when appropriate |
| Gross margin % | (Revenue − COGS) / Revenue |

## Data model
FactGLActual, FactBudget, FactForecast, DimAccount, DimCostCenter, DimEntity, DimScenario and DimDate. Keep scenario and currency explicit; never join facts at incompatible grain.

## Reporting
P&L overview, cost-center variance, revenue and margin trends, forecast bridge and account-level drill-through.

Reconcile to approved ledger totals; document accruals, reversals, intercompany eliminations, FX rates, fiscal calendar, sign conventions and closed-period status. Synthetic examples only.
