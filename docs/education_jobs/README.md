# Education, skills and graduate labour markets, 2021–2026

This folder maps the official first-party data on education supply, adult skills, graduate labour-market outcomes and the field-of-study detail needed to connect them to jobs and visas. It follows the same method as `docs/ai_jobs/` and `docs/migration_jobs/`: one research note per source family, a master source map, a temporal coverage matrix and a heatmap. The companion register in `docs/research_register/` links each dataset to a research topic and a model.

## The eleven source families

The source map is organised in eleven sections. The coverage table and heatmap split the US complex, the four other sender countries and the World Bank into separate labels, which is why the figure shows fourteen rows.

| # | Family | Main content | Jobs content |
|---|---|---|---|
| 1 | UNESCO UIS | Global enrolment, attainment, expenditure and SDG 4 indicators, 240 countries | None (context) |
| 2 | OECD Education at a Glance | Enrolment, entrants and graduates by field; employment, unemployment and earnings by attainment and field | Direct (aggregate) |
| 3 | Eurostat education and training | UOE enrolment, graduates and finance; LFS outcomes; overqualification; 2024 job-match module; training | Direct |
| 4 | US NCES, Census and BLS | IPEDS, College Scorecard, ACS attainment and earnings, BLS CPS education tables | Direct |
| 5 | UK HESA, ONS and DfE | HESA student tables, Graduate Outcomes, LFS, GLMS and LEO tax-year earnings | Direct |
| 6 | India AISHE | Institution-reported enrolment, examination out-turn, GER and institution counts | Graduate counts only |
| 7 | China MOE and NBS | MOE statistical tables and bulletins, NBS data, university employment-quality reports | Partial |
| 8 | OECD PIAAC | Adult literacy, numeracy and problem solving with field, occupation and migration background | Direct (2023 cross-section) |
| 9 | Other sender countries | Nigeria NBS, Philippines PSA/CHED, Indonesia BPS and Brazil INEP systems | Partial (LFS only outside Brazil) |
| 10 | Cedefop | Skills Forecast to 2035 by occupation and qualification; European Skills Index | Demand forecast |
| 11 | World Bank | EdStats, WDI education indicators, Human Capital Index | None (context) |

## What the map contains

The master document is `SOURCE_MAP.md` (about 10,750 words). It documents 128 dataset products across the eleven families, with the measurement concept, supply content, labour-market content, access route and caveats for each family. The temporal coverage table records the earliest year, the years actually available in 2021–2026, the jobs content and the linkage keys for every dataset. The closing sections set out the chain from enrolment to mismatch, the comparability breaks, the gaps and the recommended core panel.

The machine-readable companions are `source_inventory.csv` (128 rows) and `temporal_coverage_matrix.csv` (128 rows × 2021–2026, coded Y/P/N). `figures/coverage_2021_2026.png` aggregates availability by source family. The eleven per-source notes in `notes/` carry the URLs, dataset-level detail and caveats.

## Structural findings

**Supply is rich and near-universal; outcomes are the bottleneck.** UIS, OECD, Eurostat, IPEDS, HESA, AISHE, MOE and INEP all publish annual enrolment and completion counts, most by field, and several run from the 1990s or earlier. But these series measure enrolment and attainment, not skills and not placement. A graduate count says how many qualifications were awarded in a field; it does not say what graduates can do, whether they found work, what they earn, or whether the job uses the qualification. Only 59 of the 128 datasets contain any labour-market content, and the outcome series that do exist are concentrated in the United States (College Scorecard, ACS, BLS), the United Kingdom (Graduate Outcomes, LEO), the European Union (LFS outcomes and the 2024 job-match module) and a single 2023 PIAAC cross-section covering 31 countries. For most of the world, including most sender countries, the map measures supply and nothing else.

