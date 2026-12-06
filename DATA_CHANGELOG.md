# Data changelog

Every new vintage, revision summary and failed pull, newest last.

## 2026-12-06

- **Energy, robotics and automation source block** — 17 datasets added to `datasets.csv` (529 rows, 130 core) and 21 dataset entries added to `registry/sources/` (37 sources, 126 datasets). New sources: US EIA international energy and US electricity bulk; Eurostat `nrg_bal_c` and `nrg_ind_ren`; IEA Energy Statistics Data Browser and Energy and AI; UNSD energy SDMX; IRENA renewable capacity and energy statistics; WIPO patent indicators; US Census 2022 robotics, ASM 2018–2021 robotics and BTOS national; OECD STAN 2025; Statistics Canada AI use; ONS BICS AI; Japan METI robot production; China NBS robot output; UN Comtrade HS 847950. Live confirmations: EIA `INTL.zip` 24,714,575 bytes (19 Nov 2026, 1980–2025); Eurostat `nrg_bal_c` 5,617 rows for 2023 and Germany 10,688,413.880 TJ; WIPO ZIP 4,038,248 bytes (2000–2022, 203 origins, 36 fields, 26,506 rows in 2022); Census robotics XLSX 30,813 bytes (6.4% of plants, 25.7% of employees exposed); BTOS National.xlsx 103,027 bytes (11 Sep 2023–29 Nov 2026); StatCan 33-10-1004-01 ZIP 241,496 bytes; OECD STAN 2025 22.4 MB for 2023 (38 countries). The memo is `docs/research_register/ENERGY_ROBOTICS_AUTOMATION_SOURCES.md`.
- **Licence and label corrections** — `comtrade` changed from `attribution` to `restricted`: the UN Comtrade policy says data are for internal use and may not be re-disseminated without UNSD permission. `oecd/stan_robotics` replaced by `oecd/stan_industry_2025`: STAN is a structural industry database (output, employment, investment, capital stock) with no robot variable; the two literature rows that cited it (T7-03, T7-04) now point to `census/robotics_2022` and `wipo/patent_indicators`. IEA and IRENA are registered as restricted; IEA's data browser product page says CC BY 4.0 but its general terms exclude standalone datasets, and IRENA permits non-commercial use without redistribution or automated access. No data values were edited or re-estimated.

## 2026-12-06

- **M3 / education and skills mismatch** — first M3 build: UNESCO UIS graduate supply (GGR.6T7, SAP.5T8 and ten FOSGP field shares; 23,443 rows, 448 units, 2010–2024; bulk SDG.zip SHA-256 cb74bb6a…b0fea, OPRI.zip eac7b6f4…59bdac), ILOSTAT employment by ISCO-08 occupation (38,909 rows; SHA-256 a25f5efd…2f96) and normative education mismatch (7,884 rows; d4b6ca4d…176c), NCES IPEDS bachelor's completions by CIP (C2015/C2019/C2023/C2024; 132 CIP-year rows; hashes in `data/education/SOURCE.json`) and China MOE ordinary bachelor graduates by discipline (12 disciplines, 2022; 2024 total 5,119,577). The 40 M2 economies produce 25.56 million graduates, a 17.7% field mismatch, a 42.2% overqualification rate and 339.9 million workers needing training by 2035 (14.8% of employment). The model adds a 304-row static field-reallocation panel: 10 points moved to shortage fields cut the mismatch index to 12.5%, versus 13.1% for the same move into engineering and ICT; 20 points reaches 10.0%. Brazil and Ireland use 2012/2010 GGR with 2024 school-age population; the Philippines, Nigeria and the UAE use the income-group median GGR; these are flagged in `supply_vintage`. No source values edited.

- **M6 / oecd migration permit flows** — first M6 build: OECD standardised permanent-type inflows (832 rows, 29 destinations, 2021–2025, six entry categories) and temporary inflows (816 rows, 34 destinations, 2021–2024, six categories) pulled from the OECD SDMX API. The 34 destinations issued 9.87 million first permits in 2024, 25.4% work permits; the model produces 5,270 destination-year-scenario rows. Tidy extracts SHA-256 a5599bc9…39c4a and 27611a56…f701a; raw files, retrieval metadata and full hashes are in `data/migration/oecd/SOURCE.json`. No values edited.

