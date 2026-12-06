# Research register

This folder is the cross-reference layer between the data and the thesis. The source maps in `docs/ai_jobs/`, `docs/migration_jobs/`, `docs/education_jobs/` and `ENERGY_ROBOTICS_AUTOMATION_SOURCES.md` answer "what exists". The register answers three different questions:

1. Which dataset can answer which research question?
2. Which papers already use that dataset, and what did they find?
3. Which model does the dataset feed, and what does the model output?

## Layers

| Layer | File | Content |
|---|---|---|
| Datasets | `datasets.csv` | One row per dataset: id, source, coverage, unit, access, topics it can answer, model it feeds |
| Topics | `topics.yaml` | Research questions, unit of analysis, required variables, candidate datasets, key literature |
| Literature | `LITERATURE_MAP.md` and `literature.csv` | Topic by topic: the papers that define the question, the evidence they use, what they find, and what is still open |
| Models | `models.yaml` | Model specification, inputs, outputs, assumptions, status |

The join key is the dataset id used in the repository registry (`source/dataset`), so the register and the ingested data never drift apart.

## Rules

- A dataset appears in `datasets.csv` only if it is in a source map and its URL has been checked against the live page.
- Literature entries need a DOI or a stable URL. No citation is added from memory; each is verified through Crossref before it enters the map.
- A topic can have several candidate datasets; the "core" column marks the one that will actually be used in the model.
- Models record their assumptions explicitly, because the 30-year projections are conditional on them.

## Order of work

1. Populate `datasets.csv` from the AI, migration and education source maps (all three blocks are now in).
2. Fix the topic taxonomy in `topics.yaml`.
3. Build the literature map, topic by topic, with verified references (all twelve topics T1–T12 complete).
4. Specify the models in `models.yaml`, starting with the demographic accounting and migration gap model.
5. Build the models in `models/`, each with a config file and a reproducible output.

## Status

`datasets.csv` currently holds 529 datasets: the 225 migration, visa and GDP-context datasets, the 128 education, skills and graduate-labour-market datasets, the four WPP 2024 demographic extracts, the 125 AI-and-jobs datasets from `docs/ai_jobs/`, seven GDP, robotics, population and visa datasets added to support the literature links, the manufacturing, logistics and trade extracts added for M8, eight literature-reference datasets registered to anchor the T1, T2, T8–T12 evidence links (ECB SAFE, ESCO, ESS, OECD ALMP, OECD SDBS, OECD TiVA, World Bank Enterprise Surveys and WDI GDP), seven M3 education extracts (UIS graduate supply, school-age population and field shares; ILOSTAT occupation and normative mismatch; IPEDS CIP completions; China MOE discipline counts), and 17 energy, robotics and automation rows. Each is tagged with its topic and model, and 130 are marked as core-panel datasets (33 migration, 35 education, 4 WPP, 41 AI, 7 model-input, 4 energy/robotics, 3 MSME, 3 manufacturing-trade). The tags are assigned at source-family level, which is enough to see the structure but not yet a per-dataset judgement; they will be refined as each model is specified.

`ENERGY_ROBOTICS_AUTOMATION_SOURCES.md` adds the legal source map for the new block: EIA international and US electricity bulk files, Eurostat energy balances and renewable share, IEA Energy Statistics and Energy and AI, UNSD energy, IRENA, WIPO patent indicators, US Census robotics and BTOS, OECD STAN 2025, Statistics Canada AI use, ONS BICS, Japan METI robot production, China NBS robot output and UN Comtrade HS 847950. The registry now has 37 sources and 126 datasets. The IEA and IRENA entries are restricted at registry level; Comtrade was corrected from attribution to restricted because its terms prohibit re-dissemination; and `oecd/stan_robotics` was relabelled `oecd/stan_industry_2025` because STAN contains no robot variable. The T7-03 and T7-04 literature rows were relinked to the US Census robotics table and WIPO patents; no finding or data value changed.

`LITERATURE_MAP.md` and `literature.csv` now cover all twelve topics and 176 papers: T1 (AI adoption and labour demand, 12), T2 (AI exposure and occupational change, 13), T6 (education expansion and graduate mismatch, 19), T5 (immigrant labour-market integration, 17), T4 (visa and permit policy design, 18), T3 (immigration flows and labour supply, 18), T7 (demographic ageing and dependency, 20), T8 (GDP, productivity and fiscal sustainability, 11), T9 (training and active labour-market policy, 12), T10 (political economy of migration policy, 12), T11 (MSMEs, capitalisation and the middle class, 12) and T12 (manufacturing, ports and China exposure, 12). Every DOI was resolved through Crossref on 6 December 2026, and every entry records the evidence base, the finding, the relevance to the thesis, the model and the dataset links. All 176 entries now resolve to dataset ids registered in `datasets.csv`; 84 rows were relinked or filled on 6 December 2026, and the new reference datasets are in the source registry. The literature layer only admits references whose DOI has been checked.

