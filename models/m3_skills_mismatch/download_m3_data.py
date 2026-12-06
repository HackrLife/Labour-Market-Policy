"""Download the official M3 inputs and write tidy extracts.

Sources
-------
UNESCO UIS: tertiary graduation ratio, school-age population and graduate
field shares, through the public UIS API and the November 2026 bulk release.
ILOSTAT: employment by occupation and normative education mismatch, annual.
US NCES IPEDS: bachelor's completions by CIP code, 2023 and 2024.
China MOE: ordinary bachelor graduates by discipline (2022) and total
ordinary bachelor graduates (2024).

Raw files stay under data/education/<source>/raw. SOURCE.json records URLs,
SHA-256 hashes and row counts for every file used by the model.
"""
from __future__ import annotations

import hashlib
import io
import json
import subprocess
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[2]
UA = "Mozilla/5.0 (LabourMarketPolicy research; mailto:27435019+HackrLife@users.noreply.github.com)"
UIS_API = "https://api.uis.unesco.org/api/public/data/indicators"
UIS_INDICATORS = [
    "GGR.6T7", "SAP.5T8",
    "FOSGP.5T8.F110", "FOSGP.5T8.F200", "FOSGP.5T8.F300",
    "FOSGP.5T8.F400", "FOSGP.5T8.F500", "FOSGP.5T8.F600",
    "FOSGP.5T8.F700", "FOSGP.5T8.F800", "FOSGP.5T8.F900", "FOSGP.5T8.F1000",
]
ILOSTAT = {
    "EMP_TEMP_SEX_OCU_NB_A": "employment by sex and occupation",
    "EMP_TEMP_SEX_SKN_EDU_NB_A": "employment by sex, normative education mismatch and education",
}
IPEDS_YEARS = [2015, 2019, 2023, 2024]
CHINA_2022 = "http://www.moe.gov.cn/jyb_sjzl/moe_560/2022/quanguo/202401/t20240110_1099511.html"
CHINA_2024 = "http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/202603/t20260318_1431284.html"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch(url: str, path: Path, timeout: int = 300) -> None:
    if path.exists() and path.stat().st_size > 0:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with requests.get(url, headers={"User-Agent": UA}, timeout=timeout, stream=True) as r:
        r.raise_for_status()
        with path.open("wb") as f:
            for chunk in r.iter_content(1 << 20):
                f.write(chunk)


def curl(url: str, path: Path) -> None:
    if path.exists() and path.stat().st_size > 0:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["curl", "-sS", "-L", "--max-time", "120", "-A", UA, "-o", str(path), url], check=True)


def download_uis(raw: Path) -> pd.DataFrame:
    rows = []
    for ind in UIS_INDICATORS:
        url = f"{UIS_API}?indicator={ind}&start=2010&end=2024"
        path = raw / f"uis_{ind}.json"
        fetch(url, path, timeout=120)
        data = json.loads(path.read_text())
        for rec in data.get("records", []):
            rows.append({
                "indicator": ind,
                "iso3": rec["geoUnit"],
                "year": int(rec["year"]),
                "value": rec.get("value"),
                "qualifier": rec.get("qualifier"),
            })
    df = pd.DataFrame(rows)
    countries = pd.read_csv(raw / "SDG_COUNTRY.csv")
    countries.columns = ["iso3", "country"]
    countries.to_csv(ROOT / "data/education/uis/uis_countries.csv", index=False)
    tidy = ROOT / "data/education/uis/uis_indicators.csv"
    tidy.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(tidy, index=False)
    return df


