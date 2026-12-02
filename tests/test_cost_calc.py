import csv
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import cost_calc as cc  # noqa: E402

DATA = os.path.join(ROOT, "data")


def rows(name):
    with open(os.path.join(DATA, name), newline="") as handle:
        return list(csv.DictReader(handle))


class FormulaTests(unittest.TestCase):
    """Fixtures are measured values from the cost tables (compute units as logged)."""

    def test_cu_matches_a_measured_60s_1080p_conversion(self):
        # 4096 MB for 107.833 s was logged as 0.119814 CU
        self.assertAlmostEqual(cc.compute_units(4096, 107.833), 0.119814, places=5)

    def test_cu_matches_a_measured_ffmpeg_image_build(self):
        # 55.72 s was logged as 0.061911 CU (4 GB build)
        self.assertAlmostEqual(cc.compute_units(4096, 55.72), 0.061911, places=5)

    def test_cu_matches_a_measured_5s_python_build(self):
        # 5.708 s was logged as 0.00634222 CU
        self.assertAlmostEqual(cc.compute_units(4096, 5.708), 0.00634222, places=6)

    def test_usd_at_default_rate(self):
        self.assertAlmostEqual(cc.compute_usd(0.119814), 0.0239628, places=6)

    def test_list_charge(self):
        charge = cc.list_charge(
            {"item-output": 20, "input-items-1000": 1, "file-export": 1},
            {"item-output": 0.00025, "input-items-1000": 0.0015, "file-export": 0.003},
        )
        self.assertAlmostEqual(charge, 0.0095, places=8)

    def test_missing_price_raises(self):
        with self.assertRaises(KeyError):
            cc.list_charge({"x": 1}, {})

    def test_usage_share(self):
        self.assertAlmostEqual(cc.usage_share(0.023418, 0.03), 0.7806, places=4)
        self.assertIsNone(cc.usage_share(0.001, 0))

    def test_cap_allows_event(self):
        self.assertFalse(cc.cap_allows_event(0.01, 0.05))
        self.assertTrue(cc.cap_allows_event(0.06, 0.05))

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            cc.compute_units(0, 10)
        with self.assertRaises(ValueError):
            cc.compute_units(256, -1)

    def test_parse_pairs(self):
        self.assertEqual(cc.parse_pairs("a:1;b:2.5"), {"a": 1.0, "b": 2.5})
        self.assertEqual(cc.parse_pairs(""), {})


class DataTests(unittest.TestCase):
    def test_csv_charges_match_events_times_prices(self):
        self.assertEqual(cc.check_csv(os.path.join(DATA, "run_costs.csv")), [])

    def test_usage_percent_column(self):
        for row in rows("run_costs.csv"):
            charge = float(row["event_list_charge_usd"] or 0)
            if charge > 0:
                expected = float(row["platform_usage_usd"]) / charge * 100
                self.assertAlmostEqual(float(row["usage_pct_of_list_charge"]), expected, delta=0.06, msg=row["id"])
            else:
                self.assertEqual(row["usage_pct_of_list_charge"], "")

    def test_release_totals_add_up(self):
        for row in rows("release_totals.csv"):
            parts = float(row["build_usd"]) + sum(float(x) for x in row["smoke_usd_list"].split(";"))
            self.assertAlmostEqual(parts, float(row["logged_total_usd"]), delta=2e-8, msg=row["id"])

    def test_build_cu_times_rate_matches_usd(self):
        for row in rows("build_costs.csv"):
            if row["compute_units"] and row["platform_usage_usd"]:
                self.assertAlmostEqual(float(row["compute_units"]) * 0.20, float(row["platform_usage_usd"]), delta=1e-6, msg=row["id"])

    def test_every_row_has_a_date_and_ids_are_unique(self):
        for name in ("run_costs.csv", "build_costs.csv", "release_totals.csv"):
            data = rows(name)
            self.assertEqual(len({r["id"] for r in data}), len(data), name)
            for r in data:
                self.assertRegex(r["run_date"], r"^2026-\d\d-\d\d$")

    def test_no_internal_strings_in_published_files(self):
        banned = ["/work" + "space", "/ho" + "me/", "\u2014", "\u2013"]
        for dirpath, _, files in os.walk(ROOT):
            for name in files:
                if name.endswith((".md", ".csv", ".py")) and name != "test_cost_calc.py":
                    text = open(os.path.join(dirpath, name), encoding="utf-8").read().lower()
                    for word in banned:
                        self.assertNotIn(word, text, f"{name}: {word!r}")


if __name__ == "__main__":
    unittest.main()
