"""Smoke tests for resume-aligned team and monthly retail analyses."""
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]

class AddedAnalysisSmokeTests(unittest.TestCase):
    def run_script(self, relative_path):
        result = subprocess.run(
            [sys.executable, str(ROOT / relative_path)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_sla_team_analysis_runs_and_reports_all_teams(self):
        output = self.run_script("projects/sla-operations-analytics/team_performance.py")
        for team in ("Service Desk Alpha", "Service Desk Beta",
                     "Service Desk Gamma", "Network Operations"):
            self.assertIn(team, output)

    def test_retail_monthly_trend_runs_for_six_months(self):
        output = self.run_script("projects/retail-analytics/monthly_sales_trend.py")
        for month in ("2026-06", "2026-07", "2026-08",
                      "2026-09", "2026-10", "2026-11"):
            self.assertIn(month, output)

if __name__ == "__main__":
    unittest.main()
