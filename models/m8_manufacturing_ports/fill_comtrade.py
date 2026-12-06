#!/usr/bin/env python3
"""Fill missing Comtrade sides so each country has total and China imports in
the same year. Uses the existing extract and makes one request per missing
cell, with a pause to stay inside the public quota."""
from pathlib import Path
import json
import time
import urllib.request

import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
OUT = (HERE / CFG["paths"]["data"]).resolve()

CODE = {
    "USA": 842, "CHN": 156, "IND": 699, "JPN": 392, "DEU": 276, "GBR": 826,
    "FRA": 251, "ITA": 380, "CAN": 124, "BRA": 76, "RUS": 643, "KOR": 410,
    "AUS": 36, "ESP": 724, "MEX": 484, "IDN": 360, "TUR": 792, "SAU": 682,
    "NLD": 528, "CHE": 756, "POL": 616, "SWE": 752, "BEL": 56, "ARG": 32,
    "NOR": 578, "AUT": 40, "ARE": 784, "ISR": 376, "IRL": 372, "DNK": 208,
    "SGP": 702, "CZE": 203, "PRT": 620, "GRC": 300, "FIN": 246, "NZL": 554,
    "NGA": 566, "EGY": 818, "ZAF": 710, "PHL": 608,
}


def query(code, year, partner):
    url = (
        "https://comtradeapi.un.org/public/v1/preview/C/A/HS"
        f"?reporterCode={code}&period={year}&partnerCode={partner}&flowCode=M&cmdCode=TOTAL"
    )
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read().decode())
    except Exception as exc:  # noqa: BLE001
        print("  error", code, year, partner, exc)
        return None
    if d.get("data"):
        return float(d["data"][0].get("primaryValue") or 0)
    return None


p = OUT / "comtrade_china_imports.csv"
df = pd.read_csv(p)
for i, r in df.iterrows():
    iso = r.ISO3
    if iso not in CODE or iso == "CHN":
        continue
    has_t = pd.notna(r.get("imports_total_usd"))
    has_c = pd.notna(r.get("imports_china_usd"))
    year = 2024 if (r.get("year_total") == 2024 or r.get("year_china") == 2024) else 2023
    if has_t and has_c and r.get("year_total") == r.get("year_china"):
        continue
    if not has_t:
        v = query(CODE[iso], year, 0)
        if v is not None:
            df.at[i, "imports_total_usd"] = v
            df.at[i, "year_total"] = year
        time.sleep(2)
    if not has_c:
        v = query(CODE[iso], year, 156)
        if v is not None:
            df.at[i, "imports_china_usd"] = v
            df.at[i, "year_china"] = year
        time.sleep(2)
df.to_csv(p, index=False)
ok = df.dropna(subset=["imports_total_usd", "imports_china_usd"])
ok = ok[ok.year_total == ok.year_china]
print("consistent rows", len(ok), "of", len(df))
print(ok[["ISO3", "year_total", "imports_total_usd", "imports_china_usd"]].to_string(index=False))
