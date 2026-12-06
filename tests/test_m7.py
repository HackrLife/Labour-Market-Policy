"""Offline checks on the M7 MSME and middle-class outputs (stdlib unittest)."""

import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
M7 = ROOT / "models" / "m7_msme_middle_class"


class TestM7Outputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.obs = pd.read_csv(M7 / "outputs" / "msme_observed.csv")
        cls.proj = pd.read_csv(M7 / "outputs" / "msme_projection.csv")
        cls.mc = pd.read_csv(M7 / "outputs" / "middle_class.csv")
        cls.summary = pd.read_csv(M7 / "outputs" / "country_summary.csv")

    def test_observed_shares_in_range(self):
        self.assertTrue((self.obs.sme_employment_share.between(0, 1)).all())
        va = self.obs.dropna(subset=["sme_value_added_share"])
        self.assertTrue((va.sme_value_added_share.between(0, 1)).all())

    def test_projection_scenarios(self):
        self.assertEqual(set(self.proj.scenario), {"baseline", "credit_stress", "concentration"})
        self.assertEqual(self.proj.year.min(), 2025)
        self.assertEqual(self.proj.year.max(), 2035)
        self.assertTrue((self.proj.sme_employment_share.between(0, 1)).all())
        d = self.proj[self.proj.year == 2035].pivot(index="ISO3", columns="scenario", values="sme_employment_share")
        self.assertTrue((d["baseline"] >= d["credit_stress"] - 1e-9).all())
        self.assertTrue((d["credit_stress"] >= d["concentration"] - 1e-9).all())

    def test_middle_class_bounds(self):
        self.assertTrue((self.mc.middle_class_2025.between(0, 1)).all())
        self.assertTrue((self.mc.middle_class_2055.between(0, 1)).all())
        self.assertTrue((self.mc.gini_2055 >= self.mc.gini_2025 - 1e-9).all())

    def test_summary_coverage(self):
        self.assertGreaterEqual(len(self.summary), 17)
        self.assertEqual(self.summary.ISO3.nunique(), len(self.summary))
        self.assertTrue(self.summary.sme_share_latest.between(0, 1).all())
        self.assertIn("CHN", set(self.summary.ISO3))
        self.assertIn("IND", set(self.summary.ISO3))
        self.assertIn("USA", set(self.summary.ISO3))

    def test_figures_exist(self):
        for i in range(1, 5):
            matches = list((M7 / "figures").glob(f"fig{i}_*.png"))
            self.assertEqual(len(matches), 1, f"figure {i} missing")
            self.assertGreater(matches[0].stat().st_size, 20_000)


if __name__ == "__main__":
    unittest.main()
