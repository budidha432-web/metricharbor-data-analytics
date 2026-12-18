"""Regression checks for the SLA and retail synthetic portfolio examples."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "projects" / "sla-operations-analytics"))
sys.path.insert(0, str(ROOT / "projects" / "retail-analytics"))
from analyze_sla import analyze as analyze_sla
from analyze_retail import analyze as analyze_retail


class PortfolioProjectTests(unittest.TestCase):
    def test_sla_sample_metrics(self):
        result = analyze_sla(ROOT / "projects" / "sla-operations-analytics" / "sample_tickets.csv")
        self.assertEqual(result["tickets"], 20)
        self.assertEqual(result["resolved"], 18)
        self.assertEqual(result["open"], 2)
        self.assertEqual(result["sla_met"], 10)
        self.assertAlmostEqual(result["sla_compliance_pct"], 55.56, places=2)
        self.assertEqual(result["reopened_resolved_tickets"], 5)
        self.assertEqual(int(result["priority"].loc["P1", "resolved"]), 6)
        self.assertAlmostEqual(result["priority"].loc["P1", "sla_compliance_pct"], 50.00, places=2)

    def test_retail_sample_metrics(self):
        result = analyze_retail(ROOT / "projects" / "retail-analytics" / "sample_retail_sales.csv")
        self.assertEqual(result["transactions"], 12)
        self.assertEqual(result["returned_lines"], 1)
        self.assertEqual(result["net_units"], 27)
        self.assertAlmostEqual(result["net_sales"], 4095.00, places=2)
        self.assertAlmostEqual(result["gross_profit"], 1458.00, places=2)
        self.assertAlmostEqual(result["gross_margin_pct"], 35.60, places=2)
        self.assertAlmostEqual(result["category"].loc["Home", "gross_margin_pct"], 50.05, places=2)


if __name__ == "__main__":
    unittest.main()
