# Energy, robotics, automation and economic change: legally accessible first-party data

Compiled 6 December 2026 for the Labour-Market-Policy evidence base. This memo maps what can be downloaded, what can be redistributed, what must stay aggregated, and where each source connects to topics T1–T12 and models M1–M8. It is deliberately conservative: a source is called open only when its publisher says so in a licence or terms page, not because a file happens to be reachable.

The short answer is that the open first-party base is strong on energy, strong on US robot adoption, adequate on robot production and trade, and weak on global robot installations. The one genuinely global robot stock/installation series, the International Federation of Robotics' *World Robotics*, is commercial. No official statistical agency publishes a harmonised country-by-industry robot installation panel. That gap is a finding in its own right, not a reason to substitute a secondary compilation.

## 1. Legal classes used here

| Class | Meaning | What can be published |
|---|---|---|
| Open | Public domain or equivalent | Raw data, derived series, charts, repository copies |
| Attribution | CC BY 4.0 or equivalent | Raw data and derived series with the publisher's required citation |
| Restricted | Free for non-commercial use, paid, or no re-dissemination right | Derived aggregates only; raw values stay out of the public repo |

Three corrections follow from applying these classes consistently. First, UN Comtrade is **restricted**, not attribution: its policy says data are for internal use and may not be re-disseminated without UNSD permission. Second, IRENA is **restricted**: its terms allow non-commercial use with attribution but do not grant a redistribution licence, and they prohibit automated access. Third, the existing `oecd/stan_robotics` row is a mislabel: OECD STAN is a structural industry database (output, employment, investment, capital stock), and no OECD dataflow contains robot or automation variables. STAN remains valuable, but it is not a robotics dataset.

## 2. Energy and electricity

Energy enters the AI-and-work question through three channels: the electricity and capital cost of AI infrastructure; the energy transition's effect on occupational structure; and energy prices as a constraint on manufacturing and household real incomes. The sources below cover the first two directly and the third partially.

| Source and dataset | First party | Legal class | Coverage in 2021–2026 | What it measures | Best model link |
|---|---|---|---|---|---|
| **US EIA, International Energy Data bulk** — `https://www.eia.gov/opendata/bulk/INTL.zip` | Yes, US statistical agency | Open (US government work; acknowledgement requested) | Series from 1980 to 2025; 2021–2025 complete | Primary energy production, consumption, trade, stocks and selected prices by country | M5 energy-cost channel; M8 manufacturing; M2 data-centre load |
| **US EIA, Electricity bulk** — `https://www.eia.gov/opendata/bulk/ELEC.zip` | Yes | Open | US only; latest 2026 | Generation, capacity, sales, revenue, prices by plant/state | M2/M5 US data-centre electricity; M7 household costs |
| **Eurostat, `nrg_bal_c` complete energy balances** | Yes, EU statistical office | Open (Commission reuse decision; CC BY 4.0 for editorial content) | Annual 1990–2024; 2021–2024 complete | Gross available energy, transformation, final consumption by product and sector, TJ | M5; M8; M3 energy-occupation reallocation |
| **Eurostat, `nrg_ind_ren` renewable share** | Yes | Open | Annual to 2024 | Renewable share of gross final energy consumption, % | M5; green-transition scenario |
| **IEA, Energy Statistics Data Browser** | Yes, intergovernmental agency | Restricted at registry level; product page says CC BY 4.0, but bulk datasets are Non-CC Material | 1960–2024/2025; 2021–2025 complete | Full energy balances, prices, emissions, 170+ countries | M5; M2 data-centre electricity; M8 |
| **IEA, Energy and AI data product** | Yes | Restricted (Non-CC Material; free account) | 2024–2030 projections | Data-centre installed capacity, PUE, load factor, electricity consumption by region | M2/M5 AI-electricity constraint |
| **UNSD, Energy Statistics Database / UNData API** | Yes, UN statistical division | Restricted (free API; non-profit use; paid bulk US$600) | 1950–2023; API from 1990 | Production, trade, stocks, consumption, capacity | M5/M8 global coverage including China and India |
| **IRENA, IRENASTAT** | Yes, intergovernmental agency | Restricted (non-commercial; no automated access) | 2016–2025 | Renewable capacity, generation, balances | M5 green transition; M3 skills |
| **Ember, yearly electricity data** | No, independent think tank | Attribution (CC BY 4.0) | 2000–2025 | Generation, demand, emissions, carbon intensity, 200+ geographies | Supplementary cross-check, not registry core |
| **LBNL, US Data Center Energy Usage Report and 2025 update** | Yes, US DOE national lab | Attribution (report CC BY 4.0; third-party inputs excluded) | 2014–2023, projections to 2030 | US data-centre electricity, scenarios, efficiency | M2/M5 US AI-electricity constraint |
| **Ireland CSO, Data Centres Metered Electricity Consumption** | Yes, national statistical office | Attribution (PSI/CC BY likely; verify) | Quarterly, 2021–2026 | Metered data-centre electricity, share of national demand | M2/M5 national case study |

