#!/usr/bin/env python3
"""Pull manufacturing employment for the 40 M8 economies from ILOSTAT."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import time
import urllib.request

import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
ISO = list(CFG["countries"])
OUT = (HERE / CFG["paths"]["data"]).resolve()


def pull(iso):
    url = (
        "https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_ECO_NB_A"
        f"&format=csv&ref_area={iso}&timefrom=2021&timeto=2025"
    )
    for i in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "text/csv"})
            with urllib.request.urlopen(req, timeout=60) as r:
                df = pd.read_csv(r)
            break
        except Exception as exc:  # noqa: BLE001
            print(iso, "retry", i + 1, exc)
            time.sleep(3)
    else:
        return {"ISO3": iso, "error": "failed"}
    df = df[(df.sex == "SEX_T") & df.classif1.isin(["ECO_AGGREGATE_MAN", "ECO_ISIC4_TOTAL", "ECO_AGGREGATE_TOTAL"])]
    if df.empty:
        return {"ISO3": iso, "error": "no rows"}
    latest = df.time.max()
    d = df[df.time == latest].set_index("classif1").obs_value
    return {"ISO3": iso, "year": int(latest),
            "employment_total_thousands": d.get("ECO_ISIC4_TOTAL", d.get("ECO_AGGREGATE_TOTAL")),
            "manufacturing_thousands": d.get("ECO_AGGREGATE_MAN")}


rows = []
with ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(pull, iso) for iso in ISO]
    for f in as_completed(futs):
        rows.append(f.result())
df = pd.DataFrame(rows)
err = df[df.get("error").notna()] if "error" in df else pd.DataFrame()
if len(err):
    print(err.to_string(index=False))
df = df[df.get("error").isna()].drop(columns=["error"])
df.to_csv(OUT / "ilostat_manufacturing.csv", index=False)
print("ILO rows", len(df), "countries", df.ISO3.nunique())
