"""Offline checks on the M8 manufacturing and port exposure outputs (stdlib unittest)."""

import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
M8 = ROOT / "models" / "m8_manufacturing_ports"


class TestM8Outputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.exposure = pd.read_csv(M8 / "outputs" / "country_exposure.csv")
        cls.summary = pd.read_csv(M8 / "outputs" / "country_summary.csv")
        cls.panel = pd.read_csv(M8 / "outputs" / "scenario_panel.csv")

    def test_exposure_coverage(self):
        self.assertGreaterEqual(len(self.summary), 30)
        self.assertEqual(self.summary.ISO3.nunique(), len(self.summary))
        self.assertNotIn("CHN", set(self.summary.ISO3))
        self.assertIn("IND", set(self.summary.ISO3))
        self.assertIn("USA", set(self.summary.ISO3))

    def test_shares_and_exposure(self):
        self.assertTrue((self.summary.china_import_share.between(0, 1)).all())
        self.assertTrue((self.summary.exposed_jobs_m >= 0).all())
        self.assertTrue((self.summary.manufacturing_millions > 0).all())
        self.assertTrue((self.summary.exposed_jobs_m <= self.summary.manufacturing_millions + 1e-9).all())

    def test_lpi_range(self):
        lpi = self.summary.lpi.dropna()
        self.assertTrue((lpi.between(1, 5)).all())
        self.assertGreaterEqual(lpi.max(), 4.0)

    def test_scenario_ordering(self):
        self.assertEqual(set(self.panel.year), set(range(2025, 2036)))
        self.assertTrue((self.panel.reshoring_gain_m >= self.panel.diversification_gain_m - 1e-9).all())
        end = self.panel[self.panel.year == 2035]
        self.assertGreater(end.reshoring_gain_m.sum(), end.diversification_gain_m.sum())

    def test_figures_exist(self):
        for i in range(1, 4):
            matches = list((M8 / "figures").glob(f"fig{i}_*.png"))
            self.assertEqual(len(matches), 1, f"figure {i} missing")
            self.assertGreater(matches[0].stat().st_size, 20_000)


if __name__ == "__main__":
    unittest.main()