The IEA entry needs a precise note. The Energy Statistics Data Browser product page displays "Licence CC BY 4.0" and was last updated on 28 September 2026. The general IEA terms page, however, says that standalone datasets, data explorers and databases are Non-CC Material, and the Energy and AI data product is explicitly licensed under the Terms of Use for Non-CC Material. The defensible position is: cite the product-page CC BY statement for the browser, do not redistribute bulk IEA tables without written confirmation, and treat both the browser's bulk data and the Energy and AI product as restricted at registry level. This is a real ambiguity in the publisher's terms, not a reason to call all IEA data open.

The IEA data-centre chart (2015–2025) is CC BY 4.0 as a chart, but its data are not available for download. The chart can be cited, not turned into a series. For a reproducible series, use EIA (US), Eurostat (EU), UNSD (global), LBNL (US), or Ireland CSO (national), and label the source and vintage.

The EIA bulk files are the cleanest open energy input. `INTL.zip` is 24.7 MB, last modified 19 November 2026, and contains JSON-lines series starting in 1980 and ending in 2025. `ELEC.zip` is 302 MB and US-only; it is large enough that it should be pulled once and stored as a raw vintage, not re-downloaded on every test. `TOTAL.zip` is 3.2 MB and covers US total energy.

Eurostat's SDMX API is confirmed live. `nrg_bal_c/A.GIC..TJ.?startPeriod=2023` returned 5,617 rows, and the Germany-specific query `A.GIC.TOTAL.TJ.DE` returned 10,688,413.880 TJ. `nrg_ind_ren?startPeriod=2023` returned 28,818 bytes and includes `nrg_bal=REN`, `unit=PC`. The dimension order is frequency, energy balance, product, unit, geography.

UNSD's SDMX endpoint is also live: `https://data.un.org/WS/rest/data/UNSD,DF_UNDATA_ENERGY,/.004+008.7000./?startPeriod=2020&format=csv` returned 23 KB for Afghanistan and Albania total electricity, with dimensions frequency, reference area, commodity and transaction. The free API is usable for research, but the terms restrict use to non-profit purposes and require a UNSD citation. The paid database (US$600, 20% academic discount) is not necessary for the 2021–2026 window.

IRENA is the best renewable-capacity source but is not open. Its terms (last updated 6 December 2022) permit non-commercial access, copying and downloading with attribution, but do not permit redistribution, and clause 2.1(v) prohibits robot, spider or other automated access. Use the PxWeb interface manually, publish derived aggregates only, and do not put IRENA raw tables in the repo.

Ember and LBNL are not official statistical bodies, so they should be used as triangulation rather than core registry sources. Ember's CC BY 4.0 licence is clean. LBNL's report is CC BY 4.0 but its input data come from Omdia, S&P and IDC, which are third-party and not licensed for redistribution. Cite the report's scenario ranges, not the underlying vendor data.

## 3. Robotics and automation

