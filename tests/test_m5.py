"""Offline checks on the M5 GDP projection outputs (stdlib unittest)."""

import unittest
from pathlib import Path

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
M5 = ROOT / "models" / "m5_gdp_projection"
CFG = yaml.safe_load((M5 / "config.yaml").read_text())
ISO = list(CFG["countries"])


class TestM5Outputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.panel = pd.read_csv(M5 / "outputs" / "country_year_panel.csv")
        cls.summary = pd.read_csv(M5 / "outputs" / "country_summary_2055.csv")
        cls.scen = pd.read_csv(M5 / "outputs" / "scenario_summary.csv")
        cls.fiscal = pd.read_csv(M5 / "outputs" / "fiscal_pressure.csv")

    def test_panel_shape(self):
        self.assertEqual(self.panel.iso3.nunique(), 40)
        self.assertEqual(set(self.panel.scenario), {"baseline", "zero", "low", "high"})
        self.assertEqual(self.panel.year.min(), 2025)
        self.assertEqual(self.panel.year.max(), 2055)
        self.assertEqual(len(self.panel), 40 * 31 * 4)

    def test_no_missing_values(self):
        cols = ["gdp_constant_2015_usd", "population_thousands", "gdp_per_capita_constant_2015_usd", "old_age_dependency"]
        self.assertFalse(self.panel[cols].isna().any().any())
        self.assertTrue((self.panel[cols] > 0).all().all())

    def test_gdp_per_capita_identity(self):
        calc = self.panel.gdp_constant_2015_usd / (self.panel.population_thousands * 1000)
        self.assertLess((calc - self.panel.gdp_per_capita_constant_2015_usd).abs().max(), 1e-6)

    def test_summary_covers_all_countries(self):
        self.assertEqual(len(self.summary), 40)
        self.assertEqual(set(self.summary.iso3), set(ISO))
        self.assertEqual(sorted(self.summary.rank_gdp_2055), list(range(1, 41)))
        self.assertAlmostEqual(self.summary.share_40_2055.sum(), 1.0, places=6)

    def test_scenario_ordering(self):
        base = self.summary.gdp_2055_bn.sum()
        totals = self.panel[self.panel.year == 2055].groupby("scenario").gdp_constant_2015_usd.sum() / 1e9
        self.assertLess(totals["zero"], base)
        self.assertLess(totals["low"], base)
        self.assertGreater(totals["high"], base)

    def test_fiscal_pressure_bounds(self):
        self.assertTrue((self.fiscal.fiscal_pressure_low_pct_gdp <= self.fiscal.fiscal_pressure_central_pct_gdp).all())
        self.assertTrue((self.fiscal.fiscal_pressure_central_pct_gdp <= self.fiscal.fiscal_pressure_high_pct_gdp).all())
        self.assertTrue((self.fiscal.fiscal_pressure_central_pct_gdp >= 0).all())

    def test_figures_exist(self):
        for i in range(1, 6):
            matches = list((M5 / "figures").glob(f"fig{i}_*.png"))
            self.assertEqual(len(matches), 1, f"figure {i} missing")
            self.assertGreater(matches[0].stat().st_size, 20_000)


if __name__ == "__main__":
    unittest.main()
