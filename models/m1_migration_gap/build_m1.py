#!/usr/bin/env python3
"""M1: demographic accounting and migration gap.

Reads the curated WPP 2024 extracts and computes, for 40 economies:
  - the working-age population path with and without migration;
  - the net migration needed to hold the working-age population at its 2025 level to 2055;
  - the gap against 2015-2024 and 2020-2024 average net migration;
  - old-age dependency under baseline, zero-migration, low-fertility,
    constant-working-age and high-migration scenarios;
  - origin-side feasibility for India, China, Nigeria and the Philippines.

All population and migration values are in thousands of persons.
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
OUT = HERE / CFG["paths"]["outputs"]
FIG = HERE / CFG["paths"]["figures"]
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

ISO = list(CFG["countries"])
META = CFG["countries"]
YEARS = list(range(CFG["target_year"], CFG["horizon"] + 1))
WA_LO, WA_HI = CFG["working_age"]
OA = CFG["old_age_start"]
T0, T1 = CFG["flow_windows"]["baseline"]
R0, R1 = CFG["flow_windows"]["recent"]
MA0, MA1 = CFG["migrant_age_years"]
BOUNDS = CFG["share_bounds"]
DEFAULT_SWA = CFG["default_migrant_working_age_share"]
DEFAULT_S65 = CFG["default_migrant_old_age_share"]

NAVY, TEAL, ORANGE, GOLD, GREY = "#1f3a5f", "#2a9d8f", "#e76f51", "#e9c46a", "#8d99ae"

# ---------------------------------------------------------------- load
med = pd.read_csv(DATA / "wpp2024_pop_age5_medium_40.csv")
ind = pd.read_csv(DATA / "wpp2024_indicators_medium_40.csv")
var = pd.read_csv(DATA / "wpp2024_pop_age5_variants_40.csv")
for d in (med, ind, var):
    assert set(d.ISO3.unique()) == set(ISO), "extract and config country lists differ"

med = med[med.ISO3.isin(ISO)]
ind = ind[ind.ISO3.isin(ISO)]
var = var[var.ISO3.isin(ISO)]


def rebase_to_medium(var_df):
    """Scale each variant's age structure so its 2024 base equals the medium 2024 base.

    The published WPP variant files carry slightly different 2024 population totals
    (up to 1.4 million in India), which would otherwise contaminate the scenario
    differences. The age-specific 2024 ratio removes that base effect.
    """
    m24 = med[med.Time == 2024][["ISO3", "AgeGrpStart", "PopTotal"]].rename(columns={"PopTotal": "m"})
    out = []
    for _, g in var_df.groupby("VarID"):
        z24 = g[g.Time == 2024][["ISO3", "AgeGrpStart", "PopTotal"]].rename(columns={"PopTotal": "z"})
        r = m24.merge(z24, on=["ISO3", "AgeGrpStart"], how="left")
        r["ratio"] = r.m / r.z
        r["ratio"] = r.ratio.replace([np.inf, -np.inf], np.nan)
        tot = r.groupby("ISO3")[["m", "z"]].sum()
        tot["tr"] = tot.m / tot.z
        r["ratio"] = r.ratio.fillna(r.ISO3.map(tot.tr))
        g = g.merge(r[["ISO3", "AgeGrpStart", "ratio"]], on=["ISO3", "AgeGrpStart"], how="left")
        g["PopTotal"] = g.PopTotal * g.ratio
        out.append(g.drop(columns="ratio"))
    return pd.concat(out, ignore_index=True)


var = rebase_to_medium(var)


def age_band(df, lo, hi):
    """Population in [lo, hi) by ISO3 x Time, in thousands."""
    x = df[(df.AgeGrpStart >= lo) & (df.AgeGrpStart < hi)]
    return x.groupby(["ISO3", "Time"])["PopTotal"].sum().unstack("Time").reindex(columns=YEARS)


Wm = age_band(med, WA_LO, WA_HI)
P65m = age_band(med, OA, 200)
Wz = age_band(var[var.VarID == 7], WA_LO, WA_HI)
P65z = age_band(var[var.VarID == 7], OA, 200)
Wlow = age_band(var[var.VarID == 4], WA_LO, WA_HI)
P65low = age_band(var[var.VarID == 4], OA, 200)
Whigh = age_band(var[var.VarID == 3], WA_LO, WA_HI)
P65high = age_band(var[var.VarID == 3], OA, 200)

# ---------------------------------------------------------------- migrant age structure
# The medium minus zero-migration difference over the first projection years
# identifies the age profile of the migration that WPP embeds in the baseline.
mm = med[med.Time.between(MA0, MA1)][["ISO3", "Time", "AgeGrpStart", "PopTotal"]]
zz = var[(var.VarID == 7) & (var.Time.between(MA0, MA1))][["ISO3", "Time", "AgeGrpStart", "PopTotal"]]
diff = mm.merge(zz, on=["ISO3", "Time", "AgeGrpStart"], suffixes=("_m", "_z"))
diff["d"] = diff.PopTotal_m - diff.PopTotal_z
davg = diff.groupby(["ISO3", "AgeGrpStart"])["d"].mean().reset_index()

# Positive part gives the arrival age distribution used to age migrant cohorts.
pos = davg.copy()
pos["positive"] = pos["d"].clip(lower=0)
tot_pos = pos.groupby("ISO3")["positive"].transform("sum")
pos["share"] = np.where(tot_pos > 1, pos["positive"] / tot_pos, np.nan)
default_q = (pos.dropna(subset=["share"]).groupby("AgeGrpStart")["share"].median())
default_q = (default_q / default_q.sum()).fillna(0)
pos["share"] = pos.apply(
    lambda r: r["share"] if pd.notna(r["share"]) else default_q.get(r["AgeGrpStart"], 0.0), axis=1
)

share_rows = []
for iso, g in davg.groupby("ISO3"):
    tot = g["d"].sum()
    if abs(tot) < 5:
        s_wa, s65 = DEFAULT_SWA, DEFAULT_S65
    else:
        s_wa = float(np.clip(g.loc[(g.AgeGrpStart >= WA_LO) & (g.AgeGrpStart < WA_HI), "d"].sum() / tot, *BOUNDS))
        s65 = float(np.clip(g.loc[g.AgeGrpStart >= OA, "d"].sum() / tot, 0, 0.20))
    share_rows.append({"ISO3": iso, "s_wa": s_wa, "s65": s65})
shares = pd.DataFrame(share_rows).set_index("ISO3")

q = {iso: g.set_index("AgeGrpStart")["share"] for iso, g in pos.groupby("ISO3")}


def migrant_p65_2055(iso, flows):
    """Share of a flow path that is 65+ in 2055, ageing each arrival cohort."""
    total = 0.0
    for year, flow in flows.items():
        if flow <= 0:
            continue
        ages = q[iso].index.values + 2.5 + (CFG["horizon"] - year)
        share65 = q[iso].values[ages >= OA].sum()
        total += flow * share65
    return total


# ---------------------------------------------------------------- required migration
Wstar = Wm[CFG["target_year"]]
R_raw = pd.DataFrame(index=ISO, columns=YEARS, dtype=float)
for iso in ISO:
    R_raw.loc[iso] = (Wstar[iso] - Wz.loc[iso]) / shares.loc[iso, "s_wa"]
R_need = R_raw.clip(lower=0)

required_avg = R_need.max(axis=1) / (CFG["horizon"] - CFG["target_year"])
required_2055 = (R_need[CFG["horizon"]] - R_need[CFG["horizon"] - 1]).clip(lower=0)

actual = ind[ind.Time.between(T0, T1)].groupby("ISO3")["NetMigrations"].mean()
actual_recent = ind[ind.Time.between(R0, R1)].groupby("ISO3")["NetMigrations"].mean()

# Low fertility: fertility variants share the medium migration path, so the
# zero-migration low-fertility path is the zero-migration path plus the
# low-minus-medium working-age difference.
W0_low = pd.DataFrame(index=ISO, columns=YEARS, dtype=float)
for iso in ISO:
    W0_low.loc[iso] = Wz.loc[iso] + (Wlow.loc[iso] - Wm.loc[iso])
Wstar_low = Wlow[CFG["target_year"]]
R_low = pd.DataFrame(index=ISO, columns=YEARS, dtype=float)
for iso in ISO:
    R_low.loc[iso] = (Wstar_low[iso] - W0_low.loc[iso]) / shares.loc[iso, "s_wa"]
required_avg_low = R_low.clip(lower=0).max(axis=1) / (CFG["horizon"] - CFG["target_year"])

# ---------------------------------------------------------------- dependency
dep_m = P65m.div(Wm) * 100
dep_z = P65z.div(Wz) * 100
dep_low = P65low.div(Wlow) * 100

# High-migration scenario: 1.5x recent gross inflow, but never below the flow
# needed to hold the working-age population constant.
high_flow = pd.Series(index=ISO, dtype=float)
for iso in ISO:
    high_flow[iso] = max(required_avg[iso], CFG["high_migration_multiplier"] * max(0.0, actual_recent[iso]))

dep_const = {}
dep_high = {}
for iso in ISO:
    req_flows = {}
    prev = 0.0
    for t in YEARS:
        req_flows[t] = max(0.0, R_need.loc[iso, t] - prev)
        prev = R_need.loc[iso, t]
    p65_const = P65z.loc[iso, CFG["horizon"]] + migrant_p65_2055(iso, req_flows)
    dep_const[iso] = p65_const / Wstar[iso] * 100

    high_flows = {t: high_flow[iso] for t in YEARS}
    p65_high = P65z.loc[iso, CFG["horizon"]] + migrant_p65_2055(iso, high_flows)
    w_high = Wz.loc[iso, CFG["horizon"]] + shares.loc[iso, "s_wa"] * high_flow[iso] * (
        CFG["horizon"] - CFG["target_year"])
    dep_high[iso] = p65_high / w_high * 100

# Demographic export surplus: the growth of the zero-migration working-age
# population above its 2025 level, averaged over the horizon. It is the
# maximum annual outflow that would still leave the origin where it started.
Wz_growth = Wz.sub(Wz[CFG["target_year"]], axis=0).clip(lower=0)
export_surplus = Wz_growth.max(axis=1) / (CFG["horizon"] - CFG["target_year"])

# ---------------------------------------------------------------- summary
rows = []
for iso in ISO:
    w25, w55 = Wm.loc[iso, 2025], Wm.loc[iso, 2055]
    act, actr = actual[iso], actual_recent[iso]
    gross_in = max(0.0, act)
    net_gap = required_avg[iso] - act
    add_gap = max(0.0, required_avg[iso] - gross_in)
    rows.append({
        "iso3": iso,
        "country": META[iso]["name"],
        "group": META[iso]["group"],
        "wap_2025": w25,
        "wap_2055_baseline": w55,
        "wap_2055_zero": Wz.loc[iso, 2055],
        "wap_2055_low": Wlow.loc[iso, 2055],
        "wap_2055_high": Wz.loc[iso, 2055] + shares.loc[iso, "s_wa"] * high_flow[iso] * (
            CFG["horizon"] - CFG["target_year"]),
        "wap_change_2025_2055_pct": (w55 - w25) / w25 * 100,
        "migrant_working_age_share": shares.loc[iso, "s_wa"],
        "migrant_old_age_share": shares.loc[iso, "s65"],
        "required_avg_2026_2055": required_avg[iso],
        "required_flow_2055": required_2055[iso],
        "required_avg_low_fertility": required_avg_low[iso],
        "exportable_surplus_avg": export_surplus[iso],
        "actual_avg_2015_2024": act,
        "actual_avg_2020_2024": actr,
        "current_gross_inflow": gross_in,
        "net_migration_gap": net_gap,
        "gap_vs_current_inflow": add_gap,
        "gap_ratio": required_avg[iso] / gross_in if gross_in > 0 else np.nan,
        "cumulative_additional_2026_2055": add_gap * (CFG["horizon"] - CFG["target_year"]),
        "high_migration_flow": high_flow[iso],
        "dep_2025_baseline": dep_m.loc[iso, 2025],
        "dep_2055_baseline": dep_m.loc[iso, 2055],
        "dep_2055_zero": dep_z.loc[iso, 2055],
        "dep_2055_constW": dep_const[iso],
        "dep_2055_low": dep_low.loc[iso, 2055],
        "dep_2055_high": dep_high[iso],
    })
summary = pd.DataFrame(rows).set_index("iso3")

# ---------------------------------------------------------------- origin feasibility
total_gap = summary["required_avg_2026_2055"].sum()
total_gap_ex_china = total_gap - summary.loc["CHN", "required_avg_2026_2055"]
origin_rows = []
for iso in CFG["origin_countries"]:
    w25 = Wm.loc[iso, 2025]
    w55 = Wm.loc[iso, 2055]
    domestic = summary.loc[iso, "required_avg_2026_2055"]
    surplus = summary.loc[iso, "exportable_surplus_avg"]
    for cap_share in CFG["origin_cap_sensitivity"]:
        cap = cap_share * w55
        net = max(0.0, cap - domestic)
        surplus_based = max(0.0, min(cap, surplus) - domestic)
        origin_rows.append({
            "origin": iso,
            "country": META[iso]["name"],
            "wap_2025": w25,
            "wap_2055": w55,
            "cap_share": cap_share,
            "export_capacity": cap,
            "demographic_export_surplus": surplus,
            "domestic_immigration_need": domestic,
            "net_export_capacity": net,
            "net_export_capacity_surplus": surplus_based,
            "destination_gap_total": total_gap,
            "coverage_ratio": net / total_gap if total_gap else np.nan,
            "coverage_ratio_surplus": surplus_based / total_gap if total_gap else np.nan,
            "destination_gap_ex_china": total_gap_ex_china,
            "coverage_ratio_ex_china": net / total_gap_ex_china if total_gap_ex_china else np.nan,
            "coverage_ratio_surplus_ex_china": surplus_based / total_gap_ex_china if total_gap_ex_china else np.nan,
        })
origin = pd.DataFrame(origin_rows)
# Main-case rows plus aggregate lines
origin_main = origin[origin.cap_share == CFG["origin_cap_share"]].copy()
agg = {
    "origin": "FOUR", "country": "Four origins combined", "wap_2025": origin_main.wap_2025.sum(),
    "wap_2055": origin_main.wap_2055.sum(), "cap_share": CFG["origin_cap_share"],
    "export_capacity": origin_main.export_capacity.sum(),
    "demographic_export_surplus": origin_main.demographic_export_surplus.sum(),
    "domestic_immigration_need": origin_main.domestic_immigration_need.sum(),
    "net_export_capacity": origin_main.net_export_capacity.sum(),
    "net_export_capacity_surplus": origin_main.net_export_capacity_surplus.sum(),
    "destination_gap_total": total_gap, "coverage_ratio": origin_main.net_export_capacity.sum() / total_gap,
    "coverage_ratio_surplus": origin_main.net_export_capacity_surplus.sum() / total_gap,
    "destination_gap_ex_china": total_gap_ex_china,
    "coverage_ratio_ex_china": origin_main.net_export_capacity.sum() / total_gap_ex_china,
    "coverage_ratio_surplus_ex_china": origin_main.net_export_capacity_surplus.sum() / total_gap_ex_china,
}
origin_out = pd.concat([origin, pd.DataFrame([agg])], ignore_index=True)

# ---------------------------------------------------------------- group summary
group_rows = []
for group in ["G7", "Other advanced", "Emerging"]:
    isos = [i for i in ISO if META[i]["group"] == group]
    w25 = Wm.loc[isos, 2025].sum()
    w55 = Wm.loc[isos, 2055].sum()
    p65_25 = P65m.loc[isos, 2025].sum()
    p65_55 = P65m.loc[isos, 2055].sum()
    p65z_55 = P65z.loc[isos, 2055].sum()
    group_rows.append({
        "group": group,
        "n_countries": len(isos),
        "wap_2025": w25,
        "wap_2055_baseline": w55,
        "wap_2055_zero": Wz.loc[isos, 2055].sum(),
        "wap_2055_low": Wlow.loc[isos, 2055].sum(),
        "required_avg_2026_2055": summary.loc[isos, "required_avg_2026_2055"].sum(),
        "actual_avg_2015_2024": summary.loc[isos, "actual_avg_2015_2024"].sum(),
        "dep_2025": p65_25 / w25 * 100,
        "dep_2055_baseline": p65_55 / w55 * 100,
        "dep_2055_constW": sum(summary.loc[i, "dep_2055_constW"] * Wstar[i] for i in isos) / Wstar[isos].sum(),
        "dep_2055_low": sum(summary.loc[i, "dep_2055_low"] * Wlow.loc[i, 2055] for i in isos) / Wlow.loc[isos, 2055].sum(),
        "dep_2055_high": sum(summary.loc[i, "dep_2055_high"] * summary.loc[i, "wap_2055_high"] for i in isos)
        / summary.loc[isos, "wap_2055_high"].sum(),
    })
group = pd.DataFrame(group_rows)

# ---------------------------------------------------------------- panel
panel_rows = []
for iso in ISO:
    prev = 0.0
    for t in YEARS:
        flow = max(0.0, R_need.loc[iso, t] - prev)
        prev = R_need.loc[iso, t]
        panel_rows.append({
            "iso3": iso, "country": META[iso]["name"], "group": META[iso]["group"], "year": t,
            "wap_baseline": Wm.loc[iso, t],
            "wap_zero": Wz.loc[iso, t],
            "wap_low": Wlow.loc[iso, t],
            "p65_baseline": P65m.loc[iso, t],
            "p65_zero": P65z.loc[iso, t],
            "net_migration_actual": ind[(ind.ISO3 == iso) & (ind.Time == t)]["NetMigrations"].mean(),
            "required_stock": R_need.loc[iso, t],
            "required_flow": flow,
            "dep_baseline": dep_m.loc[iso, t],
            "dep_zero": dep_z.loc[iso, t],
            "dep_low": dep_low.loc[iso, t],
        })
panel = pd.DataFrame(panel_rows)

# ---------------------------------------------------------------- write
summary.round(3).to_csv(OUT / "country_summary_2055.csv")
panel.round(3).to_csv(OUT / "country_year_panel.csv", index=False)
origin_out.round(4).to_csv(OUT / "origin_feasibility.csv", index=False)
group.round(3).to_csv(OUT / "scenario_summary.csv", index=False)

# ---------------------------------------------------------------- figures
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 10,
                     "axes.edgecolor": "#cccccc", "axes.linewidth": 0.8})

# Figure 1: working-age paths, six economies
sel = ["USA", "DEU", "JPN", "KOR", "CHN", "IND"]
fig, axes = plt.subplots(2, 3, figsize=(13, 7), sharex=True)
for ax, iso in zip(axes.flat, sel):
    ax.plot(YEARS, Wm.loc[iso] / 1000, color=NAVY, lw=2.0, label="WPP medium (with migration)")
    ax.plot(YEARS, Wz.loc[iso] / 1000, color=ORANGE, lw=2.0, ls="--", label="Zero migration")
    ax.axhline(Wstar[iso] / 1000, color=GREY, lw=1.0, ls=":")
    ax.set_title(f"{iso} — {META[iso]['name']}")
    ax.set_ylabel("Working-age population (million)")
    ax.set_xlim(2025, 2055)
    ax.grid(axis="y", color="#e6e6e6", lw=0.7)
    ax.spines[["top", "right"]].set_visible(False)
axes.flat[0].legend(frameon=False, fontsize=8)
fig.suptitle("Working-age population (15–64), WPP 2024 baseline and zero-migration counterfactual",
             fontsize=12, y=0.995)
fig.tight_layout()
fig.savefig(FIG / "fig1_working_age_paths.png", dpi=200)
plt.close(fig)

# Figure 2: required vs actual annual net migration, top 20 excluding China
# (China's 13.9 million requirement would compress every other bar).
top = summary.drop(index="CHN").sort_values("required_avg_2026_2055", ascending=True).tail(20)
y = np.arange(len(top))
fig, ax = plt.subplots(figsize=(9, 8))
ax.barh(y - 0.2, top.required_avg_2026_2055, height=0.4, color=NAVY, label="Required 2026–2055")
ax.barh(y + 0.2, top.actual_avg_2015_2024.clip(lower=0), height=0.4, color=TEAL, label="Actual 2015–2024")
ax.set_yticks(y, top.index)
ax.set_xlabel("Net migration (thousand persons per year)")
ax.axvline(0, color="#333333", lw=0.8)
ax.grid(axis="x", color="#e6e6e6", lw=0.7)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False, loc="lower right")
ax.set_title("Annual net migration needed to hold the working-age population at its 2025 level, to 2055")
fig.text(0.5, 0.005,
         f"China (excluded): {summary.loc['CHN','required_avg_2026_2055']/1000:.1f} million/year required; "
         f"{summary.loc['CHN','actual_avg_2015_2024']/1000:.2f} million/year actual",
         ha="center", fontsize=8.5, color="#333333")
fig.tight_layout()
fig.subplots_adjust(bottom=0.09)
fig.savefig(FIG / "fig2_required_vs_actual.png", dpi=200)
plt.close(fig)

# Figure 3: gap ratio where actual flows are positive and a gap exists
r = summary[(summary.actual_avg_2015_2024 > 0) & (summary.gap_ratio > 1)].sort_values("gap_ratio")
fig, ax = plt.subplots(figsize=(9, 6.5))
ax.barh(r.index, r.gap_ratio, color=[ORANGE if x >= 3 else GOLD for x in r.gap_ratio])
ax.axvline(1, color="#333333", lw=0.9, ls="--")
ax.set_xlabel("Required annual net migration ÷ actual 2015–2024 average")
ax.set_title("Migration gap ratio, destinations with positive recent inflows")
for i, (iso, val) in enumerate(r.gap_ratio.items()):
    ax.text(val + 0.05, i, f"{val:.1f}×", va="center", fontsize=8)
ax.grid(axis="x", color="#e6e6e6", lw=0.7)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig3_gap_ratio.png", dpi=200)
plt.close(fig)

# Figure 4: old-age dependency 2055, baseline vs constant working age
d = summary.sort_values("dep_2055_baseline", ascending=True).tail(22)
y = np.arange(len(d))
fig, ax = plt.subplots(figsize=(9, 8))
for yi, (iso, row) in zip(y, d.iterrows()):
    ax.plot([row.dep_2055_baseline, row.dep_2055_constW], [yi, yi], color="#cccccc", lw=2, zorder=1)
ax.scatter(d.dep_2055_baseline, y, color=ORANGE, s=35, zorder=2, label="WPP medium (baseline)")
ax.scatter(d.dep_2055_constW, y, color=TEAL, s=35, zorder=2, label="Working-age population held at 2025 level")
ax.set_yticks(y, d.index)
ax.set_xlabel("Population aged 65+ per 100 aged 15–64")
ax.set_title("Old-age dependency in 2055: baseline versus constant working-age population")
ax.legend(frameon=False, loc="lower right")
ax.grid(axis="x", color="#e6e6e6", lw=0.7)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig4_dependency_2055.png", dpi=200)
plt.close(fig)

# Figure 5: origin feasibility
om = origin_main.set_index("origin")
fig, ax = plt.subplots(figsize=(9, 5.5))
x = np.arange(len(om))
ax.bar(x - 0.22, om.export_capacity, width=0.44, color=TEAL, label="Cap: 0.5% of 2055 working-age population")
ax.bar(x + 0.22, om.domestic_immigration_need, width=0.44, color=ORANGE, label="Domestic immigration need")
ax.scatter(x, om.demographic_export_surplus, color=GOLD, marker="D", zorder=3, s=35,
           label="Demographic export surplus")
ax.scatter(x, om.net_export_capacity_surplus, color=NAVY, zorder=3, s=45,
           label="Net export capacity (cap and surplus constrained)")
ax.set_xticks(x, [f"{i}\n{META[i]['name']}" for i in om.index])
ax.set_ylabel("Thousand persons per year")
ax.set_title("Origin-side feasibility: export capacity versus domestic need, 2055")
ax.text(0.01, 0.98,
        f"Total destination gap: {total_gap/1000:.1f} million/year\n"
        f"Four-origin net capacity: {origin_main.net_export_capacity_surplus.sum()/1000:.1f} million/year "
        f"({origin_main.net_export_capacity_surplus.sum()/total_gap:.0%})",
        transform=ax.transAxes, va="top", fontsize=8.5, color="#333333")
ax.legend(frameon=False, fontsize=8, loc="upper right")
ax.grid(axis="y", color="#e6e6e6", lw=0.7)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig5_origin_feasibility.png", dpi=200)
plt.close(fig)

print("M1 outputs written")
print(f"  countries: {len(ISO)}  years: {YEARS[0]}-{YEARS[-1]}")
print(f"  total required net migration 2026-2055: {total_gap:,.0f} thousand per year")
print(f"  total actual 2015-2024: {summary.actual_avg_2015_2024.sum():,.0f} thousand per year")
print(f"  four-origin net capacity at 0.5%: {origin_main.net_export_capacity.sum():,.0f} thousand per year")
print(f"  coverage ratio: {origin_main.net_export_capacity.sum()/total_gap:.1%}")
print(f"  coverage ratio excluding China: {origin_main.net_export_capacity.sum()/total_gap_ex_china:.1%}")
print(f"  four-origin capacity, cap and surplus constrained: {origin_main.net_export_capacity_surplus.sum():,.0f}")
print(f"  surplus-constrained coverage: {origin_main.net_export_capacity_surplus.sum()/total_gap:.1%}")
print(f"  surplus-constrained coverage excluding China: {origin_main.net_export_capacity_surplus.sum()/total_gap_ex_china:.1%}")
