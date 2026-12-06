# Eurofound European Working Conditions Survey (EWCS): AI and employment source map

**Coverage as of 6 December 2026.** Eurofound’s EWCS is a repeated cross-sectional survey of people in employment, not a labour-force or establishment survey. For the requested period, it provides a 2021 telephone wave, EWCS 2024 face-to-face wave, public country-filterable data explorers, and an integrated 1990/91–2024 trend file. It is useful for worker-level differences in technology exposure, job quality, skills/tasks, earnings and perceived job security. It does not measure vacancies or employment/unemployment rates for the population. [1] [2] [3] [4] [5] [6]

## AI and technology measurement

The earliest confirmed explicit AI item is in the **2024 questionnaire**. Q53 asks how often respondents use equipment at work; new item Q53F, `tech_genAI`, asks about “Artificial Intelligence that simplifies complex mental tasks or makes recommendations on how you should be working?” and names ChatGPT, LLAMA, DALL-E, Midjourney and Jasper as examples. This is a direct self-reported use measure, not a measure of employer adoption or objective AI exposure. Q53C also asks about collaborative robots, but it is a technology-use item rather than AI-specific. [3] [7]

The 2024 questionnaire adds Q55 (`tech_impact`): the extent to which technology has affected work in the last three years, excluding minor or regular updates. Its child items ask whether technology removed tasks, created tasks or enabled more interaction with colleagues. The stem says “technology,” not “AI”; these are technology-impact proxies and should not be represented as effects of AI alone. The questionnaire also asks Q56 whether a computer programme allocates tasks, determines when a respondent works or monitors performance, and Q57 whether there is a procedure to challenge a computer-programme decision. These capture algorithmic/computerised management practices, but do not identify the system as AI. The public Eurofound summary attributes its “AI and other digital technologies” task-change headline to this broader context; the instrument’s Q55 wording remains technology-generic. [3] [7] [8]

The 2021 EWCTS questionnaire contains no explicit AI question. Its technology-related measures include work with a computer, laptop, tablet or smartphone (Q30J) and, in a thematic module, the extent to which a “computerised system” influences work (QN14C). These are ICT/computerisation proxies, not AI-use or AI-adoption measures. The 2021 survey page lists ICT use among topics. [2] [9]

Thus, **AI-specific time series begin only in 2024**. The integrated trend file is built for harmonised comparisons and does not carry the 2024-specific generative-AI question; its computer-use and task/skills variables are older, broader proxies. No Eurofound EWCS AI occupational-exposure index or firm-level adoption series was identified in the official EWCS data products reviewed. Exposure scores created by external researchers from occupation/task mappings should be labelled derived/modelled, not observed EWCS statistics. [6] [7]

## Dataset and table inventory

### 1. European Working Conditions Telephone Survey (EWCTS), 2021 — microdata

The UK Data Service holds Eurofound study 9026, a safeguarded respondent-level file with 71,758 cases. Fieldwork was 8 March–18 November 2021, in 36 countries: the EU27, United Kingdom, Norway, Switzerland and six Western Balkan countries. The respondent is a person aged 16 or older in employment; this is not a representative sample of the unemployed or all working-age residents. Survey mode was CATI. The file has occupation, sector and regional coding including ISCO-08, NACE Rev. 2 and NUTS; UKDS notes that the 2024 edition of the file revised NUTS codes and some NACE labels. [2] [4] [9]

Relevant variables include employment/self-employment and contract status, work hours, job characteristics and tasks, ICT use, skills match, training, work organisation, job quality demands/resources, work–life balance, earnings predictability, ability to make ends meet, and perceived risk of job loss. Q30J computer work and QN14C computerised-system influence are technology proxies only. The 2021 questionnaire was shortened and partly modularised for telephone interviewing; each person answered the core plus a randomized subset of modules. EWCTS is a once-off extraordinary edition and Eurofound/UKDS caution that the CATI mode change limits comparison with prior face-to-face EWCS waves. [2] [4] [9]

**Access:** safeguarded UK Data Service microdata. A registered UKDS account and the End User Licence Agreement are required; commercial use requires permission from the data owner or nominee. The public Eurofound EWCTS 2021 explorer provides country/question filters and aggregate views, but is not the respondent-level microdata download. No API was identified. [2] [4] [9]

**Citation:** Eurofound (2026), *European Working Conditions Telephone Survey, 2021*, UK Data Service study 9026, DOI 10.5255/UKDA-SN-9026-3. [4]

### 2. European Working Conditions Survey (EWCS), 2024 — cross-sectional microdata

UK Data Service study 9511 is the face-to-face EWCS 2024 file, with 36,644 cases. It covers 35 countries: the EU27, Norway, Switzerland and Albania, Bosnia and Herzegovina, Kosovo, Montenegro, North Macedonia and Serbia. The target population was resident people aged 16–74 in employment. Eurofound says fieldwork ran February–November 2024; the UKDS catalogue gives February–December 2024, so use the survey year rather than a single exact end date when recording fieldwork. Occupations are coded to ISCO-08 at four digits and economic activity to NACE Rev. 2 at three digits. Work-related income was coded and harmonised, including euro and purchasing-power-adjusted forms. [3] [5] [10]

