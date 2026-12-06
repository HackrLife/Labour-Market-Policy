"""Download and tidy the OECD standardised permanent and temporary inflow series.

Two SDMX dataflows are used:
  OECD.ELS.IMD,DSD_MIG_INT@DF_MIG_INT_PER,1.0
  OECD.ELS.IMD,DSD_MIG_INT@DF_MIG_INT_TEMP,1.0

The raw CSV responses are stored under data/migration/oecd/raw/ and the tidy
extracts under data/migration/oecd/. SOURCE.json records the URLs, retrieval
time and SHA-256 hashes.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/migration/oecd"
RAW = DATA / "raw"
RAW.mkdir(parents=True, exist_ok=True)

BASE = "https://sdmx.oecd.org/public/rest/data/OECD.ELS.IMD,{flow},1.0/all"
FLOWS = {
    "permanent": "DSD_MIG_INT@DF_MIG_INT_PER",
    "temporary": "DSD_MIG_INT@DF_MIG_INT_TEMP",
}
HEADERS = {"Accept": "application/vnd.sdmx.data+csv;file=true"}

PERM_LABELS = {
    "WO": "Work",
    "FA": "Family",
    "HU": "Humanitarian",
    "FR": "Free movement",
    "AC": "Accompanying family",
    "OT": "Other permanent",
}
TEMP_LABELS = {
    "STU": "Students",
    "SEAS": "Seasonal workers",
    "INTRA": "Intra-corporate transferees",
    "TRA": "Trainees",
    "WHM": "Working holiday",
    "OTH": "Other temporary",
}

meta = {"retrieved_at": datetime.now(timezone.utc).isoformat(), "flows": {}}
for name, flow in FLOWS.items():
    url = BASE.format(flow=flow)
    r = requests.get(url, headers=HEADERS, params={"startPeriod": 2021, "format": "csvfile"}, timeout=120)
    r.raise_for_status()
    raw_path = RAW / f"oecd_{name}_inflows_raw.csv"
    raw_path.write_bytes(r.content)
    df = pd.read_csv(raw_path)
    expected = {"REF_AREA", "MIGRATION_TYPE", "TIME_PERIOD", "OBS_VALUE"}
    assert expected <= set(df.columns), f"{name}: missing columns {expected - set(df.columns)}"
    df = df.rename(columns={"REF_AREA": "iso3", "MIGRATION_TYPE": "category",
                            "TIME_PERIOD": "year", "OBS_VALUE": "value"})
    df["year"] = df["year"].astype(int)
    labels = PERM_LABELS if name == "permanent" else TEMP_LABELS
    df["category_label"] = df["category"].map(labels)
    assert df["category_label"].notna().all(), f"{name}: unmapped category"
    tidy = df[["iso3", "year", "category", "category_label", "value"]].sort_values(
        ["iso3", "year", "category"]).reset_index(drop=True)
    tidy_path = DATA / f"oecd_{name}_inflows.csv"
    tidy.to_csv(tidy_path, index=False)
    meta["flows"][name] = {
        "url": url,
        "raw_file": str(raw_path.relative_to(ROOT)),
        "tidy_file": str(tidy_path.relative_to(ROOT)),
        "sha256": hashlib.sha256(raw_path.read_bytes()).hexdigest(),
        "rows": len(tidy),
        "countries": int(tidy.iso3.nunique()),
        "years": [int(tidy.year.min()), int(tidy.year.max())],
        "categories": sorted(tidy.category.unique().tolist()),
    }
    print(f"{name}: {len(tidy)} rows, {tidy.iso3.nunique()} countries, {tidy.year.min()}-{tidy.year.max()}")

(DATA / "SOURCE.json").write_text(json.dumps(meta, indent=2))
print(f"source metadata written to {DATA / 'SOURCE.json'}")
