"""M6 - visa policy simulation for OECD destinations.

The model starts from the OECD standardised permanent and temporary inflow
series (2021-2024) and simulates five policy levers to 2055:

  * shift a share of family, humanitarian and accompanying permits into work
  * convert a share of student permits into permanent work permits after a lag
  * cap temporary work permits (seasonal, intra-corporate and other)
  * expand work permits across the board
  * baseline: hold the 2024 mix and volume

It is a flow model of permit categories, not a model of net migration. The M1
required-migration series is used only as a scale comparison.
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
DATA = (HERE / CFG["paths"]["data"]).resolve()
M1_PATH = (HERE / CFG["paths"]["m1_summary"]).resolve()
OUT = HERE / CFG["paths"]["outputs"]
FIG = HERE / CFG["paths"]["figures"]
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

BASE, HORIZON = CFG["base_year"], CFG["horizon"]
YEARS = list(range(BASE + 1, HORIZON + 1))
SCEN = CFG["scenarios"]
SCEN_IDS = list(SCEN)
ISO = list(CFG["countries"])
NAMES = CFG["countries"]

PERM = ["WO", "FA", "HU", "FR", "AC", "OT"]
TEMP = ["STU", "SEAS", "INTRA", "TRA", "WHM", "OTH"]
PERM_LABEL = {"WO": "Work", "FA": "Family", "HU": "Humanitarian",
              "FR": "Free movement", "AC": "Accompanying", "OT": "Other permanent"}
TEMP_LABEL = {"STU": "Students", "SEAS": "Seasonal", "INTRA": "Intra-corporate",
              "TRA": "Trainees", "WHM": "Working holiday", "OTH": "Other temporary"}

NAVY, TEAL, ORANGE, GOLD, GREY = "#1f3a5f", "#2a9d8f", "#e76f51", "#e9c46a", "#8d99ae"
COL = {"s0_baseline": NAVY, "s1_skills_first": TEAL, "s2_student_pipeline": ORANGE,
       "s3_temp_cap": GOLD, "s4_sectoral": GREY}

# ---------------------------------------------------------------- load
perm = pd.read_csv(DATA / "oecd_permanent_inflows.csv")
temp = pd.read_csv(DATA / "oecd_temporary_inflows.csv")
for d, cats in ((perm, PERM), (temp, TEMP)):
    assert set(d.category.unique()) <= set(cats), "unexpected category"
    assert set(d.iso3.unique()) <= set(ISO), f"unexpected country: {set(d.iso3.unique()) - set(ISO)}"

perm_w = perm.pivot_table(index=["iso3", "year"], columns="category", values="value", aggfunc="sum")
temp_w = temp.pivot_table(index=["iso3", "year"], columns="category", values="value", aggfunc="sum")
perm_w = perm_w.reindex(columns=PERM).fillna(0.0)
temp_w = temp_w.reindex(columns=TEMP).fillna(0.0)


def baseline(wide: pd.DataFrame, cats: list[str]) -> pd.DataFrame:
    """2024 values, falling back to the 2021-2024 mean where 2024 is missing."""
    out = {}
    for iso in ISO:
        d = wide.loc[iso] if iso in wide.index.get_level_values(0) else pd.DataFrame(columns=cats)
        row = {}
        for c in cats:
            if c not in d.columns:
                row[c] = 0.0
                continue
            if 2024 in d.index and pd.notna(d.loc[2024, c]):
                row[c] = float(d.loc[2024, c])
            else:
                vals = d.loc[[y for y in (2021, 2022, 2023, 2024) if y in d.index], c]
                row[c] = float(vals.mean()) if len(vals) else 0.0
        out[iso] = row
    return pd.DataFrame(out).T


base_perm = baseline(perm_w, PERM)
base_temp = baseline(temp_w, TEMP)

# ---------------------------------------------------------------- simulate
rows = []
for iso in ISO:
    p0 = base_perm.loc[iso].to_dict()
    t0 = base_temp.loc[iso].to_dict()
    for sid in SCEN_IDS:
        s = SCEN[sid]
        for y in YEARS:
            p = {c: float(p0[c]) for c in PERM}
            t = {c: float(t0[c]) for c in TEMP}

            if s["shift_family_to_work"]:
                pool = p["FA"] + p["HU"] + p["AC"]
                amount = s["shift_family_to_work"] * pool
                if pool > 0:
                    for c in ("FA", "HU", "AC"):
                        p[c] -= amount * (p[c] / pool)
                p["WO"] += amount

            if s["work_boost"]:
                p["WO"] *= 1 + s["work_boost"]

            if s["student_conversion"] and y >= BASE + 1 + s["student_lag"]:
                p["WO"] += s["student_conversion"] * t0["STU"]

            if s["temp_cap"]:
                for c in ("SEAS", "INTRA", "OTH"):
                    t[c] *= 1 - s["temp_cap"]

            permanent_total = sum(p.values())
            temporary_total = sum(t.values())
            total = permanent_total + temporary_total
            work_permits = p["WO"] + t["SEAS"] + t["INTRA"] + t["TRA"] + t["WHM"]
            row = {"iso3": iso, "country": NAMES[iso], "year": y, "scenario": sid,
                   "permanent_total": permanent_total, "temporary_total": temporary_total,
                   "total": total, "work_permits": work_permits,
                   "labour_share": work_permits / total if total else np.nan,
                   "permanent_labour_share": p["WO"] / permanent_total if permanent_total else 0.0}
            row.update({f"perm_{c}": p[c] for c in PERM})
            row.update({f"temp_{c}": t[c] for c in TEMP})
            rows.append(row)

panel = pd.DataFrame(rows)
panel.to_csv(OUT / "scenario_panel.csv", index=False)

# ---------------------------------------------------------------- summary
end = panel[panel.year == HORIZON]
base_end = end[end.scenario == "s0_baseline"].set_index("iso3")
summary = []
for iso in ISO:
    row = {
        "iso3": iso,
        "country": NAMES[iso],
        "baseline_total_2024": float(base_perm.loc[iso].sum() + base_temp.loc[iso].sum()),
        "baseline_total_2055": float(base_end.loc[iso, "total"]),
        "baseline_work_2055": float(base_end.loc[iso, "work_permits"]),
        "baseline_labour_share": float(base_end.loc[iso, "labour_share"]),
    }
    for sid in SCEN_IDS:
        r = end[(end.iso3 == iso) & (end.scenario == sid)].iloc[0]
        row[f"total_{sid}"] = float(r.total)
        row[f"work_{sid}"] = float(r.work_permits)
        row[f"labour_share_{sid}"] = float(r.labour_share)
    for sid in SCEN_IDS[1:]:
        row[f"change_total_{sid}_pct"] = (
            (row[f"total_{sid}"] / row["baseline_total_2055"] - 1) * 100
            if row["baseline_total_2055"] else np.nan)
        row[f"change_work_{sid}_pct"] = (
            (row[f"work_{sid}"] / row["baseline_work_2055"] - 1) * 100
            if row["baseline_work_2055"] else np.nan)
    summary.append(row)
summary = pd.DataFrame(summary)

m1 = pd.read_csv(M1_PATH)[["iso3", "required_avg_2026_2055"]]
summary = summary.merge(m1, on="iso3", how="left")
summary["m1_required_persons"] = summary["required_avg_2026_2055"] * 1000
summary["baseline_total_to_required"] = summary["baseline_total_2055"] / summary["m1_required_persons"]
summary.to_csv(OUT / "country_summary.csv", index=False)

# OECD aggregate by scenario-year
agg = panel.groupby(["scenario", "year"]).agg(
    total=("total", "sum"),
    permanent_total=("permanent_total", "sum"),
    temporary_total=("temporary_total", "sum"),
    work_permits=("work_permits", "sum"),
).reset_index()
agg["labour_share"] = agg.work_permits / agg.total
agg.to_csv(OUT / "oecd_summary.csv", index=False)

# ---------------------------------------------------------------- figures
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9})

# 1 baseline permanent mix, top 15 destinations
top = summary.nlargest(15, "baseline_total_2024").sort_values("baseline_total_2024")
mix = base_perm.loc[top.iso3]
fig, ax = plt.subplots(figsize=(8, 7))
left = np.zeros(len(mix))
colors = {"WO": NAVY, "FA": TEAL, "HU": ORANGE, "FR": GOLD, "AC": GREY, "OT": "#c9c9c9"}
for c in PERM:
    vals = mix[c].values / 1000
    ax.barh(top.country, vals, left=left, color=colors[c], label=PERM_LABEL[c])
    left += vals
ax.set_xlabel("Permanent inflow permits, thousands (2024)")
ax.set_title("M6  Baseline permanent permit mix, top 15 OECD destinations", loc="left")
ax.legend(frameon=False, fontsize=8, ncol=2)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig1_baseline_mix.png", dpi=200)
plt.close(fig)

# 2 OECD work permits by scenario
fig, ax = plt.subplots(figsize=(8, 5))
for sid in SCEN_IDS:
    d = agg[agg.scenario == sid]
    ax.plot(d.year, d.work_permits / 1e6, color=COL[sid], lw=2, label=SCEN[sid]["label"])
ax.set_ylabel("Work permits, million")
ax.set_title("M6  OECD work-permit flows under five visa scenarios, 2025-2055", loc="left")
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig2_work_permits.png", dpi=200)
plt.close(fig)

# 3 labour share
fig, ax = plt.subplots(figsize=(8, 5))
for sid in SCEN_IDS:
    d = agg[agg.scenario == sid]
    ax.plot(d.year, d.labour_share * 100, color=COL[sid], lw=2, label=SCEN[sid]["label"])
ax.set_ylabel("Work permits, % of all permits")
ax.set_title("M6  Labour share of permit flows under each scenario", loc="left")
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig3_labour_share.png", dpi=200)
plt.close(fig)

# 4 student pipeline, selected destinations
focus = ["USA", "CAN", "AUS", "GBR"]
fig, ax = plt.subplots(figsize=(8, 5))
for iso in focus:
    d = panel[(panel.iso3 == iso) & (panel.scenario == "s2_student_pipeline")]
    b = panel[(panel.iso3 == iso) & (panel.scenario == "s0_baseline")]
    ax.plot(d.year, (d.work_permits.values - b.work_permits.values) / 1000,
            lw=2, label=NAMES[iso])
ax.set_ylabel("Additional work permits, thousands")
ax.set_title("M6  Student-to-work conversion: extra work permits by destination", loc="left")
ax.legend(frameon=False, fontsize=8)
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig4_student_pipeline.png", dpi=200)
plt.close(fig)

print(f"M6 built: {len(ISO)} destinations, {len(panel)} panel rows")
print(summary[["country", "baseline_total_2024", "baseline_labour_share",
               "change_work_s1_skills_first_pct", "change_total_s3_temp_cap_pct"]]
      .sort_values("baseline_total_2024", ascending=False).head(8).round(3).to_string(index=False))
