"""M2 - AI task exposure and occupational demand for the top 40 economies.

The model combines the ILOSTAT generative-AI exposure gradients (employment by
exposure class, 2024) with the M5 working-age population paths (2025-2055).
Countries with a direct ILOSTAT gradient are modelled from their own
employment structure. Countries without one - including China and the United
States - receive the weighted average exposure of their World Bank income
group, and are flagged as bridged observations.

The scenario block is deliberately transparent: exposure is time-invariant,
adoption follows a linear path, and the employment effect is the difference
between an augmentation term and a displacement term. It is a conditional
projection, not a forecast.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import yaml
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
GAI_PATH = (HERE / CFG["paths"]["gai"]).resolve()
M5_PATH = (HERE / CFG["paths"]["m5_panel"]).resolve()
OUT = HERE / CFG["paths"]["outputs"]
FIG = HERE / CFG["paths"]["figures"]
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

ISO = list(CFG["countries"])
META = CFG["countries"]
BASE, HORIZON = CFG["base_year"], CFG["horizon"]
YEARS = list(range(BASE, HORIZON + 1))
TASK_SHARE = CFG["task_share"]
NONEX_GAIN = CFG["non_exposed_gain"]
SCEN = CFG["scenarios"]
SCEN_IDS = list(SCEN)

NAVY, TEAL, ORANGE, GOLD, GREY = "#1f3a5f", "#2a9d8f", "#e76f51", "#e9c46a", "#8d99ae"
GROUP_COL = {"G7": NAVY, "Other advanced": TEAL, "Emerging": ORANGE}

# ---------------------------------------------------------------- exposure
gai = pd.read_csv(GAI_PATH)
gai = gai[(gai.sex == "SEX_T") & (gai.period == 2024)
          & (gai.classif1.str.startswith("GAI_GRADIENT"))]
grad = gai.pivot_table(index="ref_area", columns="classif1", values="value", aggfunc="sum")
needed = [f"GAI_GRADIENT_{i}" for i in range(1, 6)] + ["GAI_GRADIENT_TOTAL"]
missing = [c for c in needed if c not in grad.columns]
assert not missing, f"missing GAI classes: {missing}"
grad = grad[needed].fillna(0.0)
total = grad["GAI_GRADIENT_TOTAL"]
assert (total > 0).all(), "non-positive total employment in GAI data"
# GAI_GRADIENT_X is the no-exposure/unclassified residual; total employment is
# the correct denominator for the share of all jobs in the top two gradients.
exposure = (grad["GAI_GRADIENT_4"] + grad["GAI_GRADIENT_5"]) / total
intensity = sum(i * grad[f"GAI_GRADIENT_{i}"] for i in range(1, 6)) / (5 * total)
direct = set(grad.index) & set(ISO)

# ---------------------------------------------------------------- M5 paths
m5 = pd.read_csv(M5_PATH)
base = m5[(m5.scenario == "baseline") & (m5.year == BASE)].set_index("iso3")
end = m5[(m5.scenario == "baseline") & (m5.year == HORIZON)].set_index("iso3")
assert set(base.index) == set(ISO), "M5 country list differs from M2 config"
wap25 = base["wap_thousands"]
wap55 = end["wap_thousands"]
gdp_pc25 = base["gdp_per_capita_constant_2015_usd"]

# weighted income-group averages from directly observed countries
income_groups = ["HIC", "UMIC", "LMIC"]
group_stats = {}
for ig in income_groups:
    members = [c for c in ISO if META[c]["income_group"] == ig and c in direct]
    assert members, f"no direct observations for income group {ig}"
    w = total[members]
    group_stats[ig] = {
        "n": len(members),
        "exposure": float((exposure[members] * w).sum() / w.sum()),
        "intensity": float((intensity[members] * w).sum() / w.sum()),
        "employment_rate": float(total[members].sum() / wap25[members].sum()),
    }

rows = []
for iso in ISO:
    if iso in direct:
        e = float(exposure[iso])
        x = float(intensity[iso])
        emp25 = float(total[iso]) / 1000.0
        bridge = False
        source = "ILOSTAT GAI 2024"
    else:
        st = group_stats[META[iso]["income_group"]]
        e, x = st["exposure"], st["intensity"]
        emp25 = float(wap25[iso] * st["employment_rate"]) / 1000.0
        bridge = True
        source = f"income-group bridge ({META[iso]['income_group']})"
    rows.append({
        "iso3": iso,
        "country": META[iso]["name"],
        "group": META[iso]["group"],
        "income_group": META[iso]["income_group"],
        "bridge": bridge,
        "exposure_source": source,
        "exposure_share": e,
        "exposure_intensity": x,
        "employment_2025_m": emp25,
        "wap_2025_m": float(wap25[iso]) / 1000.0,
        "wap_2055_m": float(wap55[iso]) / 1000.0,
        "gdp_per_capita_2025": float(gdp_pc25[iso]),
    })
country = pd.DataFrame(rows).set_index("iso3")
country["employment_2055_baseline_m"] = (
    country["employment_2025_m"] * country["wap_2055_m"] / country["wap_2025_m"]
)

# ---------------------------------------------------------------- project
panel = []
for iso in ISO:
    c = country.loc[iso]
    wap_path = np.array([float(m5[(m5.iso3 == iso) & (m5.scenario == "baseline")
                                & (m5.year == y)]["wap_thousands"].iloc[0]) for y in YEARS])
    base_emp = c["employment_2025_m"] * wap_path / wap_path[0]
    for sid in SCEN_IDS:
        p = SCEN[sid]
        a0, a1 = p["adoption_start"], p["adoption_end"]
        s, g = p["substitution"], p["augmentation"]
        for i, y in enumerate(YEARS):
            a = a0 + (a1 - a0) * (y - BASE) / (HORIZON - BASE)
            a_eff = max(0.0, a - a0)
            task_exp = c["exposure_share"] * TASK_SHARE
            displaced = task_exp * a_eff * s
            augmented = task_exp * a_eff * g + (1 - c["exposure_share"]) * a_eff * NONEX_GAIN
            net = augmented - displaced
            emp = base_emp[i] * (1 + net)
            panel.append({
                "iso3": iso,
                "country": c["country"],
                "year": y,
                "scenario": sid,
                "employment_index": emp / base_emp[0] * 100,
                "employment_m": emp,
                "displaced_m": base_emp[i] * displaced,
                "augmented_m": base_emp[i] * augmented,
                "adoption": a_eff,
            })

panel = pd.DataFrame(panel)
panel.to_csv(OUT / "scenario_panel.csv", index=False)

# ---------------------------------------------------------------- summaries
for sid in SCEN_IDS:
    s = panel[(panel.scenario == sid) & (panel.year == HORIZON)].set_index("iso3")
    country[f"employment_2055_{sid}_m"] = s["employment_m"]
    country[f"net_change_{sid}_pct"] = (s["employment_m"] / country["employment_2055_baseline_m"] - 1) * 100

country = country.reset_index()
country.to_csv(OUT / "country_summary.csv", index=False)

# group summaries by income group and by M5 group
grows = []
for kind, col in [("income_group", "income_group"), ("m5_group", "group")]:
    for name, d in country.groupby(col):
        grows.append({
            "group_type": kind,
            "group": name,
            "n_countries": len(d),
            "n_direct": int((~d.bridge).sum()),
            "n_bridge": int(d.bridge.sum()),
            "exposure_share": np.average(d.exposure_share, weights=d.employment_2025_m),
            "employment_2025_m": d.employment_2025_m.sum(),
            "employment_2055_baseline_m": d.employment_2055_baseline_m.sum(),
            "employment_2055_s1_m": d.employment_2055_s1_baseline_m.sum(),
            "employment_2055_s2_m": d.employment_2055_s2_accelerated_m.sum(),
            "net_change_s1_m": d.employment_2055_s1_baseline_m.sum() - d.employment_2055_baseline_m.sum(),
            "net_change_s1_pct": (d.employment_2055_s1_baseline_m.sum() / d.employment_2055_baseline_m.sum() - 1) * 100,
        })
pd.DataFrame(grows).to_csv(OUT / "group_summary.csv", index=False)

glob = {
    "n_countries": len(country),
    "n_direct": int((~country.bridge).sum()),
    "n_bridge": int(country.bridge.sum()),
    "employment_2025_m": country.employment_2025_m.sum(),
    "employment_2055_baseline_m": country.employment_2055_baseline_m.sum(),
}
for sid in SCEN_IDS:
    glob[f"employment_2055_{sid}_m"] = country[f"employment_2055_{sid}_m"].sum()
    glob[f"net_change_{sid}_m"] = glob[f"employment_2055_{sid}_m"] - glob["employment_2055_baseline_m"]
    glob[f"net_change_{sid}_pct"] = glob[f"net_change_{sid}_m"] / glob["employment_2055_baseline_m"] * 100
pd.DataFrame([glob]).to_csv(OUT / "global_summary.csv", index=False)

# ---------------------------------------------------------------- figures
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})

# 1 exposure bar
d = country.sort_values("exposure_share")
fig, ax = plt.subplots(figsize=(8, 9))
colors = [GROUP_COL[g] for g in d.group]
bars = ax.barh(d.country, d.exposure_share * 100, color=colors, edgecolor="white")
for b, br in zip(bars, d.bridge):
    if br:
        b.set_hatch("//")
ax.set_xlabel("Employment in high-exposure occupations, % of total (2024)")
ax.set_title("M2  GenAI exposure of the 40 economies\nSolid = ILOSTAT direct; hatched = income-group bridge", loc="left")
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(FIG / "fig1_exposure_by_country.png", dpi=200)
plt.close(fig)

# 2 scenario paths for six economies
focus = ["USA", "CHN", "IND", "DEU", "BRA", "NGA"]
fig, axes = plt.subplots(2, 3, figsize=(11, 6), sharey=True)
for ax, iso in zip(axes.flat, focus):
    for sid, color, ls in [("s0_slow", GREY, ":"), ("s1_baseline", NAVY, "-"),
                           ("s2_accelerated", ORANGE, "--"), ("s3_augmentation", TEAL, "-.")]:
        p = panel[(panel.iso3 == iso) & (panel.scenario == sid)]
        ax.plot(p.year, p.employment_index, color=color, ls=ls, lw=1.8,
                label=SCEN[sid]["label"] if iso == focus[0] else None)
    ax.set_title(country.set_index("iso3").loc[iso, "country"], loc="left")
    ax.axhline(100, color="black", lw=0.6, alpha=0.4)
    ax.spines[["top", "right"]].set_visible(False)
fig.legend(loc="lower center", ncol=4, frameon=False)
fig.suptitle("M2  Employment index under AI adoption scenarios, 2025 = 100", x=0.01, ha="left")
fig.tight_layout(rect=[0, 0.05, 1, 0.96])
fig.savefig(FIG / "fig2_scenario_paths.png", dpi=200)
plt.close(fig)

# 3 exposure vs GDP per capita
fig, ax = plt.subplots(figsize=(7, 5))
for g, d in country.groupby("group"):
    ax.scatter(d.gdp_per_capita_2025, d.exposure_share * 100, s=55,
               color=GROUP_COL[g], label=g, edgecolor="white", linewidth=0.6)
for iso in ["USA", "CHN", "IND", "DEU", "BRA", "NGA", "JPN"]:
    r = country.set_index("iso3").loc[iso]
    ax.annotate(iso, (r.gdp_per_capita_2025, r.exposure_share * 100),
                xytext=(4, 4), textcoords="offset points", fontsize=8)
ax.set_xlabel("GDP per capita, constant 2015 US$ (2025)")
ax.set_ylabel("High-exposure employment, %")
ax.set_title("M2  Exposure rises with income, but the dispersion within groups is large", loc="left")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig3_exposure_vs_income.png", dpi=200)
plt.close(fig)

# 4 net employment change, top 20 by absolute baseline employment
d = country.nlargest(20, "employment_2025_m").sort_values("net_change_s1_baseline_pct")
fig, ax = plt.subplots(figsize=(8, 6))
y = np.arange(len(d))
ax.barh(y - 0.2, d.net_change_s1_baseline_pct, height=0.4, color=NAVY, label="Baseline")
ax.barh(y + 0.2, d.net_change_s2_accelerated_pct, height=0.4, color=ORANGE, label="Accelerated")
ax.set_yticks(y)
ax.set_yticklabels(d.country)
ax.axvline(0, color="black", lw=0.6)
ax.set_xlabel("2055 employment versus no-AI baseline, %")
ax.set_title("M2  Net AI effect on employment in the 20 largest labour markets", loc="left")
ax.legend(frameon=False)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig4_net_employment_change.png", dpi=200)
plt.close(fig)

print(f"M2 built: {len(country)} countries ({len(direct)} direct, {len(country)-len(direct)} bridged)")
print(country[["country", "exposure_share", "employment_2025_m", "net_change_s1_baseline_pct"]]
      .sort_values("net_change_s1_baseline_pct").head(5).to_string(index=False))
print("global:", {k: round(v, 2) if isinstance(v, float) else v for k, v in glob.items()})