There are four different robot concepts, and they should not be conflated: production (robots made), trade (robots shipped across borders), adoption (plants using robots), and operational stock (robots in use). Only the first three have open first-party data, and adoption is measured only in the United States.

| Source and dataset | First party | Legal class | Coverage in 2021–2026 | What it measures | Best model link |
|---|---|---|---|---|---|
| **US Census, 2022 Economic Census — Manufacturing Industrial Robotic Equipment** | Yes | Open (US government work) | 2022; ASM companion 2018–2021 | Robots in operation, robots purchased, capex, % plants with robots, % employees exposed, by NAICS/state/plant size | M8 directly; M2/M7 exposure gradient |
| **US Census, ASM Robotics 2018–2021** | Yes | Open | 2018–2021 | Same concepts, annual ASM | M8 time series |
| **China NBS, industrial robot output** | Yes | Restricted (no open licence; no stable API) | Monthly 2021–2026 | Industrial robot production, sets and growth | M8 China supply; M2 automation pace |
| **Japan METI, Production Dynamics Statistics / e-Stat** | Yes | Attribution (Government of Japan Standard Terms v2.0, CC BY 4.0 compatible) | Monthly/annual 2021–2025 | Industrial robot production quantity, weight and value | M8 Japan; M2 automation pace |
| **UN Comtrade, HS 847950 industrial robots** | Yes, UN statistical division | Restricted (internal use; no re-dissemination) | Annual 2021–2024 | Imports/exports of industrial robots by reporter and partner | M8 robot trade; M2 adoption proxy |
| **WIPO, patent indicators by technology** | Yes, UN specialised agency | Attribution (CC BY 4.0) | 2000–2022 | Patent publications and grants by origin, office and 36 technology fields | M2 automation innovation; M8 |
| **IFR, World Robotics** | No, industry federation | Restricted/paid (EUR 1,550 PDF; EUR 2,500 query; licence) | 2021–2026 editions | Installations, operational stock, applications, robot density, forecasts | Calibration only; not registry core |
| **OECD STAN 2025** | Yes, intergovernmental | Open/attribution (OECD terms, July 2024) | 1990s–2024 | Industry output, employment, investment, capital stock, 38 countries | M5/M8 structural change, **not robots** |
| **EU KLEMS & INTANProd 2025** | Yes, academic consortium | Attribution (CC BY 4.0) | 1995–2021/2023 | Capital, labour, energy, materials, services by industry | M5 growth accounting; M8 |

The US Census is the anchor. The 2022 Economic Census robotics tables report that 6.4% of US manufacturing plants had robots and 25.7% of manufacturing employees were exposed. The plant-size gradient is steep: among plants with 0–5 employees, 10.7% were adopters versus 44.9% non-adopters; among plants with 1,000+ employees, 2.2% were adopters versus 0.2% non-adopters. This is exactly the MSME-versus-large-firm distribution that M7 needs, and it is establishment-level, official and open. The 2018–2021 ASM table provides the annual companion. Both files are XLSX and small (31 KB and 42 KB).

China's NBS publishes monthly industrial robot output in its Industrial Production Operation releases. The October 2026 release reports 82,846 sets in the month (+26.0% year on year) and 874,141 sets in January–October (+32.3%); the 2025 total was 773,000. These are production numbers, not installations or stock, and NBS has no documented stable API. The existing `nbs_china.yaml` correctly marks the source restricted. Use the official press-release table, record the release URL and date, and do not scrape the undocumented `easyquery.htm` endpoint.

Japan's METI Production Dynamics Statistics is the best official production counterpart. The e-Stat table (survey code 00550200; table `0004061799` for 2025 and `0004032916` for the 2024 time series) covers sequence robots and intelligent robots, with quantity, weight and value. The Government of Japan Standard Terms of Use v2.0 are CC BY 4.0 compatible, so the source is attribution, not restricted. The practical barrier is that e-Stat requires a free `ESTAT_APP_ID`; the existing connector does not yet pass query parameters or inject the key, so the dataset should be registered as `verified: false` until that is fixed.

