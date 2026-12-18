# Python for Analytics | Reproducible Data Workflows

## Scope and evidence

This project includes a runnable pandas script, a synthetic CSV input and automated unit tests. It demonstrates profiling, validation, rejection reasons, metric calculation and reconciliation. It is a portfolio exercise—not production or employer data.

## Run from the repository root

```bash
python -m pip install -r requirements.txt
python projects/python-analytics/analyze_sales.py
python -m unittest discover -s tests -v
```

Optional custom inputs:

```bash
python projects/python-analytics/analyze_sales.py path/to/sales.csv --targets path/to/targets.csv
```

## Processing rules

- Required fields and data types are validated before metrics are calculated.
- Invalid dates, numeric values, return flags, missing keys and duplicate order-line IDs receive explicit rejection reasons.
- All rows sharing a duplicated order-line key are excluded; the script does not silently pick a winner.
- Returned lines contribute zero net sales and gross profit in this simplified scenario.
- Sales targets must be unique at month + region grain. Actuals are aggregated to that grain before comparison.
- Currency is intentionally unspecified in the synthetic files; amounts are sample units, not a claim about INR, USD or another currency.

## Verified output for the included sample

The included sample has 24 order lines, 23 distinct order IDs and one fully returned order. The analysis produces:

| Measure | Result |
|---|---:|
| Accepted rows | 24 |
| Rejected rows | 0 |
| Net sales | 91,700.00 |
| Gross profit | 35,720.00 |
| Gross margin | 38.95% |
| Active orders (excluding fully returned order) | 22 |
| Average order value | 4,168.18 |
| Sales targets total | 48,500.00 |

These values are reproducible from the committed synthetic CSVs and are not market, customer or employment results.

## Automated checks

The unit tests verify expected sample totals, monthly and regional reconciliation, target-grain uniqueness, and handling of invalid and duplicated rows. GitHub Actions runs the tests and sample analysis on pushes and pull requests to `main`.

## Limitations

This example does not implement production orchestration, access controls, incremental storage, a cloud deployment or a full data observability platform. Validate business definitions and source contracts before adapting it to real data.