This is the key direct AI microdata source. In addition to Q53F, useful named technology variables include `computer`, `tech_wearables`, `tech_cobots`, `tech_coopplatforms`, `tech_remotemeetings`, `tech_genAI`, `tech_impact`, `techimpact_a` (tasks removed), `techimpact_b` (tasks created), `techimpact_d` (colleague interaction), `tech_task_alloc`, `tech_hours`, `tech_monitor_perf`, and `aut_procedure_decision`. Main labour/job outcomes include current employment and employee/self-employed status, occupation/sector, contract, work-related income, usual hours, skills and discretion, learning/training, work intensity, job prospects/security, job quality and well-being. Eurofound’s seven job-quality dimensions and indices are derived indicators built from survey responses, not independent administrative series. The file supports employed-worker analysis; it does not yield vacancies or population employment/unemployment rates. [3] [5] [7] [8] [10]

**Access:** safeguarded UK Data Service microdata (study 9511); registration and EULA required, and commercial use requires owner approval. UKDS lists the 2024 file in downloadable statistical formats and added Job Quality Index variables in its September 2026 update. A separate public Eurofound dashboard allows filtered questions, country comparisons, and data download. No API was identified. [3] [5] [10]

**Citation:** Eurofound (2026), *European Working Conditions Survey, 2024*, UK Data Service study 9511, DOI 10.5255/UKDA-SN-9511-2. [5]

### 3. European Working Conditions Survey Integrated Data File, 1991–2024 — harmonised trend microdata

UK Data Service study 7363 contains a harmonised trend dataset with 215,545 cases and 240 variables in SPSS, Stata and TAB formats. The current release includes the 2024 face-to-face wave and supports comparisons on a subset of harmonised employment, earnings, job quality, working time, skills/tasks, occupation, sector and worker-characteristic variables. The catalogue title starts at 1991, while Eurofound states that the survey launched in 1990 and the catalogue’s country/wave metadata include 1990/91 (Germany fieldwork begins in October 1990). For the field `earliest_year`, record 1990 as the first collection year, but preserve the dataset’s published title “1991–2024.” The catalogue includes standardised ISCO-08 and NACE Rev. 2 fields. [1] [6]

For 2021–2026, the integrated file’s verified observation year is **2024**; do not presume that the standalone 2021 telephone survey is included in this face-to-face trend file. The standalone 2021 CATI study is catalogued separately and Eurofound warns that its mode change restricts trend comparisons. The integrated trend file does not include the 2024-only `tech_genAI` item, so its AI content is **proxy only**, not an AI-use series. Variables such as `computer`, job tasks, skills, earnings, employment status and job security are useful harmonised outcomes, subject to questionnaire changes and harmonisation decisions. The dataset includes derived harmonised and breakdown variables (for example, harmonised hours, age groups, sector/occupation groupings and weights); use documentation rather than treating all constructed variables as raw observations. [2] [6] [10]

**Access:** safeguarded UK Data Service access under registration and EULA; commercial use requires permission. The file is available in SPSS, Stata and TAB formats. No API was identified. [6]

**Citation:** Eurofound (2026), *European Working Conditions Survey Integrated Data File, 1991–2024*, UK Data Service study 7363, DOI 10.5255/UKDA-SN-7363-10. [6]

### 4. EWCS 2024 Data Explorer — public aggregate question tables/charts

Eurofound’s public EWCS 2024 data explorer is a question-level table/chart interface over the 2024 worker survey. It can filter by country, sector, occupation, gender, employment status and age and compare results with country or EU averages. The dashboard exposes all-question data and supports data download. Its unit is an aggregate of worker responses by selected country/subgroup, not firms or vacancy/job postings. Technology items from Q53–Q57 and job quality/outcome questions are discoverable through the explorer. This is a public dissemination product rather than a separate survey wave or microdata file. [3] [11]

**Access:** public table/chart explorer and data download; no API was identified. For microdata, use UKDS study 9511 under safeguarded access. [3] [5] [11]

**Citation:** Eurofound, *EWCS 2024 Data Explorer*. [11]

### 5. EWCTS 2021 Data Explorer — public aggregate question tables/charts

Eurofound’s 2021 explorer presents answers to more than 100 questions in 11 categories and permits country comparisons and filters by gender, age, employment status, occupation and sector. This allows access to aggregate results on computer use, computerised-system influence and job quality, but no AI-specific indicator. It is not equivalent to the downloadable safeguarded respondent data. [2] [9]

**Access:** public interactive explorer; microdata separately through UKDS study 9026. No API was identified. [2] [4] [9]

**Citation:** Eurofound, *European Working Conditions Telephone Survey 2021* data visualisation. [9]

### 6. EWCS 2024 follow-up surveys — two online follow-up waves (2025 and 2026)