UN Comtrade HS 847950 is the only global robot trade series, but it is not open. The public preview API returned 55 rows for US imports in 2024, with a primary value of US$615.7 million and quantity 109,869.554 (the unit is not shown in the preview). The data-use policy says the data are provided for internal use and may not be re-disseminated without UNSD permission. The existing `comtrade.yaml` says "free for non-commercial use with attribution" and sets `redistribution: attribution`; that is too generous and should be corrected to `restricted`, with derived aggregates only. The same correction applies to the existing `china_imports` dataset.

WIPO's patent indicators are the best open global innovation series. The bulk ZIP (`https://www.wipo.int/documents/d/ip-statistics/wipo-data-patent-indicators.zip`, 4.0 MB) contains publication and grant counts by year, office, origin and 36 technology fields from 2000 to 2022. The 2022 file has 26,506 rows and 203 origins. There is no field called "robotics"; the closest fields are "Handling" (class 25), "Machine tools" (26), "Control" (12) and "Transport" (32). A robotics/automation patent proxy should combine those fields and state the limitation. WIPO's Open Access Policy makes new content CC BY 4.0, with attribution and a third-party-content exception.

The IFR is the only source with global installations and operational stock, but it is a commercial industry federation, not an official statistical body. The 2026 Industrial Robots report costs EUR 1,550 and the premium query EUR 2,500; the licence is at `https://vdma-verlag.com/download_10BDB.html`. The free executive summary and "sources and methods" PDFs can be used for calibration and definitions, but not for a reproducible country panel. This is the main data gap in the robotics block.

OECD STAN 2025 is often mistaken for a robotics source because it has investment and capital-stock series. It does not. The 2025 dataflow is `OECD.STI.PIE,DSD_STAN@DF_STAN_2025,1.0`; a live query for 2023 returned 22.4 MB, 38 countries, and measures such as `EST_METHOD` and `OBS_STATUS`, but no robot variable. The existing `datasets.csv` row `oecd/stan_robotics` should be replaced by `oecd/stan_industry_2025`, and the two literature rows that cite it (T7-03 and T7-04) should point to the US Census robotics table and WIPO patents instead. STAN remains useful for M5/M8, but it is not evidence on robot adoption.

EU KLEMS is a strong CC BY 4.0 source for industry-level growth accounting, capital and labour composition. It is a research consortium rather than an official statistical body, so it should be labelled as a peer-reviewed/academic source and used for triangulation. It covers Europe plus the UK, US and Japan, not China or India.

## 4. AI adoption and economic change

The AI-adoption surveys are the bridge between energy/robotics and the existing M2/M3/M7 models. They measure realised use, not exposure, and they all show a size gradient: large firms adopt faster, which is the mechanism behind the MSME/middle-class story.

| Source and dataset | First party | Legal class | Coverage in 2021–2026 | What it measures | Best model link |
|---|---|---|---|---|---|
| **US Census BTOS, national AI/SI tables** | Yes | Open (US government work) | 2023–2026, biweekly | % of firms using AI, by sector, size, state | M2 realised adoption; M7 size gradient |
| **UK ONS BICS, AI in businesses** | Yes | Attribution (OGL/CC BY; verify table) | 2023–2026 | AI use, robotics use, headcount effects, training response | M2/M3/M7 |
| **Statistics Canada, Canadian Survey on Business Conditions AI tables** | Yes | Attribution (StatCan Open Licence) | Q2 2024–Q2 2026 | AI use, RPA use, training/staffing changes, by size | M2/M3/M7 |
| **OECD ICT Access and Usage by Businesses — AI use** | Yes | Open/attribution (OECD terms) | 2023–2025 | % of enterprises using AI, by size and activity | M2 cross-country |
| **Eurostat `isoc_eb_ai` / `isoc_eb_ain2`** | Yes | Open | 2023–2025 | EU enterprise AI use by NACE and size | M2 (already registered) |
| **IMF WEO** | Yes | Attribution (IMF terms) | 2021–2031 | GDP, inflation, unemployment, debt, forecasts | M5 (already registered) |
| **World Bank WDI** | Yes | Attribution (CC BY 4.0) | 1960–2024 | GDP, population, investment, energy, manufacturing | M5/M8 (already registered) |
| **OECD STAN 2025** | Yes | Open/attribution | 1990s–2024 | Industry output, employment, investment, capital | M5/M8 |
| **EU KLEMS** | Yes, academic | Attribution (CC BY 4.0) | 1995–2021/2023 | Growth accounting, capital, labour, energy | M5/M8 |

