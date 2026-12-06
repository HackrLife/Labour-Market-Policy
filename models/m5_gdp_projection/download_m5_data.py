#!/usr/bin/env python3
"""Download M5 inputs: IMF WEO (October 2026 vintage, DataMapper API) and
World Bank WDI GDP, population and investment series for the 40 M1 economies.

All series are first-party: IMF World Economic Outlook database and the
World Bank World Development Indicators. Raw responses are kept alongside
the tidy extracts so the build is reproducible without re-downloading.
"""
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

WDI = {
    "NY.GDP.MKTP.KD": "gdp_constant_2015_usd",
    "NY.GDP.PCAP.KD": "gdp_per_capita_constant_2015_usd",
    "SP.POP.TOTL": "population",
    "NE.GDI.TOTL.ZS": "investment_share_gdp",
    "SL.TLF.TOTL.IN": "labour_force",
}
IMF = {
    "NGDP_RPCH": "real_gdp_growth_pct",
    "NGDPDPC": "gdp_per_capita_current_usd",
    "NGDPD": "gdp_current_usd",
    "LP": "population_millions",
    "PCPIPCH": "inflation_pct",
    "LUR": "unemployment_pct",
    "GGXCNL_NGDP": "fiscal_balance_pct_gdp",
    "GGXWDG_NGDP": "public_debt_pct_gdp",
}


def get_json(url, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"  retry {i + 1}/{tries}: {exc}")
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"failed: {url}")


# ---------------------------------------------------------------- WDI
wdi_rows = []
for code, name in WDI.items():
    url = (
        "https://api.worldbank.org/v2/country/" + ";".join(ISO)
        + f"/indicator/{code}?format=json&per_page=20000&date=1990:2024"
    )
    print("WDI", code)
    js = get_json(url)
    (RAW / f"wdi_{code.replace('.', '_')}.json").write_text(json.dumps(js))
    for item in js[1] or []:
        if item["value"] is None:
            continue
        wdi_rows.append(
            {
                "ISO3": item["countryiso3code"],
                "indicator": name,
                "year": int(item["date"]),
                "value": float(item["value"]),
            }
        )
wdi = pd.DataFrame(wdi_rows).drop_duplicates(["ISO3", "indicator", "year"])
wdi.to_csv(OUT / "wdi_gdp_40.csv", index=False)
print("WDI rows", len(wdi), "countries", wdi.ISO3.nunique())

# ---------------------------------------------------------------- IMF WEO
imf_rows = []
for code, name in IMF.items():
    url = f"https://www.imf.org/external/datamapper/api/v1/{code}"
    print("IMF", code)
    js = get_json(url)
    (RAW / f"imf_{code}.json").write_text(json.dumps(js))
    series = js.get("values", {}).get(code, {})
    for iso, years in series.items():
        if iso not in ISO:
            continue
        for year, value in years.items():
            if value is None:
                continue
            imf_rows.append(
                {"ISO3": iso, "indicator": name, "year": int(year), "value": float(value)}
            )
imf = pd.DataFrame(imf_rows).drop_duplicates(["ISO3", "indicator", "year"])
imf.to_csv(OUT / "imf_weo_2026_40.csv", index=False)
print("IMF rows", len(imf), "countries", imf.ISO3.nunique())

source = {
    "title": "M5 macro-fiscal inputs: IMF WEO October 2026 and World Bank WDI",
    "retrieved": "2026-12-06",
    "sources": [
        {
            "name": "IMF World Economic Outlook database (October 2026 vintage)",
            "publisher": "International Monetary Fund",
            "url": "https://www.imf.org/en/Publications/WEO/weo-database/2026/October",
            "api": "https://www.imf.org/external/datamapper/api/v1/{indicator}",
            "indicators": IMF,
            "coverage": "1990-2031, forecasts 2026-2031",
        },
        {
            "name": "World Development Indicators",
            "publisher": "World Bank",
            "url": "https://data.worldbank.org/indicator",
            "api": "https://api.worldbank.org/v2/country/{countries}/indicator/{code}",
            "indicators": WDI,
            "coverage": "1990-2024",
        },
    ],
    "countries": ISO,
    "notes": "Values in national-currency constant prices (WEO growth) and constant 2015 US dollars (WDI levels).",
}
(OUT / "SOURCE.json").write_text(json.dumps(source, indent=2))
print("saved", OUT)
