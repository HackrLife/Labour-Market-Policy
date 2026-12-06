#!/usr/bin/env python3
"""Download M8 inputs: China import dependence (UN Comtrade), logistics
performance (World Bank LPI) and manufacturing employment (ILOSTAT).

Comtrade reporter codes follow the UN code list used by the public preview API
(USA 842, France 251 and India 699 differ from the M49 codes). Imports are
queried for the latest year 2024, falling back to 2023.
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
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

COMTRADE_CODE = {
    "USA": 842, "CHN": 156, "IND": 699, "JPN": 392, "DEU": 276, "GBR": 826,
    "FRA": 251, "ITA": 380, "CAN": 124, "BRA": 76, "RUS": 643, "KOR": 410,
    "AUS": 36, "ESP": 724, "MEX": 484, "IDN": 360, "TUR": 792, "SAU": 682,
    "NLD": 528, "CHE": 756, "POL": 616, "SWE": 752, "BEL": 56, "ARG": 32,
    "NOR": 578, "AUT": 40, "ARE": 784, "ISR": 376, "IRL": 372, "DNK": 208,
    "SGP": 702, "CZE": 203, "PRT": 620, "GRC": 300, "FIN": 246, "NZL": 554,
    "NGA": 566, "EGY": 818, "ZAF": 710, "PHL": 608,
}


def get(url, timeout=60, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as exc:  # noqa: BLE001
            print("  retry", i + 1, exc)
            time.sleep(2 * (i + 1))
    return None


# ---------------------------------------------------------------- Comtrade
def comtrade(iso):
    code = COMTRADE_CODE[iso]
    out = {"ISO3": iso}
    for year in (2024, 2023):
        vals = {}
        for label, partner in [("total", 0), ("china", 156)]:
            url = (
                "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
                f"?reporterCode={code}&period={year}&partnerCode={partner}"
                "&flowCode=M&cmdCode=TOTAL"
            )
            payload = get(url, timeout=30)
            if payload:
                d = json.loads(payload)
                if d.get("data"):
                    vals[label] = float(d["data"][0].get("primaryValue") or 0)
        if len(vals) == 2:
            out.update({"imports_total_usd": vals["total"], "imports_china_usd": vals["china"], "year": year})
            return out
    return out


rows = []
with ThreadPoolExecutor(max_workers=6) as ex:
    futs = [ex.submit(comtrade, iso) for iso in ISO]
    for f in as_completed(futs):
        rows.append(f.result())
ct = pd.DataFrame(rows)
ct.to_csv(OUT / "comtrade_china_imports.csv", index=False)
print("Comtrade rows", len(ct), "with both", ct.dropna(subset=["imports_total_usd", "imports_china_usd"]).shape[0])

# ---------------------------------------------------------------- LPI
url = (
    "https://api.worldbank.org/v2/country/" + ";".join(ISO)
    + "/indicator/LP.LPI.OVRL.XQ?format=json&per_page=2000&date=2010:2026"
)
payload = get(url, timeout=90)
(RAW / "wdi_lpi.json").write_bytes(payload)
d = json.loads(payload)
lpi_rows = [
    {"ISO3": x["countryiso3code"], "year": int(x["date"]), "lpi": x["value"]}
    for x in d[1] if x["value"] is not None
]
lpi = pd.DataFrame(lpi_rows)
lpi.to_csv(OUT / "wdi_lpi.csv", index=False)
print("LPI rows", len(lpi), "countries", lpi.ISO3.nunique())

# ---------------------------------------------------------------- ILOSTAT
def ilo(iso):
    url = (
        "https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_ECO_NB_A"
        f"&format=csv&ref_area={iso}&timefrom=2021&timeto=2025"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "text/csv"})
        with urllib.request.urlopen(req, timeout=60) as r:
            df = pd.read_csv(r)
    except Exception as exc:  # noqa: BLE001
        return {"ISO3": iso, "error": str(exc)}
    df = df[(df.sex == "SEX_T") & df.classif1.isin(["ECO_AGGREGATE_MAN", "ECO_ISIC4_TOTAL"])]
    if df.empty:
        return {"ISO3": iso, "error": "no manufacturing rows"}
    latest = df.time.max()
    d = df[df.time == latest].set_index("classif1").obs_value
    return {
        "ISO3": iso, "year": int(latest),
        "employment_total_thousands": d.get("ECO_ISIC4_TOTAL"),
        "manufacturing_thousands": d.get("ECO_AGGREGATE_MAN"),
    }


rows = []
with ThreadPoolExecutor(max_workers=4) as ex:
    futs = [ex.submit(ilo, iso) for iso in ISO]
    for f in as_completed(futs):
        rows.append(f.result())
il = pd.DataFrame(rows)
err = il[il.get("error").notna()] if "error" in il else pd.DataFrame()
if len(err):
    print("ILO missing:", err[["ISO3", "error"]].to_string(index=False))
il = il[il.get("error").isna()].drop(columns=["error"])
il.to_csv(OUT / "ilostat_manufacturing.csv", index=False)
print("ILO rows", len(il), "countries", il.ISO3.nunique())

source = {
    "title": "M8 manufacturing, ports and China exposure inputs",
    "retrieved": "2026-12-06",
    "sources": [
        {"name": "UN Comtrade Database, public preview API", "publisher": "United Nations Statistics Division",
         "url": "https://comtradeapi.un.org/public/v1/preview/C/A/HS", "coverage": "2023-2024, goods imports"},
        {"name": "Logistics Performance Index", "publisher": "World Bank",
         "url": "https://api.worldbank.org/v2/indicator/LP.LPI.OVRL.XQ", "coverage": "2012-2023"},
        {"name": "ILOSTAT employment by economic activity", "publisher": "International Labour Organization",
         "url": "https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_ECO_NB_A", "coverage": "2021-2025"},
    ],
    "notes": "China import share is goods imports from China over total goods imports, total merchandise. Manufacturing employment is ISIC C. LPI is the overall score (1-5).",
}
(OUT / "SOURCE.json").write_text(json.dumps(source, indent=2))
print("saved", OUT)