The US BTOS is the strongest high-frequency series. The core AI/SI questions began on 26 October 2023 and are asked biweekly; the national file `https://www.census.gov/hfp/btos/downloads/National.xlsx` covers 11 September 2023 to 29 November 2026, with sector, subsector, employment-size, state and MSA files. The API is open, requires no key, and is rate-limited. The 2026 supplement (fielded October 2026–January 2027) adds workforce and hiring impacts. AI use has run at roughly 17–20% of firms in the December 2025–May 2026 cycles; the exact series should be pulled from the file, not quoted from a secondary summary.

The UK ONS BICS article (20 July 2026) reports AI use rising from about 12% in late 2023 to about 35% in June 2026 among businesses with 10+ employees. The size gradient is 28% for 0–9 employees versus 49% for 250+. Robotics use is only 2%. Most firms report no headcount change; about 6% of operational-improvement users report a decrease. 62% of firms citing an expertise barrier train or retrain. The article's data tables should be the citation, not the headline percentages alone.

Statistics Canada reports AI use of 6.1% in Q2 2024, 12.2% in Q2 2025 and 19.2% in Q2 2026. 27.8% of firms with 100+ employees used AI, versus 19.9% of firms with 1–4 employees. Robotic process automation use was 5.0% in 2026 versus 3.8% in 2025. 44.4% of AI users changed training or staffing; 32.0% trained existing employees; 32.8% of large AI users hired AI-skilled staff. The Q2 2025 table is 33-10-1004-01; the Q2 2026 table is 33-10-1167-01.

The OECD reports enterprise AI use of 8.7% in 2023, 14.2% in 2024 and 20.2% in 2025, with large firms at 52.0% and small firms at 17.4%. The dataset page is `https://data-explorer.oecd.org/s/343`; the underlying SDMX dataflow still needs to be pinned before it is registered. The OECD's terms allow extraction, adaptation and distribution for any purpose, including commercial, with citation, except for third-party data.

## 5. What aligns with the models

| Model | Directly aligned sources | What the source adds | What it cannot answer |
|---|---|---|---|
| **M1 demographic/migration gap** | World Bank WDI, UN DESA WPP (already) | Energy prices and energy jobs are not migration drivers in M1; use as context only | No migration response to energy shocks |
| **M2 AI exposure** | BTOS, ONS BICS, StatCan, OECD AI, Eurostat AI, IEA Energy and AI, LBNL, EIA | Realised adoption, size gradient, data-centre electricity constraint | No official China/India firm-level AI adoption series |
| **M3 skills mismatch/training** | ONS training response, StatCan training/staffing, BTOS 2026 supplement, EU KLEMS, Eurostat energy balances | Training demand from AI and from energy transition; occupational reallocation | No global training-need series; national surveys only |
| **M4 gravity** | None directly | Energy/robotics do not enter the gravity specification | No bilateral migration/robot link |
| **M5 GDP** | OECD STAN 2025, EU KLEMS, IMF WEO, World Bank WDI, EIA/Eurostat/UNSD energy | Industry productivity, energy costs, investment, capital stock | No open global robot capital stock |
| **M6 visa policy** | None directly | Green-skills and AI-talent visas are a policy question, not a measured flow | No visa category data linked to energy/robotics |
| **M7 MSMEs/middle class** | BTOS size tables, ONS size tables, StatCan size tables, Census robotics plant-size tables, Eurostat SBS (already) | Large-firm adoption advantage; MSME exposure and capital constraints | No global MSME robot-adoption survey |
| **M8 manufacturing/ports/China** | Census robotics, China NBS output, Japan METI output, Comtrade HS 847950, WIPO patents, OECD STAN, EU KLEMS, World Bank LPI (already) | Robot production, trade, adoption and innovation; China/India/Japan coverage | No open country-industry robot installation panel |

