#!/usr/bin/env python3
"""M5: GDP and GDP-per-capita projections for the top 40 economies, 2025-2055.

Method
------
1. Levels: WDI real GDP (constant 2015 US$) in 2024, advanced by the IMF WEO
   October 2026 real growth rate for 2025. The WEO forecast carries GDP growth
   through 2031.
2. After 2031, growth accounting: g_Y = g_A + alpha*g_K + (1-alpha)*g_L.
   Labour input grows with the working-age population from M1 (baseline, zero
   migration, low fertility, high migration). Capital deepening contributes
   alpha*g_K with g_K falling from 0.6% to 0.2% a year by 2055. TFP growth
   starts at 65% of each country's 2015-2024 GDP-per-working-age-person growth
   (capital share 0.35) and converges linearly to 1.0% by 2040.
3. Population denominators use WPP 2024 total population. Migration scenarios
   scale total population by the ratio of their working-age path to the
   baseline path, so migrants carry the baseline working-age share.
4. Fiscal pressure is the rise in age-related spending from 2025 to 2055:
   elasticity (percentage points of GDP per point of old-age dependency) times
   the change in the old-age dependency ratio, central 0.08, bounds 0.05-0.12.

All GDP values are constant 2015 US dollars; population is in thousands.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
DATA = (HERE / CFG["paths"]["data"]).resolve()
M1 = (HERE / CFG["paths"]["m1_outputs"]).resolve()
WPP = (HERE / CFG["paths"]["wpp"]).resolve()
OUT = HERE / CFG["paths"]["outputs"]
FIG = HERE / CFG["paths"]["figures"]
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

ISO = list(CFG["countries"])
META = CFG["countries"]
BASE, HORIZON, WEO_END = CFG["base_year"], CFG["horizon"], CFG["weo_last_forecast"]
ALPHA = CFG["capital_share"]
LAMBDA = CFG["capital_labour_adjustment"]
SCENARIOS = ["baseline", "zero", "low", "high"]
NAVY, TEAL, ORANGE, GOLD, GREY = "#1f3a5f", "#2a9d8f", "#e76f51", "#e9c46a", "#8d99ae"
COL = {"baseline": NAVY, "zero": ORANGE, "low": GOLD, "high": TEAL}

# ---------------------------------------------------------------- load
wdi = pd.read_csv(DATA / "wdi_gdp_40.csv")
weo = pd.read_csv(DATA / "imf_weo_2026_40.csv")
m1 = pd.read_csv(M1 / "country_year_panel.csv")
m1s = pd.read_csv(M1 / "country_summary_2055.csv").set_index("iso3")
wpp = pd.read_csv(WPP / "wpp2024_pop_age5_medium_40.csv")
wppi = pd.read_csv(WPP / "wpp2024_indicators_medium_40.csv")

for d in (wdi, weo):
    assert set(d.ISO3.unique()) <= set(ISO), "unexpected country in downloads"
assert set(m1.iso3.unique()) == set(ISO), "M1 panel country list differs"


def wide(df, name):
    return df[df.indicator == name].pivot_table(index="ISO3", columns="year", values="value")


gdp = wide(wdi, "gdp_constant_2015_usd")
gdp_pc_wdi = wide(wdi, "gdp_per_capita_constant_2015_usd")
growth = wide(weo, "real_gdp_growth_pct")
fiscal = wide(weo, "fiscal_balance_pct_gdp")
debt = wide(weo, "public_debt_pct_gdp")

# WPP working-age population 2015 and 2024 for the historical productivity trend
wa = wpp[(wpp.AgeGrpStart >= 15) & (wpp.AgeGrpStart < 65)]
wa = wa.groupby(["ISO3", "Time"]).PopTotal.sum().unstack()
total = wppi.pivot_table(index="ISO3", columns="Time", values="TPopulation1July")

years = list(range(BASE, HORIZON + 1))
dep = {s: m1.pivot_table(index="iso3", columns="year", values=f"dep_{s}") for s in ["baseline", "zero", "low"]}
wap = {s: m1.pivot_table(index="iso3", columns="year", values=f"wap_{s}") for s in ["baseline", "zero", "low"]}

# High-migration path: scale the baseline WAP path so that the 2055 value
# matches M1's constructed high-migration scenario, with a linear ramp.
ratio_high = (m1s["wap_2055_high"] / m1s["wap_2055_baseline"]).reindex(ISO)
wap["high"] = pd.DataFrame(index=ISO, columns=years, dtype=float)
dep["high"] = pd.DataFrame(index=ISO, columns=years, dtype=float)
for iso in ISO:
    ramp = np.array([(y - BASE) / (HORIZON - BASE) for y in years])
    wap["high"].loc[iso] = wap["baseline"].loc[iso, years].values * (1 + (ratio_high[iso] - 1) * ramp)
    dep["high"].loc[iso] = dep["baseline"].loc[iso, BASE] + (m1s.loc[iso, "dep_2055_high"] - dep["baseline"].loc[iso, BASE]) * ramp

# ---------------------------------------------------------------- TFP calibration
rows = []
tfp0 = {}
for iso in ISO:
    g_lp = ((gdp.loc[iso, 2024] / wa.loc[iso, 2024]) / (gdp.loc[iso, 2015] / wa.loc[iso, 2015])) ** (1 / 9) - 1
    tfp0[iso] = float(np.clip((1 - ALPHA) * g_lp, CFG["tfp_floor"], CFG["tfp_ceiling"]))
    rows.append({"iso3": iso, "gdp_per_wap_growth_2015_2024": g_lp, "tfp_start": tfp0[iso]})

tfp_rows = []
for iso in ISO:
    for y in years:
        if y <= 2030:
            t = 0.0
        else:
            t = min(1.0, (y - 2030) / 10)
        tfp_rows.append({"iso3": iso, "year": y, "tfp_growth": tfp0[iso] + (CFG["target_tfp_2040"] - tfp0[iso]) * t})
tfp = pd.DataFrame(tfp_rows).pivot(index="iso3", columns="year", values="tfp_growth")


def deepening(y):
    if y <= 2030:
        return CFG["capital_deepening_2030"]
    t = min(1.0, (y - 2030) / 25)
    return CFG["capital_deepening_2030"] + (CFG["capital_deepening_2055"] - CFG["capital_deepening_2030"]) * t


# ---------------------------------------------------------------- project
panel = []
for iso in ISO:
    g2025 = growth.loc[iso, 2025] / 100
    gdp_path = {BASE: gdp.loc[iso, 2024] * (1 + g2025)}
    for y in range(BASE + 1, HORIZON + 1):
        if y <= WEO_END:
            g = growth.loc[iso, y] / 100
        else:
            g_wap = (wap["baseline"].loc[iso, y] / wap["baseline"].loc[iso, y - 1]) - 1
            g = tfp.loc[iso, y] + ALPHA * deepening(y) + (1 - ALPHA + ALPHA * LAMBDA) * g_wap
        gdp_path[y] = gdp_path[y - 1] * (1 + g)

    for scen in SCENARIOS:
        # WAP path and population denominator
        w = wap[scen].loc[iso, years].values
        pop_base = total.loc[iso, years].values
        if scen == "baseline":
            pop = pop_base.copy()
        elif scen == "high":
            pop = pop_base * (w / wap["baseline"].loc[iso, years].values)
        else:
            pop = pop_base * (w / wap["baseline"].loc[iso, years].values)

        for i, y in enumerate(years):
            if scen == "baseline" or y == BASE:
                g = gdp_path[y] / gdp_path[y - 1] - 1 if y > BASE else np.nan
            else:
                # non-baseline scenarios share the WEO path to 2031 and diverge
                # through the labour-input term after that
                g = np.nan
            panel.append({
                "iso3": iso, "country": META[iso]["name"], "group": META[iso]["group"],
                "year": y, "scenario": scen, "gdp_constant_2015_usd": gdp_path[y],
                "population_thousands": pop[i], "wap_thousands": w[i],
                "gdp_per_capita_constant_2015_usd": gdp_path[y] / (pop[i] * 1000),
                "old_age_dependency": dep[scen].loc[iso, y],
                "tfp_growth": tfp.loc[iso, y] if scen == "baseline" else np.nan,
            })

panel = pd.DataFrame(panel)

# Scenario-specific GDP after 2031: rebuild with scenario labour input
# (the baseline loop above only produced one GDP path).
for iso in ISO:
    base_path = panel[(panel.iso3 == iso) & (panel.scenario == "baseline")].set_index("year").gdp_constant_2015_usd
    for scen in ["zero", "low", "high"]:
        path = {BASE: base_path[BASE]}
        for y in range(BASE + 1, HORIZON + 1):
            if y <= WEO_END:
                g = growth.loc[iso, y] / 100
            else:
                g_wap = (wap[scen].loc[iso, y] / wap[scen].loc[iso, y - 1]) - 1
                g = tfp.loc[iso, y] + ALPHA * deepening(y) + (1 - ALPHA + ALPHA * LAMBDA) * g_wap
            path[y] = path[y - 1] * (1 + g)
        mask = (panel.iso3 == iso) & (panel.scenario == scen)
        panel.loc[mask, "gdp_constant_2015_usd"] = panel.loc[mask, "year"].map(path)
        panel.loc[mask, "gdp_per_capita_constant_2015_usd"] = (
            panel.loc[mask, "gdp_constant_2015_usd"] / (panel.loc[mask, "population_thousands"] * 1000)
        )

panel["gdp_growth_pct"] = panel.groupby(["iso3", "scenario"]).gdp_constant_2015_usd.pct_change() * 100
panel["gdp_pc_growth_pct"] = panel.groupby(["iso3", "scenario"]).gdp_per_capita_constant_2015_usd.pct_change() * 100
panel.to_csv(OUT / "country_year_panel.csv", index=False)

# ---------------------------------------------------------------- summaries
b = panel[panel.scenario == "baseline"]
first = b[b.year == BASE].set_index("iso3")
last = b[b.year == HORIZON].set_index("iso3")
summary = pd.DataFrame({
    "country": [META[i]["name"] for i in ISO],
    "group": [META[i]["group"] for i in ISO],
    "gdp_2025_bn": first.gdp_constant_2015_usd / 1e9,
    "gdp_2055_bn": last.gdp_constant_2015_usd / 1e9,
    "gdp_cagr_2025_2055": (last.gdp_constant_2015_usd / first.gdp_constant_2015_usd) ** (1 / 30) - 1,
    "gdp_pc_2025": first.gdp_per_capita_constant_2015_usd,
    "gdp_pc_2055": last.gdp_per_capita_constant_2015_usd,
    "gdp_pc_cagr_2025_2055": (last.gdp_per_capita_constant_2015_usd / first.gdp_per_capita_constant_2015_usd) ** (1 / 30) - 1,
    "dep_2025": first.old_age_dependency,
    "dep_2055": last.old_age_dependency,
    "dep_change": last.old_age_dependency - first.old_age_dependency,
    "tfp_start": [tfp0[i] for i in ISO],
}, index=ISO)
summary["rank_gdp_2025"] = summary.gdp_2025_bn.rank(ascending=False).astype(int)
summary["rank_gdp_2055"] = summary.gdp_2055_bn.rank(ascending=False).astype(int)
summary["share_40_2025"] = summary.gdp_2025_bn / summary.gdp_2025_bn.sum()
summary["share_40_2055"] = summary.gdp_2055_bn / summary.gdp_2055_bn.sum()
for lab, e in [("central", CFG["spend_elasticity"]), ("low", CFG["spend_elasticity_bounds"][0]), ("high", CFG["spend_elasticity_bounds"][1])]:
    summary[f"fiscal_pressure_{lab}_pct_gdp"] = e * summary.dep_change
summary = summary.sort_values("gdp_2055_bn", ascending=False)
summary.index.name = "iso3"
summary.to_csv(OUT / "country_summary_2055.csv")

# scenario summary by group
sc = []
for scen in SCENARIOS:
    d = panel[panel.scenario == scen]
    for grp, g in d.groupby("group"):
        a = g[g.year == BASE]
        z = g[g.year == HORIZON]
        sc.append({
            "scenario": scen, "group": grp,
            "gdp_2025_bn": a.gdp_constant_2015_usd.sum() / 1e9,
            "gdp_2055_bn": z.gdp_constant_2015_usd.sum() / 1e9,
            "gdp_cagr_2025_2055": (z.gdp_constant_2015_usd.sum() / a.gdp_constant_2015_usd.sum()) ** (1 / 30) - 1,
            "gdp_pc_2025": a.gdp_constant_2015_usd.sum() / (a.population_thousands.sum() * 1000),
            "gdp_pc_2055": z.gdp_constant_2015_usd.sum() / (z.population_thousands.sum() * 1000),
            "dep_2055": z.old_age_dependency.mean(),
        })
pd.DataFrame(sc).to_csv(OUT / "scenario_summary.csv", index=False)

# fiscal pressure table
fp = summary[["country", "group", "dep_2025", "dep_2055", "dep_change",
              "fiscal_pressure_low_pct_gdp", "fiscal_pressure_central_pct_gdp", "fiscal_pressure_high_pct_gdp"]].copy()
fp.insert(0, "iso3", fp.index)
fp["fiscal_balance_2025_pct_gdp"] = fiscal.reindex(ISO)[2025]
fp["public_debt_2025_pct_gdp"] = debt.reindex(ISO)[2025]
fp.to_csv(OUT / "fiscal_pressure.csv", index=False)

# ---------------------------------------------------------------- figures
top10 = summary.head(10).index.tolist()

fig, ax = plt.subplots(figsize=(9, 6))
for iso in top10:
    d = b[b.iso3 == iso].set_index("year")
    ax.plot(d.index, d.gdp_per_capita_constant_2015_usd / 1000, color=COL["baseline"], lw=1.6)
    ax.annotate(META[iso]["name"], (HORIZON, d.gdp_per_capita_constant_2015_usd.iloc[-1] / 1000),
                xytext=(4, 0), textcoords="offset points", fontsize=8, va="center")
ax.set_title("M5. GDP per capita, baseline scenario, top 10 economies by 2055 GDP", loc="left", fontsize=11)
ax.set_ylabel("Constant 2015 US$ thousands")
ax.set_xlim(BASE, HORIZON + 8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig1_gdp_pc_paths.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 6))
sh = summary[["country", "share_40_2025", "share_40_2055"]].copy()
sh["diff"] = (sh.share_40_2055 - sh.share_40_2025) * 100
sh = sh.sort_values("diff")
colors = [TEAL if x > 0 else ORANGE for x in sh["diff"]]
ax.barh(sh.country, sh["diff"], color=colors)
ax.axvline(0, color="black", lw=0.8)
ax.set_title("M5. Change in share of the top-40 GDP, 2025 to 2055 (percentage points)", loc="left", fontsize=11)
ax.set_xlabel("Percentage points")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig2_share_shift.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 6))
ax.scatter(summary.dep_change, summary.gdp_pc_cagr_2025_2055 * 100, s=28, color=NAVY)
for iso in summary.index:
    if iso in ["CHN", "IND", "USA", "JPN", "DEU", "KOR", "NGA", "BRA"]:
        ax.annotate(META[iso]["name"], (summary.loc[iso, "dep_change"], summary.loc[iso, "gdp_pc_cagr_2025_2055"] * 100),
                    xytext=(4, 3), textcoords="offset points", fontsize=8)
ax.set_xlabel("Change in old-age dependency, 2025-2055 (percentage points)")
ax.set_ylabel("GDP per capita growth, 2025-2055 (% a year)")
ax.set_title("M5. Ageing and per-capita growth, baseline", loc="left", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig3_ageing_growth.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 6))
f = summary.sort_values("fiscal_pressure_central_pct_gdp", ascending=True)
ax.barh(f.country, f.fiscal_pressure_central_pct_gdp, color=NAVY, label="central")
ax.errorbar(f.fiscal_pressure_central_pct_gdp, np.arange(len(f)),
            xerr=[f.fiscal_pressure_central_pct_gdp - f.fiscal_pressure_low_pct_gdp,
                  f.fiscal_pressure_high_pct_gdp - f.fiscal_pressure_central_pct_gdp],
            fmt="none", ecolor=GREY, lw=1)
ax.set_title("M5. Age-related spending pressure by 2055 (% of GDP)", loc="left", fontsize=11)
ax.set_xlabel("Percentage points of GDP")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig4_fiscal_pressure.png", dpi=180); plt.close(fig)

fig, axes = plt.subplots(1, 3, figsize=(13, 5), sharey=False)
for ax, iso in zip(axes, ["USA", "CHN", "IND"]):
    for scen in SCENARIOS:
        d = panel[(panel.iso3 == iso) & (panel.scenario == scen)].set_index("year")
        ax.plot(d.index, d.gdp_per_capita_constant_2015_usd / 1000, color=COL[scen], lw=1.5, label=scen)
    ax.set_title(META[iso]["name"], loc="left", fontsize=10)
    ax.set_xlabel("Year"); ax.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("GDP per capita, constant 2015 US$ thousands")
axes[0].legend(frameon=False, fontsize=8)
fig.suptitle("M5. Migration and fertility scenarios: GDP per capita", x=0.01, ha="left", fontsize=11)
fig.tight_layout(); fig.savefig(FIG / "fig5_scenario_bands.png", dpi=180); plt.close(fig)

print("M5 done")
print(summary.head(12)[["country", "gdp_2025_bn", "gdp_2055_bn", "gdp_cagr_2025_2055", "gdp_pc_2055", "dep_change"]].round(2).to_string())
print("40-country GDP 2025-2055 CAGR", round(((summary.gdp_2055_bn.sum() / summary.gdp_2025_bn.sum()) ** (1 / 30) - 1) * 100, 2), "%")
print("China share 2025/2055", round(summary.loc["CHN", "share_40_2025"] * 100, 1), round(summary.loc["CHN", "share_40_2055"] * 100, 1))
print("India share 2025/2055", round(summary.loc["IND", "share_40_2025"] * 100, 1), round(summary.loc["IND", "share_40_2055"] * 100, 1))