Eurofound reports two online follow-up waves in November 2025 and February 2026, covering all EU Member States and inviting EWCS 2024 respondents who had agreed to follow-up research. Topics include employment and career paths, job quality/working conditions, quality of life/housing and workplace environmental practices. The public page states that only anonymised statistics will be published. Because the follow-up questionnaires and respondent microdata were not identified in the official data catalogue, there is no verified public microdata access, exact variable inventory, occupation/industry classification, or AI-specific item. Mark AI content and first AI year **unverified**, rather than assuming that the 2024 AI item was repeated. [12]

**Access:** publicly described fieldwork and data-protection notice; no researcher microdata or API verified. The public page promises anonymised statistics only. [12]

**Citation:** Eurofound, *European Working Conditions Survey 2024 follow-up surveys*. [12]

## Labour-market measurement limits and comparability

EWCS samples people who are already in employment (2021: age 16+; 2024: age 16–74). It can compare characteristics of employed workers and self-employed people, but cannot estimate overall employment rates, unemployment, vacancies, employer hiring demand or job creation at the establishment level. It contains worker-reported earnings/income, not a complete wage register or a consistent hourly-wage series. Employment security, perceived likelihood of losing a job, career prospects, work satisfaction, intentions to quit where reported, tenure, and work hours are relevant outcomes or proxies; they are not realized separations or linked worker-employer spells. Skills, task content, training and autonomy/discretion are measured at the worker/job level. [2] [3] [4] [5] [6]

The 2021 shift to telephone interviewing and a shorter, partly modularized instrument means 2021-to-2024 differences require careful item-by-item checks. In 2024, wording and item coverage changed substantially for digital equipment; AI, collaborative robots and algorithmic-management items are new. The 2024 broad technology-impact item has a three-year recall period, which can include exposures before the interview year and does not isolate AI. The trend file harmonises selected common items but necessarily omits novel AI items. 2024 occupation and sector coding are ISCO-08 and NACE Rev. 2; country composition also varies between waves. [2] [3] [6] [7] [10]

Eurofound’s 2024 online questionnaire experiment was mentioned in UKDS study 9511 as data expected in late 2026, but no separate official catalogue record or released microdata product was verified in the materials located by 6 December 2026. Treat its availability as **unverified**, not as a confirmed accessible dataset. Likewise, the follow-up questionnaires are not available in the reviewed catalogues, so AI wording in those waves is unverified. [5] [12]

## Licence and use

The UK Data Service records identify Eurofound as creator and copyright holder and classify the 2021, 2024 and integrated microdata as safeguarded. Access is for registered UKDS users subject to the End User Licence Agreement; commercial use requires approval from Eurofound or its nominee. Eurofound’s explorers are publicly viewable. The licence and data-access conditions should be checked on the live UKDS records before redistribution or commercial use. [4] [5] [6]

## References

[1]: https://www.eurofound.europa.eu/en/surveys-and-data/surveys/european-working-conditions-survey/ "European Working Conditions Surveys overview"
[2]: https://www.eurofound.europa.eu/en/surveys-and-data/surveys/european-working-conditions-survey/ewcts-2021/ "European Working Conditions Telephone Survey 2021"
[3]: https://www.eurofound.europa.eu/en/surveys-and-data/surveys/european-working-conditions-survey/ewcs-2024/ "European Working Conditions Survey 2024"
[4]: https://datacatalogue.ukdataservice.ac.uk/studies/study/9026 "European Working Conditions Telephone Survey 2021 UK Data Service study 9026"
[5]: https://datacatalogue.ukdataservice.ac.uk/studies/study/9511 "European Working Conditions Survey 2024 UK Data Service study 9511"
[6]: https://datacatalogue.ukdataservice.ac.uk/studies/study/7363 "European Working Conditions Survey Integrated Data File 1991–2024 UK Data Service study 7363"
[7]: https://www.eurofound.europa.eu/en/surveys-and-data/surveys/european-working-conditions-survey/ewcs-2024/ "EWCS 2024 English questionnaire and survey details"
[8]: https://www.eurofound.europa.eu/en/publications/all/european-working-conditions-survey-2024-overview-report "European Working Conditions Survey 2024 overview report"
[9]: https://www.eurofound.europa.eu/en/surveys-and-data/data-catalogue/european-working-conditions-telephone-survey-2021 "European Working Conditions Telephone Survey 2021 data catalogue and explorer"
[10]: https://www.eurofound.europa.eu/en/publications/all/european-working-conditions-survey-2024-coding-report "European Working Conditions Survey 2024 coding report"
[11]: https://www.eurofound.europa.eu/en/surveys-and-data/surveys/european-working-conditions-survey/ewcs-2024/dashboard "EWCS 2024 Data Explorer"
[12]: https://www.eurofound.europa.eu/en/surveys-and-data/surveys/ewcs-2024-follow-up-surveys "European Working Conditions Survey 2024 follow-up surveys"
