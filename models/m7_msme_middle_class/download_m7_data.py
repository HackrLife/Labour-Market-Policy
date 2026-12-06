#!/usr/bin/env python3
"""Download M7 inputs: Eurostat SBS size-class data, US Census SUSB,
World Bank PIP distribution data, and official China/India SME calibration points.

Eurostat SBS (sbs_sc_ovw) gives employment and value added by enterprise size
class for the EU, 2021 onwards. US SUSB gives employment by enterprise size
class, 2017-2022. PIP gives median welfare and the Gini for the latest survey
year in each of the 40 economies. China and India SME shares are official
single-point calibrations, recorded with their sources.
"""
from pathlib import Path
import io
import json
import time
import urllib.request

import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
ISO = list(CFG["countries"])
OUT = (HERE / CFG["paths"]["data"]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
RAW = OUT / "raw"
RAW.mkdir(exist_ok=True)

EU_GEO = {  # Eurostat geo code -> ISO3, only the EU members in the 40-economy set
    "AT": "AUT", "BE": "BEL", "CZ": "CZE", "DK": "DNK", "FI": "FIN", "FR": "FRA",
    "DE": "DEU", "GR": "GRC", "IE": "IRL", "IT": "ITA", "NL": "NLD", "PL": "POL",
    "PT": "PRT", "ES": "ESP", "SE": "SWE",
}
SIZES = ["0-9", "10-19", "20-49", "50-249", "GE250"]


def get(url, tries=4, timeout=90):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as exc:  # noqa: BLE001
            print(f"  retry {i + 1}/{tries}: {exc}")
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"failed: {url}")


def eurostat_jsonstat(payload):
    d = json.loads(payload)
    dims = d["id"]
    sizes = d["size"]
    cats = {dim: d["dimension"][dim]["category"]["index"] for dim in dims}
    rows = []
    for flat, value in d["value"].items():
        flat = int(flat)
        coords = {}
        rem = flat
        for dim, n in zip(reversed(dims), reversed(sizes)):
            coords[dim] = rem % n
            rem //= n
        rec = {dim: list(cats[dim])[list(cats[dim].values()).index(coords[dim])] for dim in dims}
        rec["value"] = value
        rows.append(rec)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- Eurostat SBS
frames = []
for code, name in {"EMP_NR": "employment", "AV_MEUR": "value_added_meur"}.items():
    url = (
        "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sbs_sc_ovw"
        f"?format=JSON&lang=EN&indic_sbs={code}&nace_r2=B-S_X_O_S94"
        "&time=2021&time=2022&time=2023&time=2024"
    )
    print("Eurostat", code)
    payload = get(url)
    (RAW / f"eurostat_sbs_{code}.json").write_bytes(payload)
    df = eurostat_jsonstat(payload)
    df = df[df.geo.isin(EU_GEO)]
    df["ISO3"] = df.geo.map(EU_GEO)
    df["indicator"] = name
    frames.append(df[["ISO3", "geo", "time", "size_emp", "indicator", "value"]])
euro = pd.concat(frames, ignore_index=True)
euro.to_csv(OUT / "eurostat_sbs_size.csv", index=False)
print("Eurostat rows", len(euro), "countries", euro.ISO3.nunique())

# ---------------------------------------------------------------- US SUSB
rows = []
for year in range(2017, 2023):
    url = f"https://www2.census.gov/programs-surveys/susb/tables/{year}/us_state_naics_detailedsizes_{year}.xlsx"
    print("SUSB", year)
    payload = get(url, timeout=120)
    (RAW / f"susb_{year}.xlsx").write_bytes(payload)
    df = pd.read_excel(io.BytesIO(payload), sheet_name="US & states detailed sizes", header=2)
    us = df[df["State"].astype(str).str.zfill(2) == "00"]
    total = us[us["NAICS"].astype(str) == "--"]
    total_row = total[total["Enterprise Size"].astype(str).str.startswith("01:")]
    sme_row = total[total["Enterprise Size"].astype(str).str.startswith("19:")]
    if len(total_row) and len(sme_row):
        emp = float(total_row.Employment.iloc[0])
        sme = float(sme_row.Employment.iloc[0])
        rows.append({"ISO3": "USA", "year": year, "employment_total": emp,
                     "employment_sme": sme, "sme_employment_share": sme / emp})
pd.DataFrame(rows).to_csv(OUT / "susb_us.csv", index=False)
print("SUSB rows", len(rows))

# ---------------------------------------------------------------- PIP
pip_rows = []
for iso in ISO:
    url = f"https://api.worldbank.org/pip/v1/pip?country={iso}&povline=3.65&format=json"
    try:
        payload = get(url, timeout=60)
    except Exception as exc:  # noqa: BLE001
        print("PIP missing", iso, exc)
        continue
    d = json.loads(payload)
    if not d:
        continue
    latest = max(r["reporting_year"] for r in d)
    rec = [r for r in d if r["reporting_year"] == latest][0]
    pip_rows.append({
        "ISO3": iso, "year": int(latest), "median": rec.get("median"),
        "mean": rec.get("mean"), "gini": rec.get("gini"),
        "reporting_level": rec.get("reporting_level"), "welfare_type": rec.get("welfare_type"),
    })
pip = pd.DataFrame(pip_rows)
pip.to_csv(OUT / "pip_40.csv", index=False)
print("PIP rows", len(pip), "missing", sorted(set(ISO) - set(pip.ISO3)))

# ---------------------------------------------------------------- official calibration points
cal = pd.DataFrame([
    {"ISO3": "CHN", "year": 2026, "sme_employment_share": 0.80, "sme_value_added_share": 0.60,
     "basis": "urban employment", "source": "MIIT / State Council SME five-year plan, gov.cn, 3 September 2026"},
    {"ISO3": "IND", "year": 2023, "sme_employment_share": 110.99 / 565.0, "sme_value_added_share": 0.30,
     "basis": "110.99 million MSME jobs over 565 million total employed", "source": "MSME Annual Report 2022-23; PLFS 2022-23"},
])
cal.to_csv(OUT / "calibration_points.csv", index=False)

source = {
    "title": "M7 MSME and middle-class inputs",
    "retrieved": "2026-12-06",
    "sources": [
        {"name": "Eurostat structural business statistics by size class (sbs_sc_ovw)",
         "publisher": "Eurostat", "url": "https://ec.europa.eu/eurostat/databrowser/view/sbs_sc_ovw/default/table",
         "coverage": "2021-2024, EU members"},
        {"name": "US Census Statistics of US Businesses (SUSB), detailed enterprise size",
         "publisher": "US Census Bureau", "url": "https://www2.census.gov/programs-surveys/susb/tables/",
         "coverage": "2017-2022, United States"},
        {"name": "World Bank Poverty and Inequality Platform (PIP)",
         "publisher": "World Bank", "url": "https://api.worldbank.org/pip/v1/pip",
         "coverage": "latest survey 2015-2024, 40 economies"},
    ],
    "notes": "SME definitions differ: EU <250 employees, US <500 employees, China urban SMEs, India MSME sector. Comparisons are within-country trends, not levels.",
}
(OUT / "SOURCE.json").write_text(json.dumps(source, indent=2))
print("saved", OUT)