The strongest new alignment is M8. The United States is the only country with open plant-level robot adoption; China and Japan publish production; Comtrade measures trade; WIPO measures innovation. Together they let M8 distinguish four channels: US adoption, Chinese and Japanese production, global trade, and patenting. They do not let it estimate the global installed base. That should be stated as a limitation, not papered over with IFR press-release numbers.

The second alignment is M2/M5 through data-centre electricity. The IEA's global data-centre estimate is restricted; LBNL gives a US series and scenario range; EIA and Eurostat give the underlying electricity balances. A defensible M2/M5 satellite can estimate the electricity cost of AI adoption for the US and EU, and use the IEA global estimate only as a bounded scenario. It should not present a global data-centre electricity series as if it were official statistics.

The third alignment is M7. The size gradients in BTOS, ONS and StatCan, plus the Census plant-size table, show that the smallest firms are less likely to adopt AI or robots. That is the microfoundation for the MSME/middle-class argument: capitalisation and adoption are concentrated, and the productivity gap widens before it narrows. The data are national, not global, but they cover the US, UK and Canada, which are three of the 40 M2 economies.

## 6. What is not legally available, or not available at all

The global robot installation/stock panel is the main gap. IFR sells it; no official statistical agency publishes it. The free IFR executive summary gives world and regional totals and robot density for selected countries, but not a reproducible country-industry-year panel. Do not describe IFR summary figures as if they were an open dataset.

China's robot data are production-only. NBS publishes monthly output, not installations, and has no open licence or stable API. IFR's China installation estimates are paid. Comtrade gives China's robot imports and exports, but those are trade flows, not the domestic installed base. A China robot-adoption estimate would require a clearly labelled model, not a data claim.

India has no official robot-adoption survey. The available proxies are Comtrade HS 847950 imports, WIPO patent counts, World Bank manufacturing value added and ILOSTAT manufacturing employment. Any India robot-intensity number should be presented as a lower-bound trade proxy.

Data-centre electricity is globally weak. The IEA's global estimate is a restricted data product; LBNL is US-only; Ireland CSO is a national case study. There is no open, harmonised, country-year data-centre electricity series. The IEA chart is not downloadable. Use the report's scenario range and label it as an estimate.

AI adoption outside the US, UK, Canada, EU and OECD is thin. China and India have no official firm-level AI-adoption series in this window. The OECD AI surveys and national statistics cover the advanced economies; the ILO and ILOSTAT cover exposure, not realised adoption. This is a limitation for any global M2 claim.

Energy prices at the household and firm level are only partially open. EIA covers the US; Eurostat covers the EU; UNSD and IEA cover many countries but with restricted bulk terms. World Bank WDI has limited energy-price indicators. Do not build a global retail energy price panel from secondary sources.

## 7. Recommended additions to the registry

The following are worth registering now because they are first-party, their licences are clear enough to classify, and their identifiers are confirmed:

