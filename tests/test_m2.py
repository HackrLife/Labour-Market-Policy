import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "models/m2_ai_exposure/outputs"


class TestM2Outputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.country = pd.read_csv(OUT / "country_summary.csv")
        cls.panel = pd.read_csv(OUT / "scenario_panel.csv")
        cls.global_ = pd.read_csv(OUT / "global_summary.csv").iloc[0]
        cls.groups = pd.read_csv(OUT / "group_summary.csv")

    def test_country_coverage(self):
        self.assertEqual(len(self.country), 40)
        self.assertEqual(self.country.iso3.nunique(), 40)
        self.assertEqual(int((~self.country.bridge).sum()), 24)
        self.assertEqual(int(self.country.bridge.sum()), 16)
        self.assertIn("CHN", set(self.country.iso3))
        self.assertIn("IND", set(self.country.iso3))
        self.assertTrue(self.country.set_index("iso3").loc["USA", "bridge"])
        self.assertTrue(self.country.set_index("iso3").loc["CHN", "bridge"])
        self.assertFalse(self.country.set_index("iso3").loc["IND", "bridge"])

    def test_exposure_bounds(self):
        self.assertTrue(self.country.exposure_share.between(0, 1).all())
        self.assertTrue(self.country.exposure_intensity.between(0.0, 1.0).all())
        self.assertFalse(self.country[["exposure_share", "employment_2025_m"]].isna().any().any())

    def test_panel_shape(self):
        self.assertEqual(len(self.panel), 40 * 31 * 5)
        self.assertEqual(self.panel.year.nunique(), 31)
        self.assertEqual(self.panel.scenario.nunique(), 5)
        self.assertTrue((self.panel.employment_m > 0).all())

    def test_scenario_ordering(self):
        end = self.panel[self.panel.year == 2055].pivot(
            index="iso3", columns="scenario", values="employment_m")
        base = self.country.set_index("iso3")["employment_2055_baseline_m"].reindex(end.index)
        negative = base > end["s1_baseline"]  # adoption lowers employment
        self.assertTrue((end.loc[negative, "s0_slow"] >= end.loc[negative, "s1_baseline"]).all())
        self.assertTrue((end.loc[negative, "s1_baseline"] >= end.loc[negative, "s2_accelerated"]).all())
        positive = ~negative
        self.assertTrue((end.loc[positive, "s0_slow"] <= end.loc[positive, "s1_baseline"]).all())
        self.assertTrue((end.loc[positive, "s1_baseline"] <= end.loc[positive, "s2_accelerated"]).all())
        self.assertTrue((end["s2_accelerated"] >= end["s4_substitution"]).all())
        self.assertTrue((end["s3_augmentation"] >= end["s2_accelerated"]).all())

    def test_global_summary(self):
        self.assertGreater(self.global_.employment_2025_m, 2000)
        self.assertLess(self.global_.employment_2055_baseline_m, self.global_.employment_2025_m)
        self.assertLess(self.global_.net_change_s1_baseline_m, 0)
        self.assertLess(self.global_.net_change_s2_accelerated_m, self.global_.net_change_s1_baseline_m)
        self.assertGreater(self.global_.net_change_s3_augmentation_m, 0)
        self.assertLess(self.global_.net_change_s4_substitution_m, 0)

    def test_group_summary(self):
        self.assertEqual(len(self.groups), 6)
        self.assertTrue(self.groups.n_countries.sum() >= 40)
        self.assertTrue((self.groups.n_bridge >= 0).all())


if __name__ == "__main__":
    unittest.main()
