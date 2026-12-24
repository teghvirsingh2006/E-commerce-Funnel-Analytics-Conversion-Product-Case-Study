"""Small end-to-end smoke test for the SQLite/pandas reproduction CLI.

Run from the repository root with:
    python -m unittest discover -s tests
The fixture is synthetic and checks pipeline mechanics only, not REES46 findings.
"""
from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


MONTHS = ["2019-Oct", "2019-Nov", "2019-Dec", "2020-Jan", "2020-Feb"]
COLUMNS = [
    "event_time", "event_type", "product_id", "category_id",
    "brand", "price", "user_id", "user_session"
]
CATEGORY = "1487580005092295511"
SECOND_CATEGORY = "1487580007675986893"
ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "src" / "reproduce_analysis.py"


class ReproductionSmokeTest(unittest.TestCase):
    def test_cli_generates_expected_output_bundle_from_synthetic_files(self) -> None:
        with tempfile.TemporaryDirectory(prefix="rees46-smoke-") as tmp:
            work = Path(tmp)
            data_dir = work / "data" / "raw"
            output_dir = work / "outputs"
            database = work / "data" / "analysis.sqlite"
            data_dir.mkdir(parents=True)

            for index, month in enumerate(MONTHS):
                year, month_number = (2019, index + 10) if index < 3 else (2020, index - 2)
                date = f"{year}-{month_number:02d}-15"
                rows: list[list[str]] = []

                # Two focused Grattol SKUs and one peer SKU in the target category.
                for product_id in ("5885420", "5885419", "5885417"):
                    user_id = f"user-{month}-{product_id}"
                    session_id = f"session-{month}-{product_id}"
                    rows.extend([
                        [f"{date} 10:00:00 UTC", "view", product_id, CATEGORY,
                         "Grattol", "6.25", user_id, session_id],
                        [f"{date} 10:05:00 UTC", "cart", product_id, CATEGORY,
                         "Grattol", "6.25", user_id, session_id],
                        [f"{date} 10:30:00 UTC", "purchase", product_id, CATEGORY,
                         "Grattol", "6.25", user_id, f"{session_id}-purchase"],
                    ])

                # A second category exercises the category-level output.
                user_id = f"user-{month}-second-category"
                session_id = f"session-{month}-second-category"
                rows.extend([
                    [f"{date} 11:00:00 UTC", "view", "900001", SECOND_CATEGORY,
                     "Other", "8.00", user_id, session_id],
                    [f"{date} 11:05:00 UTC", "cart", "900001", SECOND_CATEGORY,
                     "Other", "8.00", user_id, session_id],
                    [f"{date} 11:30:00 UTC", "purchase", "900001", SECOND_CATEGORY,
                     "Other", "8.00", user_id, f"{session_id}-purchase"],
                ])

                # Ensure the final source timestamp is 29 February 2020 so that
                # each synthetic cart has a complete seven-day outcome window.
                if month == "2020-Feb":
                    rows.append([
                        "2020-02-29 23:59:59 UTC", "view", "999999", SECOND_CATEGORY,
                        "Other", "1.00", "tail-user", "tail-session"
                    ])

                with (data_dir / f"{month}.csv").open(
                    "w", newline="", encoding="utf-8"
                ) as handle:
                    writer = csv.writer(handle)
                    writer.writerow(COLUMNS)
                    writer.writerows(rows)

            result = subprocess.run(
                [
                    sys.executable, str(RUNNER),
                    "--data-dir", str(data_dir),
                    "--output-dir", str(output_dir),
                    "--db-path", str(database),
                ],
                check=False,
                capture_output=True,
                text=True,
                timeout=60,
            )
            self.assertEqual(
                result.returncode,
                0,
                msg=f"Runner failed.\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}",
            )

            expected = {
                "dataset_quality_by_month.csv",
                "dataset_quality_summary.csv",
                "category_7d_attribution.csv",
                "grattol_funnel_comparison.csv",
                "grattol_significance_check.csv",
                "grattol_monthly_funnel.csv",
                "grattol_product_selection_ranking.csv",
                "grattol_first_view_cohort.csv",
                "target_sku_monthly_funnel.csv",
                "january_diagnostic_by_month.csv",
                "target_pair_monthly_raw_activity.csv",
                "january_target_pair_comparison.csv",
                "storewide_monthly_event_volume.csv",
            }
            actual = {path.name for path in output_dir.glob("*.csv")}
            self.assertEqual(actual, expected)
            self.assertTrue((output_dir / "analysis_manifest.json").is_file())
            self.assertTrue(database.is_file())

            with (output_dir / "grattol_funnel_comparison.csv").open(
                newline="", encoding="utf-8"
            ) as handle:
                funnel = list(csv.DictReader(handle))
            target = next(row for row in funnel if row["grp"] == "Target Grattol")
            peers = next(row for row in funnel if row["grp"] == "Other Grattol")
            self.assertEqual(int(target["carted_sessions"]), 10)
            self.assertEqual(int(target["purchases_7d"]), 10)
            self.assertEqual(int(peers["carted_sessions"]), 5)
            self.assertEqual(int(peers["purchases_7d"]), 5)

            with (output_dir / "grattol_significance_check.csv").open(
                newline="", encoding="utf-8"
            ) as handle:
                significance = next(csv.DictReader(handle))
            self.assertEqual(significance["observation_unit"], "eligible carted product-session")
            self.assertEqual(float(significance["p_value_two_sided"]), 1.0)


if __name__ == "__main__":
    unittest.main()