def download_ilostat(raw: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    for ind in ILOSTAT:
        path = raw / f"{ind}.csv"
        fetch(f"https://rplumber.ilo.org/data/indicator?id={ind}&format=.csv", path, timeout=600)
    occ = pd.read_csv(raw / "EMP_TEMP_SEX_OCU_NB_A.csv")
    mis = pd.read_csv(raw / "EMP_TEMP_SEX_SKN_EDU_NB_A.csv")
    occ = occ[(occ.sex == "SEX_T") & occ.classif1.str.startswith("OCU_ISCO08_")].copy()
    occ["year"] = pd.to_numeric(occ.time, errors="coerce")
    occ = occ.rename(columns={"ref_area": "iso3", "obs_value": "employment_thousands"})
    occ = occ[["iso3", "year", "classif1", "employment_thousands"]].dropna(subset=["year"])
    mis = mis[(mis.sex == "SEX_T") & (mis.classif2 == "EDU_AGGREGATE_ADV")].copy()
    mis["year"] = pd.to_numeric(mis.time, errors="coerce")
    mis = mis.rename(columns={"ref_area": "iso3", "obs_value": "persons_thousands"})
    mis = mis[["iso3", "year", "classif1", "persons_thousands"]].dropna(subset=["year"])
    occ.to_csv(ROOT / "data/education/ilostat/ilostat_occupation.csv", index=False)
    mis.to_csv(ROOT / "data/education/ilostat/ilostat_mismatch.csv", index=False)
    return occ, mis


def download_ipeds(raw: Path) -> pd.DataFrame:
    frames = []
    for year in IPEDS_YEARS:
        path = raw / f"C{year}_A.zip"
        fetch(f"https://nces.ed.gov/ipeds/datacenter/data/C{year}_A.zip", path)
        with zipfile.ZipFile(path) as z:
            name = [n for n in z.namelist() if n.lower().endswith(".csv")][0]
            with z.open(name) as f:
                d = pd.read_csv(f, usecols=["UNITID", "CIPCODE", "AWLEVEL", "CTOTALT"], low_memory=False)
        d = d[d.AWLEVEL == 5].copy()  # bachelor's degrees
        d["cip2"] = d.CIPCODE.astype(str).str.extract(r"^(\d{2})")[0]
        d = d[~d.cip2.isin(["00", "98", "99"])].copy()  # drop totals and non-disciplinary codes
        d["completions"] = pd.to_numeric(d.CTOTALT, errors="coerce")
        g = d.dropna(subset=["cip2", "completions"]).groupby("cip2", as_index=False).completions.sum()
        g["year"] = year
        frames.append(g)
    df = pd.concat(frames, ignore_index=True)
    tidy = ROOT / "data/education/ipeds/ipeds_bachelors_by_cip.csv"
    tidy.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(tidy, index=False)
    return df


def _moe_cells(html_path: Path) -> list[str]:
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(html_path.read_text(encoding="utf-8"), "lxml")
    table = soup.find("table")
    return [td.get_text(" ", strip=True) for td in table.find_all(["td", "th"])]


def download_china(raw: Path) -> pd.DataFrame:
    raw.mkdir(parents=True, exist_ok=True)
    p22 = raw / "moe_2022_bachelors_by_discipline.html"
    p24 = raw / "moe_2024_higher_education.html"
    curl(CHINA_2022, p22)
    curl(CHINA_2024, p24)

    mapping = {
        "Philosophy": "F200", "Economics": "F400", "Law": "F400",
        "Education": "F110", "Literature": "F200", "History": "F200",
        "Science": "F500", "Engineering": "F700", "Agriculture": "F800",
        "Medicine": "F900", "Management": "F400", "Art": "F200",
    }
    cells = _moe_cells(p22)
    rows = []
    for label, field in mapping.items():
        idx = next(i for i, c in enumerate(cells) if label in c and len(c) < 80 and any(ord(ch) > 127 for ch in c))
        value = pd.to_numeric(cells[idx + 1].replace(",", ""), errors="coerce")
        rows.append({"year": 2022, "field": field, "graduates": value, "source_label": cells[idx]})
    df = pd.DataFrame(rows)

    cells24 = _moe_cells(p24)
    idx = next(i for i, c in enumerate(cells24) if "普通本科" in c and "Academic Bachelor" in c and len(c) < 80)
    total_2024 = pd.to_numeric(cells24[idx + 1].replace(",", ""), errors="coerce")
    df["total_2024"] = total_2024
    tidy = ROOT / "data/education/china_moe/china_bachelors_by_field.csv"
    tidy.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(tidy, index=False)
    return df


def main() -> None:
    uis_raw = ROOT / "data/education/uis/raw"
    ilo_raw = ROOT / "data/education/ilostat/raw"
    ipeds_raw = ROOT / "data/education/ipeds/raw"
    china_raw = ROOT / "data/education/china_moe/raw"
    uis = download_uis(uis_raw)
    occ, mis = download_ilostat(ilo_raw)
    ipeds = download_ipeds(ipeds_raw)
    china = download_china(china_raw)

    source = {
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "uis": {
            "api": UIS_API,
            "bulk_release": "https://download.uis.unesco.org/bdds/202611/",
            "bulk_archives": {
                "SDG.zip": "cb74bb6a8d81f4aed1a173732545954a1ddd09008dbd55a4a14a4036723b0fea",
                "OPRI.zip": "eac7b6f4ae6544974337d65e444330508b44ce94885b74364e59787be659bdac",
            },
            "indicators": UIS_INDICATORS,
            "rows": int(len(uis)),
            "countries": int(uis.iso3.nunique()),
            "years": [int(uis.year.min()), int(uis.year.max())],
        },
        "ilostat": {
            "url": "https://rplumber.ilo.org/data/indicator",
            "indicators": ILOSTAT,
            "occupation_rows": int(len(occ)),
            "mismatch_rows": int(len(mis)),
            "files": {p.name: sha256(p) for p in sorted(ilo_raw.glob("*.csv"))},
        },
        "ipeds": {
            "url": "https://nces.ed.gov/ipeds/datacenter/data/C{year}_A.zip",
            "years": IPEDS_YEARS,
            "rows": int(len(ipeds)),
            "files": {p.name: sha256(p) for p in sorted(ipeds_raw.glob("*.zip"))},
        },
        "china_moe": {
            "graduates_by_discipline": CHINA_2022,
            "graduates_total_2024": CHINA_2024,
            "rows": int(len(china)),
            "files": {p.name: sha256(p) for p in sorted(china_raw.glob("*.html"))},
        },
    }
    out = ROOT / "data/education/SOURCE.json"
    out.write_text(json.dumps(source, indent=2) + "\n")
    print(json.dumps(source, indent=2)[:2500])


if __name__ == "__main__":
    main()