**Coverage peaks in 2023 and thins sharply towards 2026.** 91 datasets have data for 2021 (86 with a full-year observation), 93 for 2022 (88 full), 98 for 2023 (93 full), 94 for 2024 (86 full), 57 for 2025 (45 full, 12 partial) and 9 with any 2026 observation, all of them partial; no dataset has a full-year 2026 observation. Forty-two datasets cover 2021–2025 fully, eight have some data in all six years, and seventeen have nothing in the window. The 2023 peak is not a data boom: it is the last year most outcome series report, plus the PIAAC 2023 cross-section. The 2025 fall is structural, because Eurostat graduate tables end in 2024, the UK Graduate Outcomes survey ends in 2023/24, India's final AISHE is 2023-24 and China's field detail ends in 2022. Only UIS SDG availability ranges and Cedefop projections reach 2026, and neither is an observed outcome.

**Field of study is the bridge, and it is the weakest link.** Field detail appears in the supply data (UIS, Eurostat `educ_uoe_grad02`, OECD `DF_UOE_NF_RAW_FIELD`, IPEDS, HESA, AISHE, MOE, INEP) and can be carried into demand and visa data only through occupation. Yet only two sources observe field and occupation or mismatch together: PIAAC 2023, which has the field of the highest qualification and ISCO-08 occupation for the same person, and the Eurostat 2024 LFS module, which cross-tabulates field against reported job match at aggregate level. The US uses CIP, the UK uses CAH, and China, India and the Philippines use national categories; none is ISCED-F. A CIP-to-ISCED-F, CAH-to-ISCED-F or Chinese/Indian field crosswalk has to be built and documented by the researcher. The safe rule is one-digit ISCED-F for global comparison, two digits only with a published crosswalk, and never three digits across systems.

**India and China are the largest sender countries and have the thinnest recent outcome data.** AISHE's latest final report is 2023-24, published in July 2026; the 2025-26 collection is open but not a released dataset. Its five products carry enrolment, examination out-turn, GER and institution counts, and none is tagged as labour-market content. China's ten products carry annual supply totals and some field tables, but field detail ends in 2022 and the university employment-quality reports are fragmented and largely not public at the level a panel needs. A global model that omits India and China is not global. A model that includes them must accept a two-to-three-year publication lag, no graduate outcome series, and field categories that require manual mapping. This is a data constraint to state in the thesis, not a reason to drop the countries.

**Private expansion is measurable, but not on a common definition.** The rapid growth of private education can be tracked from several official sources: UIS enrolment by type of institution (which replaced the older private-enrolment indicator in February 2026 and documents no bridge), OECD's public, government-dependent private and independent private categories, Eurostat's public, private-dependent and private-independent sector classification, AISHE's Government, Private Aided and Private Un-aided split, China's non-government education system, the Philippines' SUC/LUC/OGS/private classification and Brazil's INEP administrative category. These are ownership classifications. UIS 4.5.6 and the EdStats finance series classify funding, not ownership, and must not be used as private-share proxies. The first analytical step for the private-expansion hypothesis is therefore a harmonised ownership variable, not a headcount series.

**No education dataset contains a visa variable.** Visa selection cannot be joined directly to field of study. The only defensible link is two-step: map fields to occupations with the PIAAC 2023 transition matrix, then apply that mapping to the occupation-coded work-visa series in the migration panel, such as the US PERM and LCA records with SOC codes and the UK sponsored-work tables with SOC 2020. The join is always field to occupation to visa, never field to visa.

## Comparability traps

The first trap is the classification standard. ISCED 2011 is the education-level standard in UIS, Eurostat UOE and OECD UOE, but EU-LFS attainment uses ISCED 1997 before 2014, Cedefop reports a 2014 qualification-processing change, PIAAC Cycle 1 uses ISCED 97 and Cycle 2 uses ISCED-A 2011. Any series spanning 2014, 2018 or 2023 needs a documented level bridge. ISCED-F 2013 is the field standard in UIS, Eurostat and OECD, but the US, UK and the large Asian systems use national field classifications, and PIAAC's 16-category scheme is based on ISCED-F but not exactly mappable back.

The second trap is the unit of observation. Enrolment is a stock or an entry flow; graduates are a completion flow; attainment is a population stock. AISHE's examination out-turn refers to the previous academic session, so the survey year and the graduate year differ by one. A stock cannot be differenced into a flow without assumptions about deaths, migration and returns to education, and a flow cannot be cumulated into a stock without a survival model. Keep the three objects in separate variables.

