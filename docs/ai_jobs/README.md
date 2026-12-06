# AI and jobs: source map, 2021–2026

This folder records what official statistics actually measure about AI and work, and from when. It is the evidence base for the `data/ai` domain: no dataset enters the registry until its identifier, AI content and coverage window are documented here.

The map covers 14 official source families and 125 dataset products across the United States, the European Union, the United Kingdom, Canada and Australia, plus the OECD and ILO cross-country programmes. Only first-party producers are included — statistical agencies, central banks and intergovernmental organisations — with modelled or derived indicators labelled as such.

## The structural finding

AI-specific official measurement does not start on one date, so a five-year panel is unbalanced by construction.

| First AI measurement | Sources |
|---|---|
| 2021 | Eurostat ICT enterprises, Statistics Canada SDTIU, ABS Characteristics of Australian Business, one narrow ESJS2 item |
| 2022 | OECD AI Surveys of Employers and Workers |
| 2023 | US Census BTOS (September), ONS Business Insights and Conditions Survey |
| 2024 | Eurofound EWCS, Cedefop AI skills survey, Dallas and New York Fed modules |
| 2025 | Federal Reserve SHED, Eurostat ICT households |

The core labour instruments — BLS CES/CPS/JOLTS, the EU Labour Force Survey, O*NET — contain no AI question at any point in the window. 2022 is nearly empty of recurring AI series, and 2026 is partial or derived in almost every series. AI exposure is never collected directly: every exposure measure in the map is derived from task content.

![Coverage](figures/coverage_2021_2026.png)

## Files

| File | Contents |
|---|---|
| [SOURCE_MAP.md](SOURCE_MAP.md) | The full map: one section per source, temporal coverage table, harmonisation issues, gaps, recommended core panel |
| [source_inventory.csv](source_inventory.csv) | 125 rows: source family, dataset, URL, earliest year, first AI year, years available, AI type |
| [temporal_coverage_matrix.csv](temporal_coverage_matrix.csv) | The same rows as a 2021–2026 matrix (Y / P / N) with notes |
| [notes/](notes/) | Per-source research notes with every URL and caveat |
| [figures/](figures/) | Coverage heatmap |

## What is registered and ingested

Eight AI-domain datasets are registered in `registry/sources/` and stored under `data/ai/`:

- Eurostat: `isoc_eb_ai` (enterprise AI by size), `isoc_eb_ain2` (by NACE), `isoc_ai_iaiu` (individual generative-AI use), `isoc_ai_iaiuxr` (reasons for non-use)
- ILOSTAT: employment by generative-AI exposure gradient, annual, quarterly, monthly, plus the youth cut

Not yet ingested, because they need a dedicated connector or file route: Census BTOS (API), Federal Reserve SHED (bulk ZIP), ONS BICS (wave workbooks), Statistics Canada SDTIU, ABS CAB, Cedefop and Eurofound microdata (application-gated).

## Comparability rules

- SOC 2018 (US) and ISCO-08 (EU) are not interchangeable without a documented crosswalk.
- AI definitions differ by instrument: Eurostat asks which AI technologies an enterprise uses; BTOS asks whether AI was used in producing goods or services, then in any business function from November 2025; the household surveys ask about generative-AI use by the individual.
- Enterprise surveys measure firm adoption, not worker exposure; household surveys measure worker use, not firm adoption. They cannot be pooled as one series.
- Derived exposure indices (ILO, OECD, BLS 2026 supplement) are model outputs, not observations, and must be labelled as such in every chart.
