import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "models/m3_skills_mismatch/outputs"


class TestM3Outputs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.country = pd.read_csv(OUT / "country_summary.csv")
        cls.field = pd.read_csv(OUT / "field_panel.csv")
        cls.occ = pd.read_csv(OUT / "occupation_panel.csv")
        cls.global_ = pd.read_csv(OUT / "global_summary.csv")
        cls.scen = pd.read_csv(OUT / "scenario_summary.csv")
        cls.scen_global = pd.read_csv(OUT / "scenario_global.csv")

    def test_coverage(self):
        self.assertEqual(len(self.country), 125)
        self.assertEqual(int(self.country.group.notna().sum()), 40)
        self.assertEqual(len(self.field), 125 * 10)
        self.assertTrue({"USA", "CHN", "IND", "BRA", "NGA", "PHL"}.issubset(set(self.country.iso3)))
        self.assertEqual(self.country.iso3.nunique(), 125)

    def test_graduate_supply_positive(self):
        self.assertTrue((self.country.graduates_total > 0).all())
        self.assertTrue(self.country.graduate_growth_pct.notna().sum() >= 100)

    def test_field_gap_identity(self):
        both = self.field.dropna(subset=["supply_growth_pct", "demand_growth_pct"])
        diff = (both.gap_pp - (both.supply_growth_pct - both.demand_growth_pct)).abs()
        self.assertLess(diff.max(), 1e-6)
        self.assertTrue(self.field.gap_pp.dropna().between(-50, 100).all())

    def test_mismatch_and_overqualification_bounds(self):
        m = self.country.mismatch_share.dropna()
        self.assertTrue(m.between(0, 1).all())
        o = self.country.overqualification_rate.dropna()
        self.assertTrue(o.between(0, 100).all())
        self.assertGreater(len(m), 60)
        self.assertGreater(len(o), 30)

    def test_training_components(self):
        c = self.country.dropna(subset=["training_need_2035_thousands", "overqualified_pool_thousands"])
        self.assertTrue((c.training_need_2035_thousands >= c.declining_jobs_2035_thousands - 1e-6).all())
        diff = (c.training_need_2035_thousands - c.declining_jobs_2035_thousands - c.overqualified_pool_thousands).abs()
        self.assertLess(diff.max(), 1e-6)
        share = c.training_need_2035_thousands / c.employment_latest_thousands * 100
        self.assertLess((share - c.training_need_share_pct).abs().max(), 1e-6)

    def test_bridged_supply_is_flagged(self):
        v = self.country.set_index("iso3").supply_vintage
        self.assertTrue(str(v["BRA"]).startswith("GGR 2012"))
        self.assertTrue(str(v["IRL"]).startswith("GGR 2010"))
        for iso in ["PHL", "NGA", "ARE"]:
            self.assertEqual(v[iso], "income_median_ggr")
        self.assertTrue(self.country.set_index("iso3").loc[["CAN", "NZL", "SAU", "ZAF"], "occ_bridge"].all())

    def test_reallocation_scenarios(self):
        self.assertEqual(self.scen.scenario.nunique(), 4)
        self.assertEqual(len(self.scen), self.scen.iso3.nunique() * 4)
        base = self.scen[self.scen.scenario == "s0_baseline"].set_index("iso3")
        c = self.country.set_index("iso3").loc[base.index]
        self.assertLess((base.mismatch_share - c.mismatch_share).abs().max(), 1e-6)
        g = self.scen_global[self.scen_global.scope == "40 economies"].set_index("scenario")
        self.assertAlmostEqual(g.loc["s0_baseline", "mismatch_share_pct"], 17.713948895002765, places=6)
        self.assertLess(g.loc["s1_rebalance_10", "mismatch_share_pct"], g.loc["s0_baseline", "mismatch_share_pct"])
        self.assertLess(g.loc["s3_rebalance_20", "mismatch_share_pct"], g.loc["s1_rebalance_10", "mismatch_share_pct"])
        self.assertLess(g.loc["s1_rebalance_10", "excess_supply_index"], g.loc["s2_stem_10", "excess_supply_index"])

    def test_global_summary(self):
        self.assertEqual(len(self.global_), 2)
        g = self.global_.set_index("scope").loc["40 economies"]
        self.assertEqual(int(g.countries), 40)
        self.assertEqual(int(g.training_countries), 37)
        self.assertTrue(10 < g.training_need_share_pct < 20)
        self.assertTrue(10 < g.mismatch_share_pct < 25)


if __name__ == "__main__":
    unittest.main()