- **M2 / ilostat GAI gradients** — first M2 build: 40 economies, 24 with a direct 2024 ILOSTAT exposure gradient and 16 bridged from their World Bank income group (including China and the United States). Employment paths 2025–2055 under five adoption scenarios; no data values changed.

- **research register** — eight literature-reference datasets added to `datasets.csv` and `registry/sources/` (ECB SAFE, ESCO, ESS, OECD ALMP, OECD SDBS, OECD TiVA, World Bank Enterprise Surveys, WDI GDP constant 2015 US$). `literature.csv` relinked across 84 rows so that all 176 papers now point to registered dataset ids; no data values changed.

## 2026-12-06

- **eurostat/isoc_eb_ain2** — first vintage, 6860 rows, 2023–2025

## 2026-12-06

- **ilostat/employment_by_ai_exposure_annual** — first vintage, 13229 rows, 1996–2025

## 2026-12-06

- **ilostat/employment_by_ai_exposure_quarterly** — first vintage, 26968 rows, 1996Q2–2026Q3

## 2026-12-06

- **ilostat/employment_by_ai_exposure_monthly** — first vintage, 12117 rows, 2011M01–2026M09

## 2026-12-06

- **ilostat/youth_employment_by_ai_exposure** — first vintage, 39877 rows, 1996–2025

## 2026-12-06

- **undesa/wpp_2024** — first curated extracts from the official WPP 2024 bulk CSVs: 40-economy medium age structure (47,040 rows), medium indicators (2,240 rows), and High/Low/Zero-migration age structures 2024–2055 (80,640 rows). Full source files checked for gzip integrity; SHA-256 hashes recorded in `data/undesa/wpp_2024/curated/SOURCE.json`. No values edited.

## 2026-12-06

- **imf/weo_macro_gdp** — first vintage, October 2026 WEO through the DataMapper API: 15,365 rows for 40 economies, 1980–2031, eight indicators (real GDP growth, GDP per capita, GDP, population, inflation, unemployment, fiscal balance, public debt). Tidy extract SHA-256 ba1ad82b…6555f.
- **worldbank/gdp_constant_2015_usd, gdp_per_capita_constant_2015_usd, population_total, investment_share_gdp** — WDI extracts for the 40 M5 economies, 1990–2024, 6,948 rows. Tidy extract SHA-256 5b014eb1…1bcd. These anchor the M5 2024 GDP level and provide cross-checks.
- **eurostat/sbs_sc_ovw** — first vintage, 2021–2024, 660 rows, 14 EU members: employment and value added by size class for the market economy. Suppressed cells dropped.
- **us_census/susb** — first vintage, 2017–2022, six annual files: US employment by enterprise size; the <500-employee share falls from 47.1% in 2017 to 45.9% in 2022.
- **worldbank/pip** — first vintage, latest survey year 2015–2024 for 37 of 40 economies: median, mean and Gini. Singapore, New Zealand and Saudi Arabia have no PIP survey.
- **china_miit/sme_five_year_plan_2026, india_msme/annual_report_2022_23** — official calibration points: China 80% of urban employment and 60% of GDP; India 110.99 million MSME jobs (19.6% of total employment). Definitions are not harmonised.

## 2026-12-06

- **un_comtrade/china_imports** — first vintage, public preview API: merchandise imports and imports from China for 40 economies, latest consistent reporter-year pairs 2023–2024, 37 with both totals on a matching basis. China is excluded as a reporter; Switzerland, Norway and Russia are missing. The 500-call hourly quota was respected and gaps filled from adjacent years with `align_comtrade.py`.
- **worldbank/lpi** — first vintage, Logistics Performance Index 2022/2023 for 40 economies from WDI (the 2025 round is not yet in WDI).
- **ilo/manufacturing_employment** — first vintage, ILOSTAT manufacturing employment for 39 of 40 economies (Saudi Arabia missing), with total employment fallback. The API requires a browser User-Agent; plain requests return 403.
