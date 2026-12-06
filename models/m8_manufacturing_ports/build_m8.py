#!/usr/bin/env python3
"""M8: manufacturing, ports and China exposure.

For each economy with a consistent UN Comtrade observation, China's share of
merchandise imports is multiplied by manufacturing employment to give the
number of manufacturing jobs in activities exposed to Chinese import
competition. The World Bank Logistics Performance Index measures port and
logistics quality; top-quartile logistics offsets 30% of the exposure because
those economies can diversify sourcing faster.

The 2035 scenarios are partial-equilibrium job transfers:
  - reshoring: China's import share falls 10 points by 2030; each point
    supports 0.30 points of domestic manufacturing employment;
  - diversification: China's share falls 5 points, replaced by other Asian
    suppliers; the domestic employment effect is 0.15 per point;
  - port investment: economies below the median LPI gain 0.3 LPI points and
    0.05% a year extra manufacturing employment, 2026-2035.

All job numbers are millions. This is an exposure and scenario model, not a
general-equilibrium trade model.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
DATA = (HERE / CFG["paths"]["data"]).resolve()
M1 = (HERE / CFG["paths"]["m1_outputs"]).resolve()
OUT = HERE / CFG["paths"]["outputs"]
FIG = HERE / CFG["paths"]["figures"]
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

ISO = list(CFG["countries"])
META = CFG["countries"]
BASE, H = CFG["base_year"], CFG["horizon"]
NAVY, TEAL, ORANGE, GOLD, GREY = "#1f3a5f", "#2a9d8f", "#e76f51", "#e9c46a", "#8d99ae"

ct = pd.read_csv(DATA / "comtrade_china_imports.csv")
lpi = pd.read_csv(DATA / "wdi_lpi.csv")
ilo = pd.read_csv(DATA / "ilostat_manufacturing.csv")
m1 = pd.read_csv(M1 / "country_year_panel.csv")

# ---------------------------------------------------------------- clean
ct = ct.dropna(subset=["imports_total_usd", "imports_china_usd"])
ct = ct[ct.year_total == ct.year_china].copy()
ct["china_import_share"] = ct.imports_china_usd / ct.imports_total_usd
ct = ct[ct.ISO3 != "CHN"]  # China is the source, not a destination of its own imports

lpi = lpi.sort_values("year").groupby("ISO3").tail(1).set_index("ISO3")
lpi["port_score"] = (lpi.lpi - lpi.lpi.min()) / (lpi.lpi.max() - lpi.lpi.min())

ilo = ilo.dropna(subset=["manufacturing_thousands", "employment_total_thousands"])
ilo["manufacturing_share"] = ilo.manufacturing_thousands / ilo.employment_total_thousands
ilo["manufacturing_millions"] = ilo.manufacturing_thousands / 1000

df = ct.merge(ilo[["ISO3", "year", "manufacturing_millions", "manufacturing_share",
                   "employment_total_thousands"]], on="ISO3", how="inner", suffixes=("_trade", "_ilo"))
df = df.merge(lpi[["lpi", "port_score"]], left_on="ISO3", right_index=True, how="left")
df["country"] = df.ISO3.map(lambda x: META[x]["name"])
df["group"] = df.ISO3.map(lambda x: META[x]["group"])

# exposure
df["exposed_jobs_m"] = df.manufacturing_millions * df.china_import_share
df["port_adjusted_exposure_m"] = df.exposed_jobs_m * (1 - CFG["port_exposure_discount"] * df.port_score)

# WAP growth 2025-2035 for baseline manufacturing employment path
wap = m1.pivot_table(index="iso3", columns="year", values="wap_baseline")
df["wap_growth_2025_2035"] = df.ISO3.map(lambda x: (wap.loc[x, H] / wap.loc[x, BASE]) ** (1 / (H - BASE)) - 1)

# ---------------------------------------------------------------- scenarios
rows = []
for _, r in df.iterrows():
    m0 = r.manufacturing_millions
    g = r.wap_growth_2025_2035
    for year in range(BASE, H + 1):
        base_jobs = m0 * (1 + g) ** (year - BASE)
        # reshoring phase-in to 2030
        share_fall = CFG["reshoring_share_fall_pp"] / 100 * min(1.0, max(0, (year - BASE) / 5))
        reshore_gain = m0 * share_fall * CFG["substitution_elasticity_reshoring"]
        div_fall = CFG["diversification_share_fall_pp"] / 100 * min(1.0, max(0, (year - BASE) / 5))
        div_gain = m0 * div_fall * CFG["substitution_elasticity_diversification"]
        port_gain = 0.0
        if pd.notna(r.port_score) and r.port_score < 0.5:
            port_gain = m0 * ((1 + CFG["port_investment_job_effect"] / 100) ** (year - BASE) - 1)
        rows.append({
            "ISO3": r.ISO3, "country": r.country, "group": r.group, "year": year,
            "manufacturing_jobs_m": base_jobs,
            "exposed_jobs_m": base_jobs * r.china_import_share * (1 - CFG["port_exposure_discount"] * (r.port_score if pd.notna(r.port_score) else 0)),
            "reshoring_gain_m": reshore_gain,
            "diversification_gain_m": div_gain,
            "port_investment_gain_m": port_gain,
        })
proj = pd.DataFrame(rows)
proj.to_csv(OUT / "scenario_panel.csv", index=False)

summary = df[["ISO3", "country", "group", "year_total", "china_import_share", "lpi", "port_score",
              "manufacturing_millions", "manufacturing_share", "exposed_jobs_m", "port_adjusted_exposure_m"]].copy()
summary = summary.sort_values("exposed_jobs_m", ascending=False)
summary["exposure_rank"] = range(1, len(summary) + 1)
summary.to_csv(OUT / "country_exposure.csv", index=False)

end = proj[proj.year == H].set_index("ISO3")
summary["manufacturing_2035_m"] = summary.ISO3.map(end.manufacturing_jobs_m)
summary["exposed_2035_m"] = summary.ISO3.map(end.exposed_jobs_m)
summary["reshoring_gain_2035_m"] = summary.ISO3.map(end.reshoring_gain_m)
summary["diversification_gain_2035_m"] = summary.ISO3.map(end.diversification_gain_m)
summary["port_investment_gain_2035_m"] = summary.ISO3.map(end.port_investment_gain_m)
summary.to_csv(OUT / "country_summary.csv", index=False)

# ---------------------------------------------------------------- figures
fig, ax = plt.subplots(figsize=(8, 7))
d = summary.head(20).sort_values("exposed_jobs_m")
ax.barh(d.country, d.exposed_jobs_m, color=NAVY)
ax.set_xlabel("Manufacturing jobs exposed to Chinese import competition (millions)")
ax.set_title("M8. China-exposed manufacturing employment, latest year", loc="left", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig1_exposed_jobs.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 6))
d = summary.dropna(subset=["lpi"])
ax.scatter(d.lpi, d.china_import_share * 100, s=d.manufacturing_millions * 4, color=NAVY, alpha=0.7)
for iso in ["USA", "DEU", "JPN", "MEX", "IND", "VNM", "KOR"]:
    r = d[d.ISO3 == iso]
    if len(r):
        ax.annotate(META[iso]["name"], (r.lpi.iloc[0], r.china_import_share.iloc[0] * 100),
                    xytext=(4, 3), textcoords="offset points", fontsize=8)
ax.set_xlabel("Logistics Performance Index, latest (1-5)")
ax.set_ylabel("China share of merchandise imports (%)")
ax.set_title("M8. Port logistics and China import dependence", loc="left", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig2_ports_china.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 6))
d = summary.head(15).sort_values("exposed_jobs_m")
y = np.arange(len(d))
ax.barh(y - 0.2, d.exposed_jobs_m, height=0.4, color=ORANGE, label="exposed jobs")
ax.barh(y + 0.2, d.reshoring_gain_2035_m, height=0.4, color=TEAL, label="reshoring gain by 2035")
ax.set_yticks(y); ax.set_yticklabels(d.country, fontsize=8)
ax.set_xlabel("Millions of manufacturing jobs")
ax.set_title("M8. Exposure and the reshoring scenario", loc="left", fontsize=11)
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig3_reshoring.png", dpi=180); plt.close(fig)

print("M8 done")
print(summary.head(15)[["country", "year_total", "china_import_share", "lpi", "manufacturing_millions", "exposed_jobs_m", "reshoring_gain_2035_m"]].round(3).to_string(index=False))
print("countries with exposure", len(summary), "total exposed jobs m", round(summary.exposed_jobs_m.sum(), 2))
print("total reshoring gain 2035 m", round(summary.reshoring_gain_2035_m.sum(), 2))
