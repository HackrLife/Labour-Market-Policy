# ILO and ILOSTAT: AI and employment source map

**As-of date:** 6 December 2026. This inventory separates direct, one-off survey evidence about AI use from the ILO’s derived occupational-exposure classifications and the official labour-market outcomes that can be linked to those classifications. ILOSTAT is a national-statistics compilation and an official international statistical source; its labour tables are not all direct ILO surveys. The live catalogue and API were checked for the series identifiers, time coverage and frequency reported below. [5] [6]

## AI-specific records

### 1. ILO 2023 Global Index of Occupational Exposure to Generative AI

This is a derived research index, not a recurring adoption survey or official observed statistic. The study assigns GPT-4-generated task and occupation scores for large language models to ISCO-08 occupations, combines them with ILO employment distributions and reports possible exposure/augmentation/automation categories and employment shares. The paper reports roughly 25,000 GPT-4 API calls and uses 3,123 ISCO task descriptions across 436 ISCO-08 four-digit occupations. Its underlying employment mapping can be detailed beyond public ILOSTAT tables through ILO-held harmonized microdata; that microdata is not thereby made public. The paper was published in 2023, but does not supply an annual observation series. [1] [2]

- **Name:** *Generative AI and Jobs: A global analysis of potential effects on job quantity and quality* (ILO Working Paper 96; first Global Index).
- **Unit / frequency / geography:** Task and occupation score; global employment estimate; one research vintage, not a recurring frequency; global, with country, regional and income-group employment estimates.
- **Earliest/latest / window:** 2023 index vintage; the paper does not define a labour-survey reference year for the synthetic task scores. `2023` is publication/index vintage, not an observed annual labour-market series.
- **Classification / AI content:** ISCO-08 (task and four-digit occupation structure); **derived** GenAI capability/exposure and potential automation/augmentation—not workplace adoption or observed job effects.
- **Key variables:** task text; task/occupation score; ISCO-08 code; occupational exposure/augmentation/automation category; employment totals and shares by sex, country/income grouping.
- **Access:** Official working paper and online version; published methodological material and tables are accessible. No public individual-level worker microdata is provided by this index. The paper states that some detailed occupational definition data were available from the authors, so availability of every intermediate score file should not be assumed.
- **URL:** Official publication landing page and online paper are in references [1] and [2].

### 2. ILO 2025 Refined Global Index of Occupational Exposure to GenAI