1. `eia/international_energy_bulk` and `eia/electricity_bulk` — open, HTTP ZIP, verified.
2. `eurostat/nrg_bal_c` and `eurostat/nrg_ind_ren` — open, SDMX, verified.
3. `unsd_energy/energy_statistics_api` — restricted, SDMX, verified with a sample query.
4. `wipo/patent_indicators` — attribution, HTTP ZIP, verified.
5. `census/robotics_2022` and `census/asm_robotics_2018_2021` — open, XLSX, verified.
6. `census/btos_national` — open, XLSX, verified; complements the existing BTOS rows in `datasets.csv`.
7. `oecd/stan_industry_2025` — open, SDMX, verified; replaces the mislabelled `oecd/stan_robotics`.
8. `statcan/ai_use_businesses` — attribution, table 33-10-1004-01, verified.
9. `iea/energy_statistics_browser` — restricted at registry level (product page CC BY, bulk data Non-CC), landing page, not bulk-verified.
10. `iea/energy_and_ai_data` — restricted, product page, derived aggregates only.
11. `irena/renewable_capacity_statistics` — restricted, manual/PxWeb, no automated access.
12. `ons/bics_ai` — attribution, article/table, to be verified once the series is pinned.
13. `estat_japan/industrial_robot_production` — attribution, e-Stat API, `verified: false` until `ESTAT_APP_ID` is configured.
14. `nbs_china/industrial_robot_output` — restricted, press releases, `verified: false` because there is no stable API.
15. `comtrade/industrial_robots` — restricted, preview API, verified for the HS 847950 query; derived aggregates only.

The registry needs two new domains: `energy` and `technology`. `energy` covers energy balances, electricity, prices and data-centre load. `technology` covers robots, automation, patents and AI adoption. The first domain in each dataset's `domains` list determines its storage folder, so put `energy` first for energy datasets and `technology` first for robotics/patent datasets.

The `oecd/stan_robotics` correction is a metadata correction, not a data revision. The old row should become `oecd/stan_industry_2025` with the real dataflow and a note that STAN has no robot variable. The two literature rows that cite it should be relinked to `census/robotics_2022` and `wipo/patent_indicators`; their arguments do not depend on STAN, so no finding changes.

## 8. Citation formats

Use the publisher's own format where one exists.

- EIA: "Source: U.S. Energy Information Administration, International Energy Data, accessed 6 December 2026."
- Eurostat: "Source: Eurostat, Complete energy balances (nrg_bal_c), extracted 6 December 2026."
- UNSD: "Source: United Nations Statistics Division, Energy Statistics Database, accessed 6 December 2026."
- IEA: "IEA 2026; Energy Statistics Data Browser, https://www.iea.org/data-and-statistics/data-tools/energy-statistics-data-browser, License: CC BY 4.0" — but add "product-level licence; bulk tables not redistributed" in the methods note.
- WIPO: "Source: WIPO IP Statistics Data Center, patent indicators by technology, accessed 6 December 2026, CC BY 4.0."
- US Census: "Source: U.S. Census Bureau, 2022 Economic Census, Manufacturing Industrial Robotic Equipment."
- Statistics Canada: "Source: Statistics Canada, Table 33-10-1004-01, <reference date>."
- ONS: "Source: Office for National Statistics, Business Insights and Conditions Survey, AI in UK businesses, 2023 to 2026."
- OECD: "OECD (2026), STAN 2025, https://data-explorer.oecd.org, accessed 6 December 2026."
- Comtrade: "Source: UN Comtrade Database, United Nations Statistics Division."

## 9. Bottom line

The open base can support a credible chapter on energy, robotics and economic change if it is built around four pillars: EIA/Eurostat/UNSD energy balances; US Census robot adoption; China/Japan robot production; and WIPO patents plus Comtrade robot trade. The IEA and IRENA fill global energy gaps but are restricted; IFR fills the robot-stock gap but is paid. The thesis should present the IFR series as a calibration benchmark, not as open data, and should present the US Census as the only open plant-level adoption evidence.

The existing model system does not need a new core model to use these data. M2, M5, M7 and M8 can absorb them as additional inputs or validation series. If a new module is wanted, the defensible one is a satellite "M9 energy-automation constraint": AI adoption raises data-centre electricity demand; electricity prices and capital costs feed back into adoption and manufacturing; robot adoption shifts labour demand; the net effect is estimated for the US and EU and bounded globally with IEA scenarios. That is a research design, not a data source, and it should be specified only after the user approves the extra model.