`M1` is built in `models/m1_migration_gap/` on the WPP 2024 medium, low and zero-migration variants. It covers 40 economies, 2025–2055, and produces the required net migration to hold working-age populations at 2025 levels, the gap against 2015–2024 flows, origin feasibility for India, China, Nigeria and the Philippines, and old-age dependency under five scenarios. The headline result is that the 40 destinations would need 22.2 million net migrants a year, 6.45 times recent flows; the four origins can supply 6.47 million at a 0.5% ceiling and their own demographic surplus, 29.1% of the gap (77.2% excluding China). The WPP extracts and full-file hashes are in `data/undesa/wpp_2024/`.

`M2` is built in `models/m2_ai_exposure/` on the ILOSTAT generative-AI exposure gradients for 2024, with the M5 working-age population path as the demographic base. Twenty-four of the 40 economies have a direct gradient; the other sixteen, including China and the United States, use the employment-weighted average of their World Bank income group and are flagged as bridged. High-exposure employment is 28% in high-income, 20% in upper-middle-income and 13% in lower-middle-income economies. Baseline adoption displaces 35.1 million jobs and augments 29.3 million by 2055, a net loss of 5.9 million (−0.26%); the augmentation-led path adds 42.8 million and the substitution-heavy path loses 38.1 million. China's working-age decline cuts its baseline employment by 220 million, more than thirty times the central AI effect. The ILOSTAT vintage is in `data/ai/ilostat/employment_by_ai_exposure_annual/`.

`M3` is built in `models/m3_skills_mismatch/` on UNESCO UIS graduate supply by field, ILOSTAT ISCO-08 employment and normative mismatch, NCES IPEDS CIP completions and China MOE discipline counts. The 40 M2 economies produced 25.56 million tertiary graduates in the latest year; 17.7% are in fields whose supply grew more than 10 percentage points faster than the occupations that absorb them. Arts and humanities (+9.7pp), agriculture (+5.7pp), services (+3.5pp) and health (+3.1pp) are oversupplied; social sciences (−3.8pp) and natural sciences (−0.8pp) run short, while engineering (+0.1pp) and ICT (+1.1pp) are close to balance. The weighted overqualification rate is 42.2%, and 339.9 million workers in 37 economies need training or redeployment by 2035 (14.8% of employment), led by Korea (51.8%), the UAE (36.3%) and the United States (30.9%); China's 40.0 million and India's 64.1 million dominate the absolute total. A static reallocation test shows that moving 10 points of the cohort from oversupplied to shortage fields cuts the mismatch index from 17.7% to 12.5%, while the same move into engineering and ICT reaches only 13.1%; 20 points reaches 10.0%. The UIS, ILOSTAT, IPEDS and China MOE extracts are in `data/education/`.

`M5` is built in `models/m5_gdp_projection/` on the IMF WEO October 2026 forecast and the World Bank WDI real GDP series, stacked on the M1 labour-supply scenarios. The 40 economies grow from US$89.1 trillion in 2025 to US$127.5 trillion in 2055 at 1.20% a year; zero net migration removes US$7.7 trillion of 2055 output, while the high-migration path adds US$13.2 trillion. Korea, China, Spain, Poland and Italy face the largest age-related spending pressure. The IMF and WDI extracts and checksums are in `data/imf/weo_2026/`.

`M6` is built in `models/m6_visa_policy/` on the OECD standardised permanent and temporary inflow series, which cover 29 and 34 destinations respectively over 2021–2025. The 34 destinations issued 9.87 million first permits in 2024; work permits were 2.51 million (25.4%), with family (19.1%), study (18.8%) and free movement (10.2%) making up most of the rest. A skills-first selection switch raises work permits 25.2% by 2055 (+0.63 million) without changing the total, led by the United States (+0.24 million), Canada and the United Kingdom (+0.06 million each) and Germany (+0.05 million). The student-to-work pipeline is the only lever that raises work and total permits together (+18.5% and +4.7%, +0.46 million); a temporary-permit cap cuts work permits 8.1% and total permits 4.5%, while sectoral expansion adds 5.6% work and 1.4% total. Against M1's required inflows, the 2024 baseline covers 2.19x required persons in the United States, 1.03x in Germany and 0.57x in Japan. The OECD extracts and SHA-256 hashes are in `data/migration/oecd/`.

`M7` is built in `models/m7_msme_middle_class/` on Eurostat SBS, US Census SUSB and the World Bank PIP, with official China and India calibration points. SME employment shares run from 19.6% in India (registered MSMEs) to 80% in China (urban employment); the US is 45.9% and Germany 55.5%. By 2035 the US falls to 42.4% in the baseline and 37.4% under concentration; the relative middle class is 45.8% in the US, 52.0% in China and 71.0% in India, and a 2-point-per-decade Gini rise cuts it by 4-10 points. The extracts are in `data/msme/`.

`M8` is built in `models/m8_manufacturing_ports/` on UN Comtrade merchandise imports, ILOSTAT manufacturing employment and the World Bank Logistics Performance Index. Import exposure is the China share of each economy's merchandise imports times manufacturing employment, discounted by port logistics quality. 36.47 million manufacturing jobs in 35 economies are exposed, 26.96 million of them in emerging economies; India (10.83 million), Indonesia (6.10 million) and Brazil (2.96 million) carry the most. Reshoring 10 points of China share by 2030 restores 5.82 million jobs, diversification of 5 points 1.45 million, and port investment 0.65 million. The extracts are in `data/manufacturing/`.