The third trap is time alignment. Academic years, calendar years and fiscal years coexist. UOE enrolment uses the national academic year, graduates may use the academic or calendar year, finance uses the fiscal year, and UK and Indian series are labelled by academic or survey year. The coverage matrix counts an academic year in both calendar years it spans; every series must be converted to a stated reference period before joining, and the conversion rule recorded in the codebook.

The fourth trap is headcount versus full-time equivalent. IPEDS E12 publishes both unduplicated headcount and FTE, EAG C5 measures expenditure per FTE, and Eurostat `educ_uoe_enrt01` separates full-time and part-time intensity. Headcount is the right denominator for graduate supply, because each head is a potential entrant; FTE is the right denominator for finance and capacity. Mixing them produces spurious cross-country differences in spending per student and enrolment rates.

## Building the panel

The recommended core panel has five layers. Supply: Eurostat `educ_uoe_grad02` for the EU, OECD `DF_UOE_NF_RAW_FIELD` for the OECD, IPEDS Completions for the US, HESA Table 50 for the UK, INEP CES for Brazil, AISHE out-turn for India, MOE discipline tables for China and UIS C7 for the rest of the world. Outcomes: Eurostat `lfsa_ergaed`, `lfsa_urgaed`, `edat_lfse_24` and `edat_lfse_25`; OECD `DF_LSO_NEAC_EMP` and `DF_LSO_NEAC_UNEMP`; HESA GO Table 28 and LEO; BLS CPS Table 7; PIAAC 2023 for individual-level returns. Mismatch: `lfsa_eoqgan` as the annual series, the three 2024 module tables (`lfso_24match02`, `lfso_24match06`, `lfso_24match11`), PIAAC for field-specific mismatch, HESA GO Chart 14 and the Cedefop ESI. Skills: PIAAC 2023 as the primary measure, with UIS 4.4.1 ICT participation as context. Demand: the Cedefop Skills Forecast by ISCO-08 occupation and qualification; for the US and the rest of the world, demand must come from outside this map and should be declared as such.

The common key is country-year with ISO3 codes and a stated reference period. The analysis keys are ISCED 2011 level, ISCED-F 2013 field and ISCO-08 occupation. Build a balanced EU/OECD core from 2014, the first year of ISCED 2011 in EU-LFS attainment, to 2024, and a global unbalanced UIS panel covering the decade before the window as well as the window itself. Add PIAAC 2023 and the 2024 LFS module as cross-sections.

Joining to the migration panel is a country-year merge with the Eurostat citizenship stock series, OECD migration flows and UN DESA stocks. Education by citizenship is observed directly only in `lfsa_eoqgan` (overqualification by citizenship) and `edat_lfse_02` (early leaving by country of birth); any richer education-by-origin analysis needs the LFS scientific-use microdata. Joining to the GDP panel is a country-year merge with WDI GDP per capita and the Penn World Table. Joining to visa selection is the two-step field-to-occupation-to-visa operation described above.

The defensible core is four supply series (Eurostat, OECD, IPEDS, HESA), one outcome family (Eurostat LFS, with OECD LSO and HESA GO as comparators), one mismatch series (Eurostat overqualification, supplemented by the 2024 module and PIAAC), one skills cross-section (PIAAC 2023) and one demand projection (Cedefop). Everything else is context, a robustness check or a source for countries outside the core.

## Files

- `SOURCE_MAP.md` — master source map, 128 datasets
- `source_inventory.csv` — dataset-level inventory
- `temporal_coverage_matrix.csv` — 2021–2026 availability matrix
- `figures/coverage_2021_2026.png` — coverage heatmap by source family
- `notes/` — eleven per-source research notes

The cross-reference to the thesis lives in `docs/research_register/datasets.csv`: one row per dataset with its topic tag, the model it feeds and a core-panel flag. Topic and model tags are assigned at source-family level for now and will be refined dataset by dataset as each model is built; the register README records this.
