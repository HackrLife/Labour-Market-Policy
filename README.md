# Labour Market Policy

An open, continuously updated research base on global labour markets: official labour statistics curated from past to present, notebooks that analyse each data type, and an ongoing AI-labour monitor built on both.

Non-commercial research by [Dev Das](https://github.com/HackrLife). Code MIT; data under each publisher's licence ([DATA_LICENSES.md](DATA_LICENSES.md)).

## What is here

```
registry/sources/      one YAML file per publisher: datasets, endpoints, licence, release calendar
data/<data type>/      every dataset, filed by data type
   <source>/<dataset>/vintages/<date>/   each distinct release, untouched, with hash and URL
   <source>/<dataset>/latest.csv         tidy table from the latest release
   curated/                              historical series no API serves, with row-level sources
notebooks/<data type>/ analysis notebooks, re-executed against each new release
analysis/              scripted analyses (e.g. ai_exposure: task exposure by occupation group)
monitor/               dated AI-labour monitor entries written by the curator
docs/evidence/         verified literature and evidence notes with citations
docs/research_register/ topics, datasets, literature and model specifications
docs/synthesis/         cross-model policy scenarios for 2026–2056
models/                 reproducible demographic, migration, AI, macro, MSME and manufacturing models
papers/                 one folder per paper, with data keys, code, outputs and submission history
blog/                   Substack editorial calendar, post template and series
src/labobs/            ingestion, validation, storage and notebook helpers
```

## Data types

| Folder | Covers |
|---|---|
| `employment` | employment, unemployment, participation, youth and NEET |
| `vacancies` | job openings, vacancy rates, shortage estimates |
| `wages` | earnings, labour income share, labour costs |
| `migration` | migrant stocks and flows, migrant employment, remittances |
| `adjustment` | sectoral reallocation, hires, quits, layoffs, occupational mix |
| `macro` | labour share, productivity, profits, wealth concentration, Okun and Phillips relations |
| `micro` | occupations, tasks, wages by occupation, AI task exposure |
| `ai` | AI adoption by firms and use by workers, and its labour-market footprint |
| `demography` | fertility, ageing, urbanisation, population projections |
| `housing` | housing costs as a labour-market constraint |
| `energy` | energy balances, electricity, prices and data-centre load |
| `technology` | robots, automation, patents and firm-level technology adoption |

The full dataset list, generated from the registry, is in [CATALOGUE.md](CATALOGUE.md).

## Research register and models

The thesis base is in `docs/research_register/`. `topics.yaml` holds the twelve research questions (T1–T12); `datasets.csv` holds 529 datasets, 130 of them core-panel; `literature.csv` and [LITERATURE_MAP.md](docs/research_register/LITERATURE_MAP.md) hold 176 Crossref-verified papers; and `models.yaml` specifies the eight-model system (M1–M8). Seven models are built and reproducible: M1 (demographic accounting and migration gap), M2 (AI exposure and occupational demand for 40 economies), M3 (skills mismatch and training need), M5 (GDP and GDP per capita for 40 economies), M6 (visa policy for 34 OECD destinations), M7 (MSMEs and the middle class) and M8 (manufacturing, ports and China exposure). The cross-model policy synthesis is [POLICY_SCENARIOS_2026_2056.md](docs/synthesis/POLICY_SCENARIOS_2026_2056.md).

The publication plan is in [PUBLICATION_PIPELINE.md](docs/research_register/PUBLICATION_PIPELINE.md): a 3–4 post weekly Substack with a Sunday curated list, a peer-reviewed paper pipeline of one submission per quarter, and a shared repository so the blog feeds the paper and the paper feeds the blog. The first paper skeleton is [P0](papers/P00_data_register/README.md); the rolling editorial calendar is [blog/calendar.csv](blog/calendar.csv).

## How it stays current

1. **Ingest** (`.github/workflows/ingest.yml`, daily 05:17 UTC) pulls every registered dataset with its full history. A new vintage is stored only when the publisher's file changes. Each vintage is validated (schema, truncation, revision share) before `latest.csv` is replaced, and the run is logged to `logs/runs/` and `DATA_CHANGELOG.md`.
2. **Analysis** (`.github/workflows/analysis.yml`) re-executes all notebooks after an ingest that brought new data, and weekly, then commits the rendered outputs. `notebooks/HEALTH.md` lists any notebook that failed.
3. **Curation** — the curator ([CURATOR.md](CURATOR.md)) reviews each run, repairs moved endpoints, writes the curator notes in each notebook, and adds monitor entries.

## Use

```bash
pip install -e ".[analysis]"
labobs list                        # every registered dataset
labobs list --domain migration     # one data type
labobs ingest --source worldbank   # pull one source locally
python -m unittest discover -s tests
```

In a notebook:

```python
from labobs.load import load, vintage, curated
youth = load("worldbank/unemployment_youth", ref_area=["AUS", "IND", "ZAF"])
vintage("worldbank/unemployment_youth")      # release date and hash in use
```

## Setup (one time)

- Repository secret `BLS_API_KEY` (free, https://data.bls.gov/registrationEngine/) raises BLS limits to 50 series and 20 years per request.
- Optional secrets for national offices that require keys: `ESTAT_APP_ID` (Japan e-Stat), `KOSIS_API_KEY` (Korea), `STATSNZ_API_KEY` (Stats NZ). Datasets whose key is missing are skipped and logged, not failed.
- Repository variable `LABOBS_CONTACT`: a contact address sent in the User-Agent, as several statistics offices request.
- Actions permissions: Settings → Actions → General → Workflow permissions → **Read and write**.
