#!/usr/bin/env python3
"""M7: MSME employment share and middle-class projection.

Observed SME employment and value-added shares come from Eurostat SBS (EU,
2021-2024) and US Census SUSB (2017-2022). China and India enter through
official single-point calibrations. Each country's latest share is projected
to 2035 along its observed trend, with credit-stress and concentration
scenarios that add a further annual decline.

The middle class is defined relatively: the share of the population with
income between 75% and 200% of the national median. Under a log-normal income
distribution this share depends only on the Gini, so the baseline (constant
inequality) holds the share constant while the concentration scenario raises
the Gini by 0.3 points a decade. Median income is projected with the M5
baseline GDP-per-capita path.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import yaml
from statistics import NormalDist

NORM = NormalDist()
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
DATA = (HERE / CFG["paths"]["data"]).resolve()
M5 = (HERE / CFG["paths"]["m5_outputs"]).resolve()
OUT = HERE / CFG["paths"]["outputs"]
FIG = HERE / CFG["paths"]["figures"]
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

ISO = list(CFG["countries"])
META = CFG["countries"]
BASE, H = CFG["base_year"], CFG["msme_horizon"]
MC_H = CFG["middle_class_horizon"]
NAVY, TEAL, ORANGE, GOLD, GREY = "#1f3a5f", "#2a9d8f", "#e76f51", "#e9c46a", "#8d99ae"

euro = pd.read_csv(DATA / "eurostat_sbs_size.csv")
us = pd.read_csv(DATA / "susb_us.csv")
pip = pd.read_csv(DATA / "pip_40.csv")
cal = pd.read_csv(DATA / "calibration_points.csv")

SME_SIZES = ["0-9", "10-19", "20-49", "50-249"]

# ---------------------------------------------------------------- observed shares
rows = []
for (iso, year), g in euro.groupby(["ISO3", "time"]):
    emp = g[g.indicator == "employment"].set_index("size_emp").value
    va = g[g.indicator == "value_added_meur"].set_index("size_emp").value
    if "TOTAL" not in emp or not all(s in emp for s in SME_SIZES):
        continue
    sme = emp[SME_SIZES].sum()
    rows.append({
        "ISO3": iso, "year": int(year),
        "sme_employment_share": sme / emp["TOTAL"],
        "sme_value_added_share": va[SME_SIZES].sum() / va["TOTAL"] if "TOTAL" in va and all(s in va for s in SME_SIZES) else np.nan,
        "source": "Eurostat SBS (sbs_sc_ovw)",
        "definition": "SME <250 employees",
    })
for _, r in us.iterrows():
    rows.append({
        "ISO3": "USA", "year": int(r.year),
        "sme_employment_share": r.sme_employment_share,
        "sme_value_added_share": np.nan,
        "source": "US Census SUSB",
        "definition": "SME <500 employees",
    })
for _, r in cal.iterrows():
    rows.append({
        "ISO3": r.ISO3, "year": int(r.year),
        "sme_employment_share": r.sme_employment_share,
        "sme_value_added_share": r.sme_value_added_share,
        "source": r.source, "definition": r.basis,
    })
obs = pd.DataFrame(rows).sort_values(["ISO3", "year"])
obs.to_csv(OUT / "msme_observed.csv", index=False)

# ---------------------------------------------------------------- trends and projection
trends = {}
for iso, g in obs.groupby("ISO3"):
    g = g.dropna(subset=["sme_employment_share"])
    if len(g) >= 2 and g.year.nunique() >= 2:
        slope = np.polyfit(g.year, g.sme_employment_share, 1)[0]
        slope = float(np.clip(slope, -CFG["trend_cap_pp"] / 100, CFG["trend_cap_pp"] / 100))
    else:
        slope = 0.0
    latest = g.sort_values("year").iloc[-1]
    trends[iso] = {
        "latest_year": int(latest.year), "latest_share": float(latest.sme_employment_share),
        "trend_pp_per_year": slope * 100, "n_obs": int(len(g)),
        "source": latest.source, "definition": latest.definition,
    }

proj = []
for iso in ISO:
    if iso not in trends:
        continue
    t = trends[iso]
    for scen in ["baseline", "credit_stress", "concentration"]:
        for year in range(BASE, H + 1):
            dt = year - BASE
            v = t["latest_share"] + t["trend_pp_per_year"] / 100 * (year - t["latest_year"])
            if scen == "credit_stress":
                v -= CFG["credit_stress_extra_pp"] / 100 * min(dt, 6) + 0.10 / 100 * max(0, dt - 6)
            elif scen == "concentration":
                v -= CFG["concentration_extra_pp"] / 100 * dt
            v = float(np.clip(v, 0.02, 0.95))
            proj.append({"ISO3": iso, "country": META[iso]["name"], "group": META[iso]["group"],
                         "year": year, "scenario": scen, "sme_employment_share": v})
proj = pd.DataFrame(proj)
proj.to_csv(OUT / "msme_projection.csv", index=False)

# ---------------------------------------------------------------- middle class
m5 = pd.read_csv(M5 / "country_year_panel.csv")
m5b = m5[m5.scenario == "baseline"].set_index(["iso3", "year"]).gdp_per_capita_constant_2015_usd


def sigma_from_gini(g):
    return np.sqrt(2) * NORM.inv_cdf((g + 1) / 2)


def mc_share(gini, lo=CFG["middle_class_lower"], hi=CFG["middle_class_upper"]):
    s = sigma_from_gini(gini)
    return NORM.cdf(np.log(hi) / s) - NORM.cdf(np.log(lo) / s)


mc_rows = []
for _, r in pip.iterrows():
    iso = r.ISO3
    if iso not in META or iso not in set(m5.iso3):
        continue
    gini = float(r.gini)
    try:
        g25 = m5b.loc[(iso, BASE)]
        g55 = m5b.loc[(iso, MC_H)]
    except KeyError:
        continue
    growth = (g55 / g25) ** (1 / (MC_H - BASE)) - 1
    median_2055 = float(r["median"]) * (1 + growth) ** (MC_H - BASE)
    for scen, dg in [("baseline", 0.0), ("credit_stress", CFG["gini_rise_credit"] / 100 * (MC_H - BASE) / 10),
                     ("concentration", CFG["gini_rise_per_decade"] / 100 * (MC_H - BASE) / 10)]:
        mc_rows.append({
            "ISO3": iso, "country": META[iso]["name"], "group": META[iso]["group"],
            "pip_year": int(r.year), "gini_2025": gini, "gini_2055": min(0.95, gini + dg),
            "median_2025_ppp_day": float(r["median"]), "median_2055_ppp_day": median_2055,
            "median_growth_pa": growth, "scenario": scen,
            "middle_class_2025": mc_share(gini), "middle_class_2055": mc_share(min(0.95, gini + dg)),
        })
mc = pd.DataFrame(mc_rows)
mc.to_csv(OUT / "middle_class.csv", index=False)

# ---------------------------------------------------------------- summaries
latest = obs.sort_values("year").groupby("ISO3").tail(1).set_index("ISO3")
summ = []
for iso in ISO:
    if iso not in trends:
        continue
    p = proj[(proj.ISO3 == iso) & (proj.year == H)].set_index("scenario").sme_employment_share
    m = mc[(mc.ISO3 == iso) & (mc.scenario == "baseline")]
    mc_conc = mc[(mc.ISO3 == iso) & (mc.scenario == "concentration")]
    summ.append({
        "ISO3": iso, "country": META[iso]["name"], "group": META[iso]["group"],
        "latest_year": trends[iso]["latest_year"], "sme_share_latest": trends[iso]["latest_share"],
        "trend_pp_per_year": trends[iso]["trend_pp_per_year"],
        "sme_2035_baseline": p.get("baseline", np.nan),
        "sme_2035_credit": p.get("credit_stress", np.nan),
        "sme_2035_concentration": p.get("concentration", np.nan),
        "middle_class_2025": m.middle_class_2025.iloc[0] if len(m) else np.nan,
        "middle_class_2055_baseline": m.middle_class_2055.iloc[0] if len(m) else np.nan,
        "middle_class_2055_concentration": mc_conc.middle_class_2055.iloc[0] if len(mc_conc) else np.nan,
        "median_ppp_2025": m.median_2025_ppp_day.iloc[0] if len(m) else np.nan,
        "median_ppp_2055": m.median_2055_ppp_day.iloc[0] if len(m) else np.nan,
        "definition": trends[iso]["definition"],
    })
summ = pd.DataFrame(summ).sort_values("sme_share_latest", ascending=False)
summ.to_csv(OUT / "country_summary.csv", index=False)

# ---------------------------------------------------------------- figures
fig, ax = plt.subplots(figsize=(9, 6))
for iso in ["DEU", "FRA", "ITA", "ESP", "POL", "USA"]:
    d = obs[(obs.ISO3 == iso)].sort_values("year")
    if len(d):
        ax.plot(d.year, d.sme_employment_share * 100, marker="o", ms=3, lw=1.4, label=META[iso]["name"])
ax.set_title("M7. SME employment share, observed", loc="left", fontsize=11)
ax.set_ylabel("% of total employment")
ax.legend(frameon=False, fontsize=8, ncol=2)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig1_sme_observed.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 6))
d = summ.dropna(subset=["sme_2035_baseline"]).sort_values("sme_2035_baseline")
y = np.arange(len(d))
ax.scatter(d.sme_2035_baseline * 100, y, color=NAVY, label="baseline", s=22)
ax.scatter(d.sme_2035_credit * 100, y, color=ORANGE, label="credit stress", s=18)
ax.scatter(d.sme_2035_concentration * 100, y, color=GOLD, label="concentration", s=14)
ax.set_yticks(y); ax.set_yticklabels(d.country, fontsize=7)
ax.set_xlabel("SME employment share in 2035 (%)")
ax.set_title("M7. SME employment share in 2035 under three scenarios", loc="left", fontsize=11)
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig2_sme_2035.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 6))
d = mc[mc.scenario.isin(["baseline", "concentration"])].pivot_table(index="ISO3", columns="scenario", values="middle_class_2055")
d = d.dropna().sort_values("baseline")
y = np.arange(len(d))
ax.scatter(d.baseline * 100, y, color=NAVY, label="baseline (constant Gini)", s=20)
ax.scatter(d.concentration * 100, y, color=ORANGE, label="concentration (+2 Gini points/decade)", s=18)
ax.set_yticks(y); ax.set_yticklabels([META[i]["name"] for i in d.index], fontsize=6)
ax.set_xlabel("Middle-class share in 2055 (%)")
ax.set_title("M7. Relative middle class in 2055: 75-200% of median", loc="left", fontsize=11)
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig3_middle_class.png", dpi=180); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 6))
d = summ.dropna(subset=["middle_class_2025", "sme_share_latest"])
ax.scatter(d.sme_share_latest * 100, d.middle_class_2025 * 100, s=26, color=NAVY)
for iso in ["CHN", "IND", "USA", "DEU", "BRA", "ZAF"]:
    r = d[d.ISO3 == iso]
    if len(r):
        ax.annotate(META[iso]["name"], (r.sme_share_latest.iloc[0] * 100, r.middle_class_2025.iloc[0] * 100),
                    xytext=(4, 3), textcoords="offset points", fontsize=8)
ax.set_xlabel("SME employment share, latest (%)")
ax.set_ylabel("Middle-class share, latest (%)")
ax.set_title("M7. SME employment and the relative middle class", loc="left", fontsize=11)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig(FIG / "fig4_sme_middle_class.png", dpi=180); plt.close(fig)

print("M7 done")
print(summ.head(10)[["country", "latest_year", "sme_share_latest", "trend_pp_per_year", "sme_2035_baseline", "middle_class_2025"]].round(3).to_string(index=False))
print("countries with SME data", len(summ), "with PIP", mc.ISO3.nunique())
print("US 2035 baseline/credit/concentration", summ[summ.ISO3 == "USA"][["sme_2035_baseline", "sme_2035_credit", "sme_2035_concentration"]].round(3).to_dict("records"))
print("China/India middle class", summ[summ.ISO3.isin(["CHN", "IND"])][["ISO3", "middle_class_2025", "middle_class_2055_baseline", "middle_class_2055_concentration"]].round(3).to_dict("records"))