The updated index changes the exposure framework to four ordered exposure gradients, alongside minimal exposure and no/uncategorized exposure groups. It combines task-level data, a Polish occupational classification, worker assessments and expert input with AI-model predictions. The official paper says the 2025 estimates are a static snapshot “at the start of 2025”; this is an index reference, not a statement that every input was collected in 2025. The official online paper links a task-level score browser at [the ILO-referenced task-score site](https://pgmyrek.github.io/2025_GenAI_scores_ISCO08/). It reports employment shares exposed to GenAI and makes clear these are potential exposure estimates, not actual adoption or realised employment change. [3] [4]

- **Name:** *Generative AI and Jobs: A Refined Global Index of Occupational Exposure* (ILO Working Paper 140).
- **Unit / frequency / geography:** Task and occupation scores; country/global employment-share estimates; one-off vintage; global ISCO-08 index, with underlying survey/task work in Poland.
- **Earliest/latest / window:** 2025 index edition. The paper does not report a dated start and end for the Polish survey fieldwork; keep the fieldwork year **unverified** rather than treating the publication date as a collection date.
- **Classification / AI content:** Polish six-digit occupational classification and ISCO-08 (the global index reports four-digit occupations); **derived** GenAI task scores and exposure gradients.
- **Key variables:** task-level automation-potential score; occupational mean and standard deviation; exposure gradient 1–4; minimal-exposure and not-exposed categories; occupation; estimated employment shares.
- **Access:** Working paper, interactive online text and a task-score browser linked from that text are public. The publication does not provide a public individual respondent microdata file. See [3], [4] and the linked score site.
- **URL:** [3] and [4]; task-level score link is embedded in [4].

### 3. ILO 2025 Polish worker survey accompanying the refined index

Unlike the two score indices, this is the relevant direct AI-question source. The working paper reproduces survey items on respondents’ familiarity with AI, how often they use AI tools at work, expected effects in their industry, and perceived likelihood that their own job may be replaced. It also asks respondents to rate the GenAI automation potential of randomly selected occupational tasks and whether they perform similar tasks. It is a one-off research instrument administered through computer-assisted web interviews using an online platform in Poland, not an ILOSTAT recurring national statistical questionnaire. The article reports 1,640 unique participants initially, 1,535 retained after filtering, and 52,558 valid task-score data points covering 2,861 tasks. It does not state the fieldwork dates; for first collection year and the year of the microdata, use **unverified**. [4]

- **Name:** Worker/task-assessment survey reported in ILO Working Paper 140.
- **Unit / frequency / geography:** Person and person-task assessment; one-off; respondents in Poland, sampled across ISCO-08 one-digit occupational groups.
- **Earliest/latest / window:** **Unverified**. The paper’s “start of 2025” language describes the index snapshot, not a stated fieldwork date. Do not infer survey collection year from publication year.
- **Classification / AI content:** ISCO-08 one-digit strata plus Polish six-digit occupation/task list; **explicit** AI-use, AI-familiarity, AI-expectation and task-automation questions.
- **Key variables:** AI familiarity; frequency of AI-tool use at work (never to daily); years in current profession; anticipated industry impact; perceived own-job replacement probability (0–100); perceived task automation potential (0–100); whether respondent performs a similar task; sex, age, education, occupation, residence.
- **Access:** Paper and questionnaire text are public; no public respondent-level microdata/download is identified in the paper. Collection of employer/National Statistical Office microdata is separate and restricted as described in [9].
- **URL:** Official online paper [4] and publication page [3].

### 4–9. ILOSTAT employment by sex/age and generative-AI exposure

ILOSTAT now publishes a special employment breakdown by a **derived GenAI exposure-gradient classification**. This is not a survey question and is not evidence that an individual worker or employer used AI. The API’s classification dictionary identifies total and exposure categories: gradient 1 (low exposure, high task variability), gradient 2 (moderate exposure, high task variability), gradient 3 (significant exposure, high task variability), gradient 4 (highest exposure, low task variability), minimal exposure (gradient 5), and “not elsewhere classified” (X). Values are employment counts in thousands. In the current catalogue, annual tables end in 2025, while the quarterly tables run through 2026Q3 and monthly tables through 2026M09. [5] [6]

The current catalogue/API identifies these separate tables. `first_ai_year` is `none` in the sense required by this inventory: no AI-use content was collected in the labour series; AI relevance is assigned by a derived exposure label. The assigned classification is based on the 2025 refined index, while the labour counts are historical.

- **Name / identifier:** Employment by sex and generative AI exposure (thousands), annual — `EMP_TEMP_SEX_GAI_NB_A`. **Unit:** employed persons (thousands). **Frequency:** annual. **Geography:** country reference areas in ILOSTAT. **Earliest observation:** 1996. **Latest:** 2025. **Years 2021–26 actually present:** 2021, 2022, 2023, 2024, 2025. **Classification:** sex and ILO GAI exposure gradient. **AI content:** derived. **Variables:** employment count; sex; total/exposure gradient. **Access:** ILOSTAT API/data explorer/bulk CSV. **URL:** [direct table download](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_GAI_NB_A&format=.csv).
- **Name / identifier:** Employment by sex and generative AI exposure (thousands), quarterly — `EMP_TEMP_SEX_GAI_NB_Q`. **Unit:** employed persons (thousands). **Frequency:** quarterly. **Geography:** country reference areas. **Earliest observation:** 1996Q2. **Latest:** 2026Q3. **Years 2021–26 actually present:** 2021, 2022, 2023, 2024, 2025, 2026 (through Q3). **Classification:** sex and ILO GAI exposure gradient. **AI content:** derived. **Variables:** employment count; sex; exposure gradient. **Access:** API/data explorer/bulk CSV. **URL:** [direct table download](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_GAI_NB_Q&format=.csv).
- **Name / identifier:** Employment by sex and generative AI exposure (thousands), monthly — `EMP_TEMP_SEX_GAI_NB_M`. **Unit:** employed persons (thousands). **Frequency:** monthly. **Geography:** country reference areas. **Earliest observation:** 2011M01. **Latest:** 2026M09. **Years 2021–26 actually present:** 2021, 2022, 2023, 2024, 2025, 2026 (through September). **Classification:** sex and ILO GAI exposure gradient. **AI content:** derived. **Variables:** employment count; sex; exposure gradient. **Access:** API/data explorer/bulk CSV. **URL:** [direct table download](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_GAI_NB_M&format=.csv).
- **Name / identifier:** Employment by sex, age and generative AI exposure (thousands), annual — `EMP_TEMP_SEX_AGE_GAI_NB_A`. **Unit:** employed persons (thousands). **Frequency:** annual. **Geography:** country reference areas. **Earliest observation:** 1996. **Latest:** 2025. **Years 2021–26 actually present:** 2021, 2022, 2023, 2024, 2025. **Classification:** sex, age, ILO GAI gradient. **AI content:** derived. **Variables:** employment; sex; age groups (15+, 15–64, 15–24, 25+); exposure gradient. **Access:** API/data explorer/bulk CSV. **URL:** [direct table download](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_AGE_GAI_NB_A&format=.csv).
- **Name / identifier:** Employment by sex, age and generative AI exposure (thousands), quarterly — `EMP_TEMP_SEX_AGE_GAI_NB_Q`. **Unit:** employed persons (thousands). **Frequency:** quarterly. **Geography:** country reference areas. **Earliest observation:** 1996Q2. **Latest:** 2026Q3. **Years 2021–26 actually present:** 2021, 2022, 2023, 2024, 2025, 2026 (through Q3). **Classification:** sex, age, ILO GAI gradient. **AI content:** derived. **Variables:** employment; sex; age; exposure gradient. **Access:** API/data explorer/bulk CSV. **URL:** [direct table download](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_AGE_GAI_NB_Q&format=.csv).
- **Name / identifier:** Youth employment by sex, age and generative AI exposure (thousands), annual — `EMP_3EMP_SEX_AGE_GAI_NB_A`. **Unit:** employed persons (thousands). **Frequency:** annual. **Geography:** country reference areas. **Earliest observation:** 1996. **Latest:** 2025. **Years 2021–26 actually present:** 2021, 2022, 2023, 2024, 2025. **Classification:** sex, youth age bands (15–29 and component bands), ILO GAI gradient. **AI content:** derived. **Variables:** youth employment; sex; age; exposure gradient. **Access:** API/data explorer/bulk CSV. **URL:** [direct table download](https://rplumber.ilo.org/data/indicator?id=EMP_3EMP_SEX_AGE_GAI_NB_A&format=.csv).

The years above are the years with at least one actual record in the live API table, across countries; they do **not** imply complete country coverage in each year. ILOSTAT’s bulk catalogue gives dataset-level start/end and update dates, while individual source/observation flags and notes should be checked for country-specific breaks or provisional values. [6] [7]

## Labour-market outcome series to link to AI exposure

These are outcome/control series, not AI-specific datasets. The main occupational cross-tabs support employment, wage and working-time comparisons by occupation. There are many additional sex, age, sector, employment-status and work-arrangement cross-tabs in ILOSTAT; the families below are the core outcome records most directly useful for linking to exposure. They are not all a new AI survey.

### 10–12. Employment by occupation, observed national statistics

The ILOSTAT employment catalogue provides annual, quarterly and monthly occupational employment tables. The annual table `EMP_TEMP_SEX_OCU_NB_A` has observations from 1969 to 2025; the quarterly `EMP_TEMP_SEX_OCU_NB_Q` from 1992Q1 to 2026Q3; and monthly `EMP_TEMP_SEX_OCU_NB_M` from 2000M01 to 2026M10. The values are employment in thousands, cross-classified by sex and occupation. The ILO describes most employment statistics as following the 13th ICLS employment standard; a separate WORK collection follows the 19th ICLS 2013 standard and is not generally comparable. [5] [8]

- **Unit / geography:** employed persons (thousands); national/country reference areas.
- **Frequency / years 2021–26:** annual: 2021–2025; quarterly: 2021Q1–2026Q3; monthly: 2021M01–2026M10.
- **Classification / AI content:** occupation classification as supplied/mapped by national sources (ISCO version varies; usually ISCO-08 at current reporting, sometimes older/national classifications); sex; **none**.
- **Key variables:** employment count, sex, occupation, time, national source, observation status and classification/source notes.
- **Access:** API/data explorer/bulk CSV. Annual: [direct CSV](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_OCU_NB_A&format=.csv); quarterly: [direct CSV](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_OCU_NB_Q&format=.csv); monthly: [direct CSV](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_OCU_NB_M&format=.csv).
- **Short citation:** ILOSTAT, Employment by sex and occupation, annual/quarterly/monthly, current API catalogue. [5] [6]

### 13. Modelled employment by occupation (sensitivity series)

`EMP_2EMP_SEX_OCU_NB_A` is the annual ILO modelled estimate of employment by sex and occupation. It combines nationally reported data with econometric imputations and projections. This is an official ILO-derived/modelled series, not a purely observed survey series; the ILO warns that country estimates with limited source data have greater uncertainty. It has annual observations 1991–2025 and 2021–2025 in the analysis period. Use it as a harmonized coverage/robustness series, not a substitute for observed country survey data. [5] [10]

- **Unit / frequency / geography:** employed persons (thousands); annual; country plus regional/global estimates where available.
- **Earliest/latest / years 2021–26:** 1991 / 2025 / 2021, 2022, 2023, 2024, 2025.
- **Classification / AI content:** sex and occupation (ISCO/national mappings); **none** (no AI variable in this series).
- **Key variables:** modelled employment count; sex; occupation; reference area; year; national-observation/imputation flags or notes.
- **Access:** API/data explorer/bulk CSV; [direct table CSV](https://rplumber.ilo.org/data/indicator?id=EMP_2EMP_SEX_OCU_NB_A&format=.csv).
- **Short citation:** ILOSTAT, ILO Modelled Estimates (ILOEST), employment by sex and occupation. [10]

### 14–16. Occupational earnings (pay outcome)

The occupational earnings indicator provides average hourly gross earnings by sex and occupation, in local currency. Its annual table `EAR_EHRA_SEX_OCU_NB_A` spans 1969–2025; quarterly `EAR_EHRA_SEX_OCU_NB_Q` spans 1995Q2–2026Q3; and monthly `EAR_EHRA_SEX_OCU_NB_M` spans 2001M07–2026M09 in the live ILOSTAT API. Wage concepts and conversion/harmonization methods vary by source; ILOSTAT metadata identify conversions and currency versions. For interpreting observed pay, prefer hourly earnings where possible and inspect country-specific notes. [5] [11]

- **Unit / frequency / geography:** average hourly gross earnings of employees (local currency); annual, quarterly or monthly; country reference areas.
- **Earliest/latest / years 2021–26:** annual 1969 / 2025 / 2021–2025; quarterly 1995Q2 / 2026Q3 / 2021Q1–2026Q3; monthly 2001M07 / 2026M09 / 2021M01–2026M09.
- **Classification / AI content:** occupation (national/ISCO-linked code) and sex; **none**.
- **Key variables:** average hourly earnings; sex; occupation; period; local currency unit; source, observation flags and harmonization notes.
- **Access:** API/data explorer/bulk CSV. Annual: [CSV](https://rplumber.ilo.org/data/indicator?id=EAR_EHRA_SEX_OCU_NB_A&format=.csv); quarterly: [CSV](https://rplumber.ilo.org/data/indicator?id=EAR_EHRA_SEX_OCU_NB_Q&format=.csv); monthly: [CSV](https://rplumber.ilo.org/data/indicator?id=EAR_EHRA_SEX_OCU_NB_M&format=.csv).
- **Short citation:** ILOSTAT, Wages and Working Time Statistics (COND), average hourly earnings by sex and occupation. [11]

### 17. Unemployment rate (labour-demand/adjustment context)

The standard unemployment-rate table `UNE_DEAP_SEX_AGE_RT_A` gives annual unemployment rates by sex and age. Live catalogue/API observations run from 1947 to 2027; the 2026–27 extension is future regional/global modelled projection data rather than country-level actual observations. Thus the 2021–2026 years present in the complete file are `2021, 2022, 2023, 2024, 2025, 2026`, but 2026 should not be read as a full set of national observed survey outcomes. The annual table is not a direct measure of separations or layoffs. [6] [8] [10]

- **Unit / frequency / geography:** unemployment rate (%); annual; national observations and ILO regional/global aggregates.
- **Earliest/latest / window:** 1947 / 2027 (last period is projected); years 2021–2026 as above.
- **Classification / AI content:** sex and age; **none**.
- **Key variables:** unemployment rate; sex; age group; reference area; year; source/status/notes.
- **Access:** API/data explorer/bulk CSV; [direct table CSV](https://rplumber.ilo.org/data/indicator?id=UNE_DEAP_SEX_AGE_RT_A&format=.csv).
- **Short citation:** ILOSTAT, unemployment rate by sex and age. [8] [10]

### 18. Weekly hours actually worked by occupation (hours/intensity outcome)

`HOW_XEES_SEX_OCU_NB_A` reports mean weekly hours actually worked per employee by sex and occupation. It is a useful work-intensity/quality outcome, not an annual hours measure. The ILO explicitly notes that ILOSTAT has weekly-hours indicators but not annual hours worked. The annual series starts in 1991 and ends in 2025 in the live catalogue. [5] [11]

- **Unit / frequency / geography:** mean weekly hours per employee; annual; country reference areas.
- **Earliest/latest / years 2021–26:** 1991 / 2025 / 2021, 2022, 2023, 2024, 2025.
- **Classification / AI content:** sex and occupation; occupation classifications vary by national source; **none**.
- **Key variables:** mean weekly hours actually worked; sex; occupation; period; source notes.
- **Access:** API/data explorer/bulk CSV; [direct table CSV](https://rplumber.ilo.org/data/indicator?id=HOW_XEES_SEX_OCU_NB_A&format=.csv).
- **Short citation:** ILOSTAT, average weekly hours actually worked per employee by sex and occupation. [5] [11]

### 19. Educational mismatch (skills/qualification proxy)

`EMP_TEMP_SEX_SKN_EDU_NB_A` reports employment by sex and educational mismatch under the normative approach, crossed by educational attainment. The live data run from 2001 to 2026, including each year 2021–2026. Normative mismatch compares a worker’s education with the education requirements associated with the ISCO occupational group; ILOSTAT also publishes statistical mismatch variants. These are **qualification/education proxies**, not direct measures of workers’ skills, tasks, or AI skills. ILOSTAT explicitly says it does not publish data on skill mismatch in the sense of directly comparing skills possessed with skills required. [5] [12]

- **Unit / frequency / geography:** employed persons (thousands); annual; country reference areas.
- **Earliest/latest / years 2021–26:** 2001 / 2026 / 2021, 2022, 2023, 2024, 2025, 2026.
- **Classification / AI content:** mismatch category using ISCO-08 educational requirements/ISCO occupation and ISCED education; **none**.
- **Key variables:** employment; sex; matched/overeducated/undereducated status; education level; occupation-based normative benchmark; year.
- **Access:** API/data explorer/bulk CSV; [direct table CSV](https://rplumber.ilo.org/data/indicator?id=EMP_TEMP_SEX_SKN_EDU_NB_A&format=.csv).
- **Short citation:** ILOSTAT, Education and Mismatch Indicators (EMI), employment by sex, normative educational mismatch and education. [12]

## Coverage gaps, access and interpretation

**No direct ILOSTAT AI adoption panel.** ILOSTAT’s normal employment, wage, hours and unemployment series do not ask whether a worker or firm uses AI. The explicit AI-use questions located in ILO research are in the one-off 2025 WP 140 Polish worker survey, with fieldwork date unverified. The ILOSTAT AI-labelled employment series crosswalk historical employment to a derived occupational exposure gradient. This can support exposure-outcome analyses but cannot establish adoption, treatment timing, firm investment, causal displacement, or effects on hiring.

**Vacancies and separations.** ILOSTAT’s user guide explicitly says it does not include layoffs or job turnover and directs users to unemployment as a different indicator. No vacancy series was located in the official ILOSTAT catalogue for this source review. Do not treat unemployment as vacancies, separations or turnover. [13]

**Occupation, task and skills limits.** Standard public occupational employment is generally less detailed than the 4-digit occupations and task detail used in the exposure papers. WP 96 reports ILO-held LFS/microdata occupational counts at 3/4 digits for subsets of countries, but these microdata are not open to researchers as a public ILO microdata download. WP 140’s task score resource gives task-level capability estimates; it does not provide actual task time shares or realised task changes. EMI provides education mismatch, not direct skill mismatch; ILOSTAT’s own method page says skill-mismatch data are not in its database. [2] [4] [9] [12]

**Microdata conditions.** Public ILOSTAT tables, bulk CSVs and APIs can be downloaded without a special researcher microdata application. Underlying anonymized national survey microdata are collected under national terms; where not public, the ILO accesses them through agreements/MOUs with statistical offices, and the microdata are stored securely and available only to authorized ILO staff. The ILO says its rights to use such constituent/partner microdata are not transferable to third parties. Therefore no general researcher right to obtain the harmonized ILO source microdata is indicated. [9] [14]

**Breaks and classification changes.** Employment series mostly follow 13th ICLS standards, while the WORK database separately follows the 19th ICLS (2013) standards; ILO warns these are generally not comparable. The 2025 classification version also differs materially from 2023: the earlier index uses automation/augmentation and a “big unknown” category; the refined index uses four gradients plus minimal/no exposure categories. Occupational assignments vary by national classification and ISCO version, and series may have observation flags/notes for breaks. Inspect each downloaded table’s `obs_status`, `note_classif`, `note_indicator` and `note_source`; do not assume a country’s ISCO-88/ISCO-08 bridge is an exact time-consistent crosswalk. [2] [4] [8] [15]

**Availability and completeness.** A year listed above means at least one record exists for that year in the live global table; it does not mean every country, sex or occupation has an observation. Short-term series end at their actual last period, rather than implying a full year: current AI-exposure quarterly coverage ends 2026Q3, monthly ends 2026M09; occupational employment quarterly ends 2026Q3 and monthly 2026M10; occupational hourly earnings quarterly ends 2026Q3 and monthly 2026M09. Latest AI-exposure annual series end 2025. Catalogue coverage is revised as the source updates. [6] [7]

## References

[1]: https://www.ilo.org/publications/generative-ai-and-jobs-global-analysis-potential-effects-job-quantity-and "ILO Working Paper 96 publication page"
[2]: https://webapps.ilo.org/static/english/intserv/working-papers/wp096/index.html "Generative AI and Jobs: A global analysis of potential effects on job quantity and quality"
[3]: https://www.ilo.org/publications/generative-ai-and-jobs-refined-global-index-occupational-exposure "ILO Working Paper 140 publication page"
[4]: https://webapps.ilo.org/static/english/intserv/working-papers/wp140/index.html "Generative AI and Jobs: A Refined Global Index of Occupational Exposure"
[5]: https://ilostat.ilo.org/data/ "ILOSTAT data catalogue"
[6]: https://rplumber.ilo.org/ "ILOSTAT API documentation and live data service"
[7]: https://ilostat.ilo.org/data/bulk/ "ILOSTAT bulk download facility"
[8]: https://ilostat.ilo.org/databases/lfs/description/ "Labour Force Statistics database description"
[9]: https://ilostat.ilo.org/about/data-collection-and-production/ "ILOSTAT data collection and production"
[10]: https://ilostat.ilo.org/databases/iloest/description/ "ILO Modelled Estimates database description"
[11]: https://ilostat.ilo.org/databases/cond/description/ "Wages and Working Time Statistics database description"
[12]: https://ilostat.ilo.org/databases/emi/description/ "Education and Mismatch Indicators database description"
[13]: https://ilostat.ilo.org/about/get-started/ "ILOSTAT data access and database guide"
[14]: https://www.ilo.org/rights-and-permissions "ILO rights and permissions and data licence"
[15]: https://ilostat.ilo.org/methods/concepts-and-definitions/classification-occupation/ "International Standard Classification of Occupations"
