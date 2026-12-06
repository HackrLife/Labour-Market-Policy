# Migration, visas and jobs, 2021–2026

This folder maps the official first-party data on immigration, visas, immigrant labour-market outcomes and the economic context needed to link them. It follows the same method as `docs/ai_jobs/`: one research note per source family, a master source map, a temporal coverage matrix and a heatmap. The companion register in `docs/research_register/` links each dataset to a research topic and a model.

## The fourteen source families

| # | Family | Main content | Jobs content |
|---|---|---|---|
| 1 | US Census and BLS | CPS basic monthly and ASEC, Census foreign-born tables, BLS annual foreign-born release | Direct |
| 2 | US ACS and IPUMS | ACS 1-year and 5-year, PUMS, IPUMS USA, migration-flow tables | Direct |
| 3 | US immigration administration | DOL OFLC PERM/LCA/H-2A/H-2B, USCIS hubs and data library, State Department visa statistics | Job offers and permits |
| 4 | Eurostat EU-LFS | Employment, unemployment, overqualification by citizenship and country of birth; 2021 migrant module; scientific-use microdata | Direct |
| 5 | Eurostat migration | Flows, stocks, first residence permits by reason, asylum applications and decisions | Permit proxy |
| 6 | OECD | International Migration Database, DIOC, Settling In, International Migration Outlook | Direct (outcomes) |
| 7 | ILO | ILOSTAT ILMS migrant labour outcomes, stocks and flows; Global Estimates | Direct |
| 8 | UN DESA | International Migrant Stock 2024 and 2020, bilateral matrices | None (stocks) |
| 9 | World Bank WDI | Migrant stock, net migration, asylum and refugee counts, remittances | None (context) |
| 10 | UK ONS and Home Office | LFS/APS microdata, EMP06 and A12, Census 2021, LTIM, visas, visa-holder earnings | Direct |
| 11 | Statistics Canada and IRCC | LFS immigrant tables, Census, IMDB income, PR admissions, work permits | Direct |
| 12 | ABS and Home Affairs | Census, ACMID, ACTEID, LFS migrant tables, LEED, visa grants | Direct |
| 13 | Other European offices | Destatis, INSEE, INE, Istat, CBS | Direct |
| 14 | GDP context | World Bank, IMF WEO, OECD and Eurostat national accounts and unemployment | None (context) |

## What the map contains

The master document is `SOURCE_MAP.md` (about 15,700 words). It documents 225 datasets across the fourteen families, with the measurement concept, jobs content, migration and visa content, access route and caveats for each family. The temporal coverage table records the earliest year, the years actually available in 2021–2026, the jobs content and the linkage keys for every dataset. The closing sections explain how to build the migration–visa–GDP panel, the harmonisation problems, the gaps and the recommended core panel.

The machine-readable companions are `source_inventory.csv` (225 rows) and `temporal_coverage_matrix.csv` (225 rows × 2021–2026, coded Y/P/N). `figures/coverage_2021_2026.png` aggregates availability by source family. The fourteen per-source notes in `notes/` carry the URLs, dataset-level detail and caveats.

## Structural findings

**The data are mature; the constraint is definitional, not temporal.** Unlike the AI panel, which only begins in 2021 for most sources, immigration data run continuously for decades. The difficulty is that four different populations are measured: foreign-born, foreign citizen or non-national, visa holder, and migrant flow. The US CPS and ACS measure foreign-born residents; Eurostat's citizenship tables measure non-nationals; the DOL and USCIS files measure applications and petitions; the State Department measures visas issued. None of these is interchangeable, and the panel must state which concept each series uses.

**Coverage peaks in 2021 and thins towards 2026.** 191 datasets have data for 2021, falling to 173 in 2024, 135 in 2025 and 50 with any 2026 observation. The 2021 peak is partly the one-off EU-LFS migrant module, which exists only for 2021. The 2025 fall is structural: Eurostat detailed flows, the OECD Explorer series and the ACS 5-year vintages mostly end in 2024. Only 20 datasets cover all six years fully, and only 25 have a full 2026 observation; 2026 is partial everywhere.

**Jobs content is concentrated in the survey sources.** 132 of the 225 datasets contain labour-market content. The CPS, ACS, EU-LFS, OECD labour series, ILO ILMS, ONS, StatCan, ABS and the five national European offices supply employment, unemployment, occupation, earnings and overqualification. The administrative visa files supply job offers, requested occupations and permit categories, not realised employment. UN DESA and the World Bank supply stocks and context only.

**Visa data measure decisions, not workers.** DOL PERM and LCA files record proposed jobs, offered wages and requested positions. USCIS records petition decisions. The State Department records visas issued. None of them follows a visa holder into employment. The one direct link between a visa and a labour outcome is the UK Home Office–HMRC matched dataset, which reports PAYE earnings by visa route. That is the model for what a visa-to-job link requires, and most countries do not publish it.

**The GDP link is country-year, not migrant-specific.** The economic context series (World Bank, IMF, OECD, Eurostat) are country-year aggregates. They join cleanly to destination-country migration stocks and flows, and to immigrant labour outcomes where those are published by destination and year. They do not join to origin-destination flows except through gravity-style models, and they cannot identify migrant-specific GDP effects without a shift-share or similar design.

## Comparability traps

The four populations above are the first trap. The second is stock versus flow: UN DESA and Eurostat population tables are stocks on a date; Eurostat migration and OECD inflow tables are annual flows; visa grants are administrative events that may never become arrivals. The third is the EU-LFS 2021 framework break, which changed the migration-status variables and flags breaks in the overqualification series. The fourth is classification: the US uses SOC, the EU uses ISCO-08, Canada uses NOC, Australia uses ANZSCO, and the national European offices use their own variants. The fifth is the fiscal versus calendar year: DOL and USCIS files are fiscal-year, the State Department is fiscal-year for annual tables and monthly for issuances, and most survey data are calendar-year.

## Building the panel

The recommended core panel has four layers. Migration flows: Eurostat `migr_imm1ctz` and `migr_imm5prv`, OECD permanent and temporary inflows, UN DESA bilateral stocks as the stock anchor. Visa and permit policy: Eurostat `migr_resfirst` by reason, DOL OFLC and USCIS for the US, Home Office for the UK, IRCC for Canada, Home Affairs for Australia. Immigrant labour outcomes: EU-LFS `lfsa_ergan`, `lfsa_urgan`, `lfsa_eoqgan` and `lfsa_eoqgac`; CPS and ACS; OECD labour series; ILO ILMS. Economic context: WDI GDP and GDP per capita growth, IMF WEO, Eurostat national accounts. Join on destination country-year, with origin-destination where the flow data allow it, and lag GDP by one year to avoid simultaneity.

## Files

- `SOURCE_MAP.md` — master source map, 225 datasets
- `source_inventory.csv` — dataset-level inventory
- `temporal_coverage_matrix.csv` — 2021–2026 availability matrix
- `figures/coverage_2021_2026.png` — coverage heatmap by source family
- `notes/` — fourteen per-source research notes

The cross-reference to the thesis lives in `docs/research_register/datasets.csv`: one row per dataset with its topic tag, the model it feeds and a core-panel flag (33 datasets). Topic and model tags are assigned at source-family level for now and will be refined dataset by dataset as each model is built; the register README records this.
