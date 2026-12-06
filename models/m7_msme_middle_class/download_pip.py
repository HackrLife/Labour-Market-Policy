#!/usr/bin/env python3
"""Parallel, failure-tolerant PIP pull for the 40 M7 economies."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import json
import urllib.request

import pandas as pd
import yaml

HERE = Path(__file__).resolve().parent
CFG = yaml.safe_load((HERE / "config.yaml").read_text())
ISO = list(CFG["countries"])
OUT = (HERE / CFG["paths"]["data"]).resolve()


def pull(iso):
    url = f"https://api.worldbank.org/pip/v1/pip?country={iso}&povline=3.65&format=json"
    req = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            d = json.loads(r.read().decode())
    except Exception as exc:  # noqa: BLE001
        return {"ISO3": iso, "error": str(exc)}
    if not d:
        return {"ISO3": iso, "error": "no data"}
    latest = max(r["reporting_year"] for r in d)
    rec = [r for r in d if r["reporting_year"] == latest][0]
    return {"ISO3": iso, "year": int(latest), "median": rec.get("median"),
            "mean": rec.get("mean"), "gini": rec.get("gini"),
            "reporting_level": rec.get("reporting_level"), "welfare_type": rec.get("welfare_type")}


rows = []
with ThreadPoolExecutor(max_workers=10) as ex:
    futs = {ex.submit(pull, iso): iso for iso in ISO}
    for f in as_completed(futs):
        rows.append(f.result())
df = pd.DataFrame(rows)
err = df[df.get("error").notna()] if "error" in df else pd.DataFrame()
if len(err):
    print("missing:", err[["ISO3", "error"]].to_string(index=False))
df = df[df.get("error").isna()].drop(columns=["error"])
df.to_csv(OUT / "pip_40.csv", index=False)
print("PIP rows", len(df), "countries", df.ISO3.nunique())
