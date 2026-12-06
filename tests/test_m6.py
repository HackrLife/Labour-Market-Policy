import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "models/m6_visa_policy/outputs"


class TestM6Outputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panel = pd.read_csv(OUT / "scenario_panel.csv")
        cls.country = pd.read_csv(OUT / "country_summary.csv")
        cls.agg = pd.read_csv(OUT / "oecd_summary.csv")

    def test_coverage(self):
        self.assertEqual(self.country.iso3.nunique(), 34)
        self.assertEqual(len(self.panel), 34 * 31 * 5)
        self.assertEqual(self.panel.year.nunique(), 31)
        self.assertEqual(self.panel.scenario.nunique(), 5)
        self.assertIn("USA", set(self.country.iso3))
        self.assertIn("JPN", set(self.country.iso3))

    def test_no_missing_panel_values(self):
        self.assertEqual(int(self.panel.isna().sum().sum()), 0)

    def test_category_sums(self):
        perm = [c for c in self.panel.columns if c.startswith("perm_")]
        temp = [c for c in self.panel.columns if c.startswith("temp_")]
        self.assertTrue((self.panel[perm].sum(axis=1) - self.panel.permanent_total).abs().max() < 1e-6)
        self.assertTrue((self.panel[temp].sum(axis=1) - self.panel.temporary_total).abs().max() < 1e-6)

    def test_scenario_directions(self):
        end = self.panel[self.panel.year == 2055].pivot(
            index="iso3", columns="scenario", values="work_permits")
        self.assertTrue((end["s1_skills_first"] >= end["s0_baseline"]).all())
        self.assertTrue((end["s2_student_pipeline"] >= end["s0_baseline"]).all())
        self.assertTrue((end["s3_temp_cap"] <= end["s0_baseline"]).all())
        self.assertTrue((end["s4_sectoral"] >= end["s0_baseline"]).all())

    def test_baseline_constant(self):
        base = self.agg[self.agg.scenario == "s0_baseline"].set_index("year")
        self.assertTrue((base.total - base.total.iloc[0]).abs().max() < 1e-6)
        self.assertTrue(base.labour_share.between(0, 1).all())

    def test_m1_comparison(self):
        self.assertEqual(int(self.country.m1_required_persons.notna().sum()), 26)
        self.assertTrue((self.country.baseline_total_to_required.dropna() > 0).all())


if __name__ == "__main__":
    unittest.main()
