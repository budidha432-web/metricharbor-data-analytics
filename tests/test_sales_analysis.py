"""Automated checks for the included synthetic sales example."""
from pathlib import Path
import sys
import tempfile
import unittest

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "projects" / "python-analytics"))
from analyze_sales import load_sales, load_targets, summarize  # noqa: E402


class SalesAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.sales_path = ROOT / "projects" / "sales-performance" / "sample_sales.csv"
        self.targets_path = ROOT / "projects" / "sales-performance" / "sales_targets.csv"

    def test_sample_data_quality_and_expected_totals(self):
        accepted, profiled = load_sales(self.sales_path)
        result = summarize(accepted, load_targets(self.targets_path))

        self.assertEqual(len(profiled), 24)
        self.assertEqual(len(accepted), 24)
        self.assertEqual(int(profiled["reject_reason"].ne("").sum()), 0)
        self.assertAlmostEqual(result["net_sales"], 91700.00, places=2)
        self.assertAlmostEqual(result["gross_profit"], 35720.00, places=2)
        self.assertEqual(result["active_orders"], 22)
        self.assertEqual(result["returned_lines"], 1)
        self.assertAlmostEqual(result["gross_margin_pct"], 35720 / 91700, places=8)
        self.assertAlmostEqual(result["average_order_value"], 91700 / 22, places=8)

    def test_monthly_and_regional_totals_reconcile(self):
        accepted, _ = load_sales(self.sales_path)
        result = summarize(accepted, load_targets(self.targets_path))

        self.assertAlmostEqual(result["monthly"]["net_sales"].sum(), result["net_sales"], places=2)
        self.assertAlmostEqual(result["regional"]["net_sales"].sum(), result["net_sales"], places=2)
        self.assertAlmostEqual(
            result["target_comparison"]["net_sales"].sum(), result["net_sales"], places=2
        )
        self.assertEqual(len(result["target_comparison"]), 12)
        self.assertAlmostEqual(
            result["target_comparison"]["sales_target"].sum(), 48500.00, places=2
        )

    def test_invalid_and_duplicate_rows_are_excluded_with_reasons(self):
        rows = pd.DataFrame([
            ["L1", "O1", "2026-01-01", "North", "A", "P1", 1, 10, 5, 0, "false"],
            ["L1", "O2", "2026-01-02", "North", "A", "P1", 1, 10, 5, 0, "false"],
            ["L3", "O3", "not-a-date", "South", "B", "P2", 1, 10, 5, 0, "false"],
            ["L4", "O4", "2026-01-04", "West", "C", "P3", 1, 10, 5, 11, "false"],
            ["L5", "O5", "2026-01-05", "", "D", "P4", 1, 10, 5, 0, "false"],
        ], columns=[
            "order_line_id", "order_id", "order_date", "region", "product_category",
            "product_name", "quantity", "unit_price", "unit_cost", "discount_amount",
            "is_returned",
        ])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.csv"
            rows.to_csv(path, index=False)
            accepted, profiled = load_sales(path)

        self.assertEqual(len(accepted), 0)
        reasons = set(profiled["reject_reason"])
        self.assertIn("DUPLICATE_ORDER_LINE_ID", reasons)
        self.assertIn("INVALID_ORDER_DATE", reasons)
        self.assertIn("DISCOUNT_EXCEEDS_GROSS_SALES", reasons)
        self.assertIn("MISSING_REGION", reasons)

    def test_duplicate_target_grain_is_rejected(self):
        targets = pd.read_csv(self.targets_path)
        duplicate_month = targets.iloc[[0]].copy()
        duplicate_month.loc[:, "target_month"] = "2026-01-15"
        targets = pd.concat([targets, duplicate_month], ignore_index=True)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "targets.csv"
            targets.to_csv(path, index=False)
            with self.assertRaisesRegex(ValueError, "unique at month"):
                load_targets(path)


if __name__ == "__main__":
    unittest.main()
