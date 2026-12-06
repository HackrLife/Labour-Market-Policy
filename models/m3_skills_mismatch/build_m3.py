"""Build the M3 skills mismatch and training-need outputs.

The model combines four official data layers:

1. UNESCO UIS graduate supply by field (GGR x school-age population, with
   field shares from FOSGP). The UIS school-age population is a five-year
   age band, so the single-year denominator is approximated by dividing by
   five; this is the model's main supply assumption.
2. US NCES IPEDS bachelor's completions by CIP, mapped to the same fields.
3. China MOE ordinary bachelor graduates by discipline (2022 shares applied
   to the 2024 total).
4. ILOSTAT employment by occupation and normative education mismatch.

Mismatch is measured at the field level: graduate supply growth 2015-2024
minus the employment growth of the occupations that absorb each field. The
country index is the graduate-weighted share of fields with a supply-demand
gap above 10 percentage points. Overqualification is the ILOSTAT normative
over-education rate for tertiary-educated workers. Training need by 2035 is
the sum of declining occupation employment and the overqualified pool.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[2]
CFG = yaml.safe_load((ROOT / "models/m3_skills_mismatch/config.yaml").read_text())
OUT = ROOT / CFG["paths"]["outputs"]
FIG = ROOT / CFG["paths"]["figures"]
OUT.mkdir(parents=True, exist_ok=True)
FIG.mkdir(parents=True, exist_ok=True)

FIELDS = list(CFG["fields"].keys())
M2_ISO = set(pd.read_csv(ROOT / CFG["paths"]["m2_summary"]).iso3.dropna())
FIELD_LABELS = CFG["fields"]
UIS_FIELD = {f"FOSGP.5T8.{f}": f for f in FIELDS}

# ISCED-F broad field -> ISCO-08 1-digit occupations that absorb graduates.
FIELD_TO_OCC = {
    "F110": {"2": 0.7, "3": 0.3},
    "F200": {"2": 0.5, "3": 0.3, "5": 0.2},
    "F300": {"2": 0.4, "3": 0.2, "4": 0.2, "5": 0.2},
    "F400": {"1": 0.3, "2": 0.2, "4": 0.4, "5": 0.1},
    "F500": {"2": 0.7, "3": 0.3},
    "F600": {"2": 0.7, "3": 0.2, "8": 0.1},
    "F700": {"2": 0.4, "3": 0.2, "7": 0.3, "8": 0.1},
    "F800": {"2": 0.2, "6": 0.6, "7": 0.2},
    "F900": {"2": 0.7, "3": 0.3},
    "F1000": {"1": 0.2, "4": 0.2, "5": 0.6},
}

# IPEDS CIP 2-digit -> ISCED-F broad field.
CIP_TO_FIELD = {
    "01": "F800", "03": "F800", "04": "F700", "05": "F300", "09": "F300",
    "10": "F600", "11": "F600", "12": "F1000", "13": "F110", "14": "F700",
    "15": "F700", "16": "F200", "19": "F1000", "22": "F400", "23": "F200",
    "24": "F200", "25": "F300", "26": "F500", "27": "F500", "28": "F300",
    "29": "F700", "30": "F500", "31": "F1000", "38": "F200", "40": "F500",
    "41": "F500", "42": "F300", "43": "F400", "44": "F300", "45": "F300",
    "46": "F700", "47": "F700", "48": "F700", "49": "F700", "50": "F200",
    "51": "F900", "52": "F400", "54": "F200",
}

# China 2020 census, age 16+, seven published occupation groups (UN Data,
# Demographic Statistics Database, table 322). The bridge splits
# professionals into ISCO 2/3 and craft/production into ISCO 7/8/9.
CHINA_OCC_2020 = {
    "1": 1447913,
    "2": 6840341 * 0.8,
    "3": 6840341 * 0.2,
    "4": 4558980,
    "5": 22229031,
    "6": 13471418,
    "7": 16926484 * 0.6,
    "8": 16926484 * 0.3,
    "9": 16926484 * 0.1,
}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "axes.spines.top": False, "axes.spines.right": False,
})


def cagr(first: float, last: float, years: int) -> float:
    if pd.isna(first) or pd.isna(last) or first <= 0 or years <= 0:
        return np.nan
    return ((last / first) ** (1 / years) - 1) * 100


def latest_value(d: pd.DataFrame, col: str, start: int = 2015) -> tuple[float, int | None]:
    x = d[(d.year >= start) & d[col].notna()].sort_values("year")
    if x.empty:
        return np.nan, None
    r = x.iloc[-1]
    return float(r[col]), int(r.year)


def load_supply() -> pd.DataFrame:
    raw = pd.read_csv(ROOT / CFG["paths"]["uis_tidy"])
    wide = raw.pivot_table(index=["iso3", "year"], columns="indicator", values="value", aggfunc="first").reset_index()
    wide.columns.name = None
    wide["graduates_uis"] = wide["GGR.6T7"] / 100 * wide["SAP.5T8"] / 5
    for ind, field in UIS_FIELD.items():
        wide[f"share_{field}"] = wide[ind] / 100
    return wide


def supply_rows(wide: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for iso, d in wide.groupby("iso3"):
        total, total_year = latest_value(d, "graduates_uis", 2021)
        vintage = "2021+"
        if pd.isna(total):
            total, total_year = latest_value(d, "graduates_uis", 2015)
            vintage = "2015-2020"
        if pd.isna(total) and iso in M2_ISO:
            # Two M2 economies (Brazil, Ireland) report GGR only before 2015;
            # combine the latest GGR with the latest school-age population and flag it.
            g, gy = latest_value(d, "GGR.6T7", 2010)
            sap, sy = latest_value(d, "SAP.5T8", 2015)
            if pd.notna(g) and pd.notna(sap):
                total, total_year = g / 100 * sap / 5, sy
                vintage = f"GGR {gy}/SAP {sy}"
        shares, years = {}, []
        for f in FIELDS:
            v, y = latest_value(d, f"share_{f}", 2021)
            if pd.isna(v):
                v, y = latest_value(d, f"share_{f}", 2015)
            shares[f] = v
            if y:
                years.append(y)
        shares = pd.Series(shares, dtype=float)
        share_sum = shares.sum()
        if share_sum >= 0.5:
            shares = shares / share_sum
            complete = shares.notna().all()
        else:
            complete = False
        first, first_year = None, None
        for y in range(2015, 2025):
            x = d[(d.year == y) & d.graduates_uis.notna()]
            if not x.empty:
                first, first_year = float(x.graduates_uis.iloc[0]), y
                break
        growth = cagr(first, total, (total_year - first_year)) if first and total_year else np.nan
        field_growth = {}
        for f in FIELDS:
            gf = d["graduates_uis"] * d[f"share_{f}"]
            first_f, first_fy = None, None
            for y in range(2015, 2025):
                x = d[(d.year == y) & gf.notna() & (gf > 0)]
                if not x.empty:
                    first_f, first_fy = float(gf.loc[x.index[0]]), y
                    break
            last_f, last_fy = None, None
            for y in range(2024, 2014, -1):
                x = d[(d.year == y) & gf.notna() & (gf > 0)]
                if not x.empty:
                    last_f, last_fy = float(gf.loc[x.index[0]]), y
                    break
            # Suppress growth rates built on fewer than 100 graduates in either
            # endpoint: small-cell jumps (Brunei services, Cape Verde agriculture)
            # are noise, not a structural mismatch.
            ok = first_f is not None and last_f is not None and first_f >= 100 and last_f >= 100
            field_growth[f] = cagr(first_f, last_f, last_fy - first_fy) if ok and last_fy else np.nan
        sap, _ = latest_value(d, "SAP.5T8", 2015)
        rows.append({
            "iso3": iso, "supply_year": total_year, "graduates_total": total,
            "supply_vintage": vintage if pd.notna(total) else "missing",
            "sap_5t8": sap,
            "supply_first_year": first_year, "graduates_first": first,
            "graduate_growth_pct": growth,
            **{f"field_growth_{f}": field_growth[f] for f in FIELDS},
            "share_sum_raw": share_sum, "field_shares_complete": complete,
            **{f"share_{f}": shares[f] for f in FIELDS},
            "field_year_min": min(years) if years else None,
            "field_year_max": max(years) if years else None,
        })
    return pd.DataFrame(rows)


def override_us(supply: pd.DataFrame) -> pd.DataFrame:
    ip = pd.read_csv(ROOT / CFG["paths"]["ipeds_tidy"])
    ip["cip2"] = ip.cip2.astype(str).str.zfill(2)
    ip["field"] = ip.cip2.map(CIP_TO_FIELD)
    ip = ip.dropna(subset=["field"])
    g = ip.groupby(["year", "field"], as_index=False).completions.sum()
    g["share"] = g.completions / g.groupby("year").completions.transform("sum")
    latest = 2024
    first = 2015
    sh = g[g.year == latest].set_index("field")["share"].reindex(FIELDS).fillna(0)
    sh = sh / sh.sum()
    total = float(g[g.year == latest].completions.sum())
    first_total = float(g[g.year == first].completions.sum())
    idx = supply.index[supply.iso3 == "USA"]
    supply.loc[idx, "supply_year"] = latest
    supply.loc[idx, "graduates_total"] = total
    supply.loc[idx, "supply_first_year"] = first
    supply.loc[idx, "graduates_first"] = first_total
    supply.loc[idx, "graduate_growth_pct"] = cagr(first_total, total, latest - first)
    supply.loc[idx, "field_shares_complete"] = True
    supply.loc[idx, "share_sum_raw"] = 1.0
    supply.loc[idx, "field_year_min"] = latest
    supply.loc[idx, "field_year_max"] = latest
    for f in FIELDS:
        supply.loc[idx, f"share_{f}"] = float(sh[f])
        a = g[(g.year == first) & (g.field == f)].completions.sum()
        b = g[(g.year == latest) & (g.field == f)].completions.sum()
        supply.loc[idx, f"field_growth_{f}"] = cagr(float(a), float(b), latest - first)
    return supply


def override_china(supply: pd.DataFrame) -> pd.DataFrame:
    ch = pd.read_csv(ROOT / CFG["paths"]["china_tidy"])
    total = float(ch.total_2024.iloc[0])
    sh = ch.groupby("field").graduates.sum().reindex(FIELDS).fillna(0)
    sh = sh / sh.sum()
    idx = supply.index[supply.iso3 == "CHN"]
    old_total = float(supply.loc[idx, "graduates_total"].iloc[0]) if len(idx) else np.nan
    old_year = int(supply.loc[idx, "supply_year"].iloc[0]) if len(idx) and pd.notna(supply.loc[idx, "supply_year"].iloc[0]) else 2024
    first_total = float(supply.loc[idx, "graduates_first"].iloc[0]) if len(idx) else np.nan
    first_year = int(supply.loc[idx, "supply_first_year"].iloc[0]) if len(idx) and pd.notna(supply.loc[idx, "supply_first_year"].iloc[0]) else 2015
    if pd.isna(old_total):
        supply = pd.concat([supply, pd.DataFrame([{"iso3": "CHN"}])], ignore_index=True)
        idx = supply.index[supply.iso3 == "CHN"]
    supply.loc[idx, "supply_year"] = 2024
    supply.loc[idx, "graduates_total"] = total
    supply.loc[idx, "supply_first_year"] = first_year
    supply.loc[idx, "graduates_first"] = first_total
    supply.loc[idx, "graduate_growth_pct"] = cagr(first_total, total, 2024 - first_year) if first_total else np.nan
    supply.loc[idx, "field_shares_complete"] = True
    supply.loc[idx, "share_sum_raw"] = 1.0
    supply.loc[idx, "field_year_min"] = 2022
    supply.loc[idx, "field_year_max"] = 2022
    for f in FIELDS:
        supply.loc[idx, f"share_{f}"] = float(sh[f])
        supply.loc[idx, f"field_growth_{f}"] = supply.loc[idx, "graduate_growth_pct"].iloc[0]
    return supply


def bridge_missing_shares(supply: pd.DataFrame, m2: pd.DataFrame) -> pd.DataFrame:
    supply = supply.merge(m2[["iso3", "country", "group", "income_group"]], on="iso3", how="left")
    supply["supply_bridge"] = False
    # Fill missing graduate totals with the income-group median gross graduation
    # ratio applied to the country's own UIS school-age population.
    supply["ggr_proxy"] = supply.graduates_total / (supply.sap_5t8 / 5)
    ggr_med = supply.groupby("income_group").ggr_proxy.median()
    growth_med = supply.groupby("income_group").graduate_growth_pct.median()
    for i, r in supply.iterrows():
        if pd.notna(r.graduates_total) or pd.isna(r.sap_5t8) or pd.isna(r.income_group):
            continue
        g = ggr_med.get(r.income_group, np.nan)
        if pd.isna(g):
            continue
        total = float(g) * float(r.sap_5t8) / 5
        gr = growth_med.get(r.income_group, np.nan)
        supply.loc[i, "graduates_total"] = total
        supply.loc[i, "supply_year"] = 2024
        supply.loc[i, "graduate_growth_pct"] = gr
        supply.loc[i, "graduates_first"] = total / (1 + gr / 100) ** 9 if pd.notna(gr) else np.nan
        supply.loc[i, "supply_first_year"] = 2015
        supply.loc[i, "supply_vintage"] = "income_median_ggr"
        supply.loc[i, "supply_bridge"] = True
        for f in FIELDS:
            supply.loc[i, f"field_growth_{f}"] = gr
    # Rows with a total but no growth trend (Brazil, Ireland) inherit the
    # income-group median growth; field growth is set equal to it.
    for i, r in supply.iterrows():
        if pd.notna(r.graduates_total) and pd.isna(r.graduate_growth_pct) and pd.notna(r.income_group):
            gr = growth_med.get(r.income_group, np.nan)
            if pd.notna(gr):
                supply.loc[i, "graduate_growth_pct"] = gr
                for f in FIELDS:
                    supply.loc[i, f"field_growth_{f}"] = gr
    # Global median for countries without a usable field distribution.
    median = supply[supply.field_shares_complete][[f"share_{f}" for f in FIELDS]].median()
    for i, r in supply.iterrows():
        if not r.field_shares_complete:
            supply.loc[i, [f"share_{f}" for f in FIELDS]] = median.values
            supply.loc[i, "supply_bridge"] = True
    # Renormalise every row.
    s = supply[[f"share_{f}" for f in FIELDS]].sum(axis=1)
    for f in FIELDS:
        supply[f"share_{f}"] = supply[f"share_{f}"] / s
    return supply



def load_occupation() -> pd.DataFrame:
    o = pd.read_csv(ROOT / CFG["paths"]["ilostat_occupation"])
    o["occ"] = o.classif1.str.extract(r"OCU_ISCO08_(\d)")[0]
    o = o[o.occ.isin(list("123456789"))].copy()
    p = o.pivot_table(index=["iso3", "year"], columns="occ", values="employment_thousands", aggfunc="mean")
    # Keep years with at least six of the nine ISCO-08 groups (Japan lacks 3 and 7).
    p = p.dropna(thresh=6)
    p = p[p.sum(axis=1) > 0]
    shares = p.div(p.sum(axis=1), axis=0)
    shares.columns = [f"occ_share_{c}" for c in shares.columns]
    shares["employment_thousands"] = p.sum(axis=1)
    shares["occ_bridge"] = False
    shares = shares.reset_index()
    # China: 2020 census seven-group bridge; held constant after 2020 and
    # scaled to the M2 2025 employment total.
    m2 = pd.read_csv(ROOT / CFG["paths"]["m2_summary"])
    china_total = float(m2.loc[m2.iso3 == "CHN", "employment_2025_m"].iloc[0]) * 1000
    china = pd.DataFrame([{**{"iso3": "CHN", "year": 2020, "employment_thousands": china_total, "occ_bridge": True},
                           **{f"occ_share_{k}": v / sum(CHINA_OCC_2020.values()) for k, v in CHINA_OCC_2020.items()}}])
    # Four M2 economies (CAN, NZL, SAU, ZAF) have no ISCO-08 series in ILOSTAT.
    # Bridge them with the global median distribution of the latest available year.
    share_cols = [f"occ_share_{i}" for i in "123456789"]
    med = shares.sort_values("year").groupby("iso3").tail(1)[share_cols].median()
    missing = [x for x in m2.iso3.dropna().unique() if x not in set(shares.iso3) and x != "CHN"]
    bridge = []
    for iso in missing:
        tot = float(m2.loc[m2.iso3 == iso, "employment_2025_m"].iloc[0]) * 1000
        bridge.append({"iso3": iso, "year": 2020, "employment_thousands": tot, "occ_bridge": True,
                       **{c: float(med[c]) for c in share_cols}})
    return pd.concat([shares, china, pd.DataFrame(bridge)], ignore_index=True)


def latest_occupation(occ: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for iso, d in occ.groupby("iso3"):
        d = d[d.year >= 2021].sort_values("year")
        if d.empty:
            d = occ[occ.iso3 == iso].sort_values("year")
        r = d.iloc[-1].to_dict()
        rows.append(r)
    return pd.DataFrame(rows)


def occupation_growth(occ: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for iso, d in occ.groupby("iso3"):
        d = d[d.year >= 2015].sort_values("year")
        if d.empty:
            continue
        first, last = d.iloc[0], d.iloc[-1]
        yrs = int(last.year - first.year)
        row = {"iso3": iso, "occ_first_year": int(first.year), "occ_last_year": int(last.year)}
        for c in [f"occ_share_{i}" for i in "123456789"]:
            row[f"occ_growth_{c[-1]}"] = cagr(first[c], last[c], yrs) if yrs > 0 else np.nan
        rows.append(row)
    return pd.DataFrame(rows)


def mismatch_latest() -> pd.DataFrame:
    m = pd.read_csv(ROOT / CFG["paths"]["ilostat_mismatch"])
    m["kind"] = m.classif1.str.replace("SKN_NORM_", "", regex=False)
    w = m.pivot_table(index=["iso3", "year"], columns="kind", values="persons_thousands", aggfunc="first").reset_index()
    w["overqualification_rate"] = w.OVER / w.TOTAL * 100
    w = w[w.year >= 2021].sort_values("year").groupby("iso3").tail(1)
    return w[["iso3", "year", "overqualification_rate", "TOTAL"]].rename(columns={"year": "mismatch_year", "TOTAL": "tertiary_employment_thousands"})


def field_demand(occ_growth: pd.DataFrame) -> pd.DataFrame:
    out = occ_growth[["iso3", "occ_first_year", "occ_last_year"]].copy()
    og = occ_growth.set_index("iso3")
    for f, weights in FIELD_TO_OCC.items():
        vals = []
        for iso in out.iso3:
            num, den = 0.0, 0.0
            for o, w in weights.items():
                v = og.at[iso, f"occ_growth_{o}"] if iso in og.index else np.nan
                if pd.notna(v):
                    num += w * float(v)
                    den += w
            vals.append(num / den if den else np.nan)
        out[f"demand_growth_{f}"] = vals
    return out


def project_occupation_shares(occ: pd.DataFrame, iso: str, target: int = 2035) -> pd.Series:
    d = occ[(occ.iso3 == iso) & (occ.year >= 2015)].sort_values("year")
    if d.empty:
        return pd.Series({f"occ_share_{i}": np.nan for i in "123456789"})
    cols = [f"occ_share_{i}" for i in "123456789"]
    if len(d) < 4:
        s = d.iloc[-1][cols].astype(float)
    else:
        s = {}
        for c in cols:
            b = np.polyfit(d.year.astype(float), d[c].astype(float), 1)
            s[c] = max(0.0, float(np.polyval(b, target)))
        s = pd.Series(s)
    return s / s.sum() if s.sum() > 0 else s


def build_outputs() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    supply = pd.read_csv(OUT / "supply_summary.csv")
    supply = supply[supply.graduates_total.notna() & (supply.graduates_total > 0)].copy()
    occ = load_occupation()
    latest_occ = latest_occupation(occ)
    occ_growth = occupation_growth(occ)
    demand = field_demand(occ_growth)
    mis = mismatch_latest()
    m2 = pd.read_csv(ROOT / CFG["paths"]["m2_summary"])
    panel = pd.read_csv(ROOT / CFG["paths"]["m2_panel"])
    emp2035 = panel[(panel.scenario == "s1_baseline") & (panel.year == 2035)][["iso3", "employment_m"]].rename(columns={"employment_m": "employment_2035_m2_m"})

    df = supply.merge(latest_occ, on="iso3", how="left").merge(demand, on="iso3", how="left").merge(mis, on="iso3", how="left").merge(emp2035, on="iso3", how="left")
    # Use the M2 country name where available.
    df["country"] = df["country"].fillna(df["iso3"])
    df["employment_latest_thousands"] = df["employment_thousands"]
    df["employment_growth_pct"] = np.nan
    df["employment_2035_thousands"] = np.nan
    df["training_need_2035_thousands"] = np.nan
    df["training_need_share_pct"] = np.nan
    df["declining_jobs_2035_thousands"] = np.nan
    df["overqualified_pool_thousands"] = np.nan

    for i, r in df.iterrows():
        iso = r.iso3
        d = occ[(occ.iso3 == iso) & (occ.year >= 2015)].sort_values("year")
        if d.empty:
            continue
        first, last = d.iloc[0], d.iloc[-1]
        yrs = int(last.year - first.year)
        eg = cagr(first.employment_thousands, last.employment_thousands, yrs) if yrs > 0 else np.nan
        df.loc[i, "employment_growth_pct"] = eg
        if pd.notna(r.employment_2035_m2_m):
            e35 = float(r.employment_2035_m2_m) * 1000
        else:
            g = 0.0 if pd.isna(eg) else max(-2.0, min(2.0, eg))
            e35 = float(last.employment_thousands) * (1 + g / 100) ** (2035 - int(last.year))
        df.loc[i, "employment_2035_thousands"] = e35
        s35 = project_occupation_shares(occ, iso, 2035)
        if s35.notna().any() and s35.sum() > 0:
            s35 = s35 / s35.sum()
        e24 = float(last.employment_thousands)
        decline = 0.0
        for o in "123456789":
            s24o, s35o = last.get(f"occ_share_{o}"), s35.get(f"occ_share_{o}")
            if pd.isna(s24o) or pd.isna(s35o):
                continue
            decline += max(0.0, e24 * float(s24o) - e35 * float(s35o))
        over_rate = r.overqualification_rate
        tertiary = r.tertiary_employment_thousands
        over_pool = (over_rate / 100 * tertiary) if pd.notna(over_rate) and pd.notna(tertiary) else np.nan
        # A bridged occupation distribution with a growing workforce produces a
        # mechanical zero; leave it missing rather than report "no training need".
        if r.get("occ_bridge", False) and decline == 0 and pd.isna(over_pool):
            continue
        df.loc[i, "declining_jobs_2035_thousands"] = decline
        df.loc[i, "overqualified_pool_thousands"] = over_pool
        df.loc[i, "training_need_2035_thousands"] = decline + (over_pool if pd.notna(over_pool) else 0.0)
        df.loc[i, "training_need_share_pct"] = (decline + (over_pool if pd.notna(over_pool) else 0.0)) / e24 * 100 if e24 > 0 else np.nan

    # Field gaps and mismatch index.
    for f in FIELDS:
        df[f"field_gap_{f}"] = df[f"field_growth_{f}"] - df[f"demand_growth_{f}"]
    mismatch, excess = [], []
    for _, row in df.iterrows():
        sh = pd.Series({f: row[f"share_{f}"] for f in FIELDS})
        gp = pd.Series({f: row[f"field_gap_{f}"] for f in FIELDS})
        avail = sh.notna() & gp.notna()
        if avail.any():
            w = sh[avail] / sh[avail].sum()
            mismatch.append(float((w * (gp[avail] > 10)).sum()))
            excess.append(float((w * gp[avail].clip(lower=0)).sum()))
        else:
            mismatch.append(np.nan)
            excess.append(np.nan)
    df["mismatch_share"] = mismatch
    df["excess_supply_index"] = excess
    df["graduate_minus_employment_pp"] = df["graduate_growth_pct"] - df["employment_growth_pct"]

    df.to_csv(OUT / "country_summary.csv", index=False)

    # Field panel: latest supply/demand gap by country-field.
    rows = []
    for _, r in df.iterrows():
        for f in FIELDS:
            rows.append({
                "iso3": r.iso3, "country": r.country, "field": f, "field_name": FIELD_LABELS[f],
                "graduates_total": r.graduates_total, "graduate_share": r[f"share_{f}"],
                "graduates_field": r.graduates_total * r[f"share_{f}"],
                "supply_growth_pct": r[f"field_growth_{f}"], "demand_growth_pct": r[f"demand_growth_{f}"],
                "gap_pp": r[f"field_gap_{f}"], "mismatch_flag": bool(r[f"field_gap_{f}"] > 10) if pd.notna(r[f"field_gap_{f}"]) else False,
                "supply_bridge": r.supply_bridge,
            })
    field_panel = pd.DataFrame(rows)
    field_panel.to_csv(OUT / "field_panel.csv", index=False)

    # Occupation panel: latest and 2035.
    orows = []
    for _, r in df.iterrows():
        iso = r.iso3
        d = occ[(occ.iso3 == iso) & (occ.year >= 2015)].sort_values("year")
        if d.empty:
            continue
        last = d.iloc[-1]
        s35 = project_occupation_shares(occ, iso, 2035)
        e24 = float(last.employment_thousands)
        e35 = float(r.employment_2035_thousands) if pd.notna(r.employment_2035_thousands) else e24
        for o in "123456789":
            e24o = e24 * float(last[f"occ_share_{o}"])
            e35o = e35 * float(s35.get(f"occ_share_{o}", np.nan))
            orows.append({
                "iso3": iso, "country": r.country, "occupation": o,
                "employment_2024_thousands": e24o, "share_2024": float(last[f"occ_share_{o}"]),
                "share_2035": float(s35.get(f"occ_share_{o}", np.nan)),
                "employment_2035_thousands": e35o, "change_thousands": e35o - e24o,
                "declining_jobs_thousands": max(0.0, e24o - e35o),
                "overqualified_pool_thousands": (r.overqualified_pool_thousands * float(last[f"occ_share_{o}"])) if pd.notna(r.overqualified_pool_thousands) else 0.0,
            })
    occ_panel = pd.DataFrame(orows)
    occ_panel["training_need_thousands"] = occ_panel.declining_jobs_thousands + occ_panel.overqualified_pool_thousands
    occ_panel.to_csv(OUT / "occupation_panel.csv", index=False)
    reallocation_scenarios(df)

    return df, field_panel, occ_panel


GROUP_COLORS = {"G7": "#1f4e79", "Other advanced": "#2e75b6", "Emerging": "#c55a11"}


def make_figures(df: pd.DataFrame, field_panel: pd.DataFrame, occ_panel: pd.DataFrame) -> None:
    m2 = pd.read_csv(ROOT / CFG["paths"]["m2_summary"])
    d = df[df.group.notna()].copy()
    # Figure 1: graduate supply growth, 2015-2024.
    f1 = d.dropna(subset=["graduate_growth_pct"]).sort_values("graduate_growth_pct")
    fig, ax = plt.subplots(figsize=(7.2, 10))
    ax.barh(f1.iso3, f1.graduate_growth_pct,
            color=[GROUP_COLORS.get(g, "#7f7f7f") for g in f1.group], height=0.75)
    ax.axvline(0, color="black", lw=0.8)
    ax.set_xlabel("Annual graduate supply growth, 2015-2024 (%)")
    ax.set_title("Graduate supply is outpacing the workforce in most economies", loc="left", fontsize=11, weight="bold")
    for i, (v, iso) in enumerate(zip(f1.graduate_growth_pct, f1.iso3)):
        lab = "0.0" if abs(v) < 0.05 else f"{v:.1f}"
        ax.text(v + (0.1 if v >= 0 else -0.1), i, lab, va="center",
                ha="left" if v >= 0 else "right", fontsize=6.5)
    ax.set_xlim(min(-2, f1.graduate_growth_pct.min() - 1), f1.graduate_growth_pct.max() + 1.2)
    ax.tick_params(axis="y", labelsize=7)
    handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in GROUP_COLORS.values()]
    ax.legend(handles, GROUP_COLORS.keys(), frameon=False, fontsize=7, loc="lower right")
    fig.text(0.01, 0.005, "Source: UNESCO UIS (GGR.6T7 x SAP.5T8), NCES IPEDS, China MOE; author's calculations.",
             fontsize=6, color="#555555")
    fig.tight_layout(rect=(0, 0.015, 1, 1))
    fig.savefig(FIG / "fig1_graduate_supply_growth.png", dpi=220)
    plt.close(fig)

    # Figure 2: field-level supply minus demand growth.
    fp = field_panel[field_panel.iso3.isin(d.iso3)].copy()
    order = d.dropna(subset=["mismatch_share"]).sort_values("mismatch_share", ascending=False).iso3.tolist()
    order += [x for x in d.iso3 if x not in order]
    mat = fp.pivot_table(index="iso3", columns="field", values="gap_pp").reindex(order)[FIELDS]
    fig, ax = plt.subplots(figsize=(8.2, 11))
    cmap = plt.get_cmap("RdBu_r").copy()
    cmap.set_bad("#e6e6e6")
    im = ax.imshow(mat.values, cmap=cmap, vmin=-15, vmax=15, aspect="auto")
    ax.set_xticks(range(len(FIELDS)), [FIELD_LABELS[f] for f in FIELDS], rotation=35, ha="right", fontsize=7)
    ax.set_yticks(range(len(order)), order, fontsize=7)
    ax.set_title("Where graduate supply runs ahead of occupational demand", loc="left", fontsize=11, weight="bold")
    cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
    cb.set_label("Supply growth minus demand growth (pp, 2015-2024)", fontsize=7)
    cb.ax.tick_params(labelsize=6)
    fig.text(0.01, 0.005, "Demand growth is the employment growth of the ISCO-08 occupations that absorb each field. Red = oversupply.",
             fontsize=6, color="#555555")
    fig.tight_layout(rect=(0, 0.015, 1, 1))
    fig.savefig(FIG / "fig2_field_mismatch_heatmap.png", dpi=220)
    plt.close(fig)

    # Figure 3: overqualification and AI exposure.
    s = d.merge(m2[["iso3", "exposure_share"]], on="iso3", how="left").dropna(subset=["overqualification_rate", "exposure_share"])
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    for g, color in GROUP_COLORS.items():
        x = s[s.group == g]
        ax.scatter(x.exposure_share * 100, x.overqualification_rate, s=x.graduates_total / 8000 + 18,
                   color=color, alpha=0.75, edgecolor="white", linewidth=0.5, label=g)
    for _, r in s.iterrows():
        if r.iso3 in {"USA", "IND", "DEU", "GBR", "BRA", "JPN", "KOR", "ESP", "FRA", "ITA", "CAN", "AUS", "MEX", "TUR"}:
            ax.annotate(r.iso3, (r.exposure_share * 100, r.overqualification_rate),
                        xytext=(3, 3), textcoords="offset points", fontsize=6.5)
    ax.set_xlabel("Share of employment exposed to AI (%)")
    ax.set_ylabel("Overqualification rate, tertiary workers (%)")
    ax.set_title("AI exposure and graduate overqualification pull in opposite directions", loc="left", fontsize=10.5, weight="bold")
    ax.legend(frameon=False, fontsize=7)
    ax.grid(alpha=0.25, lw=0.5)
    fig.text(0.01, 0.005, "Source: ILOSTAT normative mismatch (latest year), M2 AI exposure; bubble size = annual graduates.",
             fontsize=6, color="#555555")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(FIG / "fig3_overqualification_exposure.png", dpi=220)
    plt.close(fig)

    # Figure 5: static field-reallocation scenarios.
    sc = pd.read_csv(OUT / "scenario_global.csv")
    sc = sc[sc.scope == "40 economies"].set_index("scenario")
    order = ["s0_baseline", "s1_rebalance_10", "s2_stem_10", "s3_rebalance_20"]
    labs = ["Baseline", "Rebalance\n10pp", "STEM\n10pp", "Rebalance\n20pp"]
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.4))
    for ax, col, title in [(axes[0], "mismatch_share_pct", "Graduates in oversupplied fields (%)"),
                           (axes[1], "excess_supply_index", "Excess-supply index")]:
        vals = [sc.loc[k, col] for k in order]
        bars = ax.bar(labs, vals, color=["#7f7f7f", "#2e8b57", "#d98c00", "#1f4e79"])
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 0.2, f"{v:.1f}", ha="center", fontsize=8)
        ax.set_title(title, fontsize=9)
        ax.set_ylim(0, max(vals) * 1.2)
    fig.suptitle("Moving graduates out of oversupplied fields: shortage fields beat STEM expansion", fontsize=11, weight="bold", x=0.01, ha="left")
    fig.text(0.01, 0.005, "Static diagnostic: 10 or 20 percentage points of each cohort moved from fields with a gap above 10pp; field gaps held fixed. 34 countries with mismatch data.",
             fontsize=6, color="#555555")
    fig.tight_layout(rect=(0, 0.03, 1, 0.93))
    fig.savefig(FIG / "fig5_reallocation_scenarios.png", dpi=220)
    plt.close(fig)

    # Figure 4: training need by 2035, top 20.
    t = d.dropna(subset=["training_need_share_pct"]).nlargest(20, "training_need_share_pct").sort_values("training_need_share_pct")
    fig, ax = plt.subplots(figsize=(7.4, 6.2))
    dec = t.declining_jobs_2035_thousands / t.employment_latest_thousands * 100
    over = t.overqualified_pool_thousands.fillna(0) / t.employment_latest_thousands * 100
    ax.barh(t.iso3, dec, color="#c55a11", label="Jobs in declining occupations")
    ax.barh(t.iso3, over, left=dec, color="#2e75b6", label="Overqualified pool")
    for i, v in enumerate(t.training_need_share_pct):
        ax.text(v + 0.4, i, f"{v:.0f}%", va="center", fontsize=7)
    ax.set_xlabel("Workers needing training or redeployment by 2035 (% of employment)")
    ax.set_title("Training need: shrinking occupations plus the overqualified pool", loc="left", fontsize=10.5, weight="bold")
    ax.legend(frameon=False, fontsize=7, loc="lower right")
    ax.tick_params(axis="y", labelsize=7)
    fig.text(0.01, 0.005, "Declining jobs = occupation employment lost between 2024 and the M2 2035 baseline; overqualified = ILOSTAT rate x tertiary employment.",
             fontsize=6, color="#555555")
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(FIG / "fig4_training_need.png", dpi=220)
    plt.close(fig)


SCENARIOS = {
    "s0_baseline": (0.0, None),
    "s1_rebalance_10": (0.10, "shortage"),
    "s2_stem_10": (0.10, "stem"),
    "s3_rebalance_20": (0.20, "shortage"),
}


def reallocation_scenarios(df: pd.DataFrame) -> pd.DataFrame:
    """Static field-mix scenarios: move graduates out of oversupplied fields.

    The exercise is deliberately mechanical. It reallocates a share of each
    country's graduate cohort from fields with a supply-demand gap above 10
    points to either shortage fields (gap < 0) or engineering/ICT, then
    recomputes the graduate-weighted mismatch and excess-supply indices with
    the observed field gaps held fixed. It is a diagnostic of composition, not
    a forecast of reform.
    """
    rows = []
    for _, r in df.iterrows():
        sh = pd.Series({f: r[f"share_{f}"] for f in FIELDS}, dtype=float)
        gap = pd.Series({f: r[f"field_gap_{f}"] for f in FIELDS}, dtype=float)
        avail = sh.notna() & gap.notna()
        if avail.sum() < 6 or pd.isna(r.graduates_total):
            continue
        sh, gap = sh[avail], gap[avail]
        sh = sh / sh.sum()
        donors = gap[gap > 10].index
        shortage = gap[gap < 0].index
        stem = [f for f in ["F600", "F700"] if f in gap.index]
        for scen, (amount, target) in SCENARIOS.items():
            new = sh.copy()
            rec = shortage if target == "shortage" else stem
            if amount > 0 and len(donors) > 0 and len(rec) > 0:
                donor_pool = new[donors].sum()
                take = min(amount, donor_pool * 0.5)
                rec_pool = new[rec].sum()
                if take > 0 and rec_pool > 0:
                    new[donors] -= take * new[donors] / donor_pool
                    new[rec] += take * new[rec] / rec_pool
            rows.append({
                "iso3": r.iso3, "scenario": scen, "reallocated_pp": amount * 100,
                "mismatch_share": float((new * (gap > 10)).sum()),
                "excess_supply_index": float((new * gap.clip(lower=0)).sum()),
                "graduates_total": float(r.graduates_total),
            })
    out = pd.DataFrame(rows)
    out.to_csv(OUT / "scenario_summary.csv", index=False)
    glob = []
    for scope, d in [("40 economies", out[out.iso3.isin(df[df.group.notna()].iso3)]), ("All countries", out)]:
        for scen, g in d.groupby("scenario"):
            glob.append({
                "scope": scope, "scenario": scen, "countries": g.iso3.nunique(),
                "mismatch_share_pct": (g.mismatch_share * g.graduates_total).sum() / g.graduates_total.sum() * 100,
                "excess_supply_index": (g.excess_supply_index * g.graduates_total).sum() / g.graduates_total.sum(),
            })
    pd.DataFrame(glob).to_csv(OUT / "scenario_global.csv", index=False)
    return out


def global_summary(df: pd.DataFrame) -> pd.DataFrame:
    rows = []
    scopes = [("40 economies", df[df.group.notna()]), ("All countries", df)]
    for name, d in scopes:
        if d.empty:
            continue
        t = d[d.training_need_2035_thousands.notna()]
        m = d[d.mismatch_share.notna() & d.graduates_total.notna()]
        o = d[d.overqualification_rate.notna() & d.tertiary_employment_thousands.notna()]
        rows.append({
            "scope": name, "countries": d.iso3.nunique(),
            "training_countries": t.iso3.nunique(), "mismatch_countries": m.iso3.nunique(),
            "graduates_total_m": d.graduates_total.sum() / 1e6,
            "employment_m": t.employment_latest_thousands.sum() / 1000,
            "training_need_2035_m": t.training_need_2035_thousands.sum() / 1000,
            "training_need_share_pct": t.training_need_2035_thousands.sum() / t.employment_latest_thousands.sum() * 100 if len(t) else np.nan,
            "mismatch_share_pct": (m.mismatch_share * m.graduates_total).sum() / m.graduates_total.sum() * 100 if len(m) else np.nan,
            "excess_supply_index": (m.excess_supply_index * m.graduates_total).sum() / m.graduates_total.sum() if len(m) else np.nan,
            "overqualification_rate_pct": (o.overqualification_rate * o.tertiary_employment_thousands).sum() / o.tertiary_employment_thousands.sum() if len(o) else np.nan,
        })
    return pd.DataFrame(rows)


def main() -> None:
    wide = load_supply()
    wide = wide[wide.iso3.str.match(r"^[A-Z]{3}$")]
    supply = supply_rows(wide)
    supply = override_us(supply)
    supply = override_china(supply)
    m2 = pd.read_csv(ROOT / CFG["paths"]["m2_summary"])
    supply = bridge_missing_shares(supply, m2)
    countries = pd.read_csv(ROOT / "data/education/uis/uis_countries.csv").rename(columns={"country": "country_uis"})
    supply = supply.merge(countries, on="iso3", how="left")
    supply["country"] = supply.get("country", pd.Series(index=supply.index, dtype=object)).fillna(supply.country_uis).fillna(supply.iso3)
    supply.to_csv(OUT / "supply_summary.csv", index=False)
    df, field_panel, occ_panel = build_outputs()
    make_figures(df, field_panel, occ_panel)
    gs = global_summary(df)
    gs.to_csv(OUT / "global_summary.csv", index=False)
    print(df.shape, field_panel.shape, occ_panel.shape)
    print(df[["iso3", "graduates_total", "mismatch_share", "excess_supply_index", "overqualification_rate", "training_need_2035_thousands", "training_need_share_pct"]].head(8).to_string(index=False))
    print(df[df.iso3.isin(["USA", "CHN", "IND", "DEU", "GBR", "JPN"])][
        ["iso3", "graduates_total", "mismatch_share", "excess_supply_index", "overqualification_rate", "training_need_2035_thousands", "training_need_share_pct"]].to_string(index=False))
    print(gs.to_string(index=False))


if __name__ == "__main__":
    main()
