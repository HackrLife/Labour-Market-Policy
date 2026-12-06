# Census Bureau BTOS: AI and employment source map

**Cutoff: 6 December 2026.** The Business Trends and Outlook Survey (BTOS) is a Census Bureau firm survey, not a worker survey. It provides biweekly, weighted proportions of employer businesses reporting categorical changes and expectations. It does not provide person-level outcomes, employment counts, wages, occupations, vacancies, or separations. The AI measures are direct survey responses about business use and reported impacts; they are not modeled AI-exposure scores. [1] [2] [3]

## Dataset inventory

### BTOS Version 1 legacy core tables — labor-market outcomes

**Short citation:** U.S. Census Bureau, *Business Trends and Outlook Survey Version 1 data tables* (2022–2023). [2] [3]

- **Description and unit:** Legacy national, state, industry, MSA, employment-size and related tables of firm-reported operating conditions. Relevant labor items include recent change in paid employees and paid employee hours, hiring difficulties, and expectations for employees, hours and hiring difficulties. These are categorical business responses, not worker counts or headcount levels. This initial survey vintage represents single-location employer businesses.
- **Frequency and geography:** Biweekly collection and estimates; United States, DC and Puerto Rico, with available national, state, sector/subsector, employment-size and MSA tabulations. The precise set of legacy breakdown tables is catalogued on the download page.
- **Dates:** First observations are dated July 18, 2022; V1 tables end September 10, 2023. Thus earliest year 2022, latest year 2023, and years in the analysis window are 2022 and 2023. No AI content was collected in this labor-series vintage.
- **Classification:** NAICS sectors/subsectors, geography, and employment-size bands; no SOC or ISCO occupation coding.
- **Access:** Public XLSX tables in the official historical-download catalogue. Public tables are aggregates; they are not record-level business data. The Census API also exposes BTOS biweekly periods and question answers, but the downloadable historical tables are the clearest entry point for V1 products. [3] [5]
- **Comparability:** The Bureau cautions that V1 and V2 should not be compared mechanically. Beginning with V2 in September 2023, the sample expanded from single-location to all employer businesses, and survey content/index construction changed. [3] [4]

### BTOS current core labor-market outcome series — employment, hours and hiring

**Short citation:** U.S. Census Bureau, *BTOS Core Questions* tables and API, current sample vintage (2023–2026). [2] [3] [5]

- **Description and unit:** Subset of the current core questionnaire covering whether the responding business's number of paid employees and total paid-employee hours increased, decreased or stayed the same over the prior two weeks, plus six-month expectations for those measures. Earlier questionnaire vintages also ask whether the business experienced hiring difficulties and whether it expects such difficulties. Hiring difficulties are a proxy for recruitment frictions, not vacancy counts. Current and future employee responses are directional categories, not actual employment levels or forecasts of numeric headcount.
- **Frequency and geography:** Biweekly estimates. Current tables are national, by sector, subsector, employment-size class, sector-by-size, state, and top 25 MSAs. The API supports periods and strata; the unit response rate (URR) table is a response-quality diagnostic, not a labor outcome. [3] [5]
- **Dates:** Current-table date range is September 11, 2023–November 29, 2026. Earliest year 2023; latest year 2026; analysis-window years 2023, 2024, 2025 and 2026. Core series began with the V2 sample and continues in the current releases. The 2025 federal funding lapse caused no collection for three biweekly periods, October 6–November 16, 2025; those periods remain structural gaps rather than imputed observations. [2] [3]
- **Classification:** 2022 NAICS sectors/subsectors and geography; employment-size classes are business size bands. No occupation or worker-skill classification.
- **AI content:** None in this logical labor-outcome subset. In practice, employment variables are distributed in the same current core workbooks/API as AI-use questions, which do have explicit AI content (next record).
- **Access:** Biweekly XLSX downloads and an unauthenticated Census API; no authentication is required for the API, though rate limits may apply. Confidential microdata are available only at an FSRDC for researchers with an approved project. [3] [5] [6]

### BTOS core AI-use questions — original and revised time series

**Short citation:** U.S. Census Bureau, *BTOS AI Core Questions (Original)* and current *Core Questions* tables/API; *BTOS AI Core Question Updates*. [3] [5] [7]

- **Description and unit:** Repeated firm-level questions about current AI use and intended use in the next six months. The original questions asked if the business used AI “in producing goods or services” in the past two weeks and if it expected to use AI there in the next six months. They included examples such as machine learning, natural-language processing, virtual agents and voice recognition. The wording was broadened to “in any of its business functions” beginning with the November 17, 2025 collection. The Census Bureau reports a level shift and maintains a new series, while preserving the “producing goods or services” series in a separate historical table. [1] [7]
- **Evolution through 2026:** AI observations first appear for the September 11, 2023 collection period; the Bureau says it began publishing the two core questions on October 26, 2023. The broader wording began November 17, 2025, with a new series beginning in data released December 4, 2025. Beginning October 19, 2026, the current questionnaire refers to “Super Intelligence (SI), formerly Artificial Intelligence (AI),” revises examples and definition, and retains current/future business-function use questions. Read this nomenclature/definition change as an additional instrument break, not proof of a sudden change in technology adoption. [1] [6] [7] [8]
- **Frequency and geography:** Biweekly and tabulated with core outputs—national, state, sector/subsector, size class and top MSAs. The published statistic is a weighted share of responding businesses in a response category, not the share of workers exposed to AI.
- **Dates:** Earliest year 2023; first AI year 2023; latest published observation available by the cutoff is November 29, 2026. Years available 2023–2026. The original-wording download covers September 11, 2023–October 5, 2025; current core tables cover September 11, 2023–November 29, 2026, with a break between the old and new question wording. [3] [7]
- **Classification:** NAICS for business industry, plus geography and business employment-size bands; no SOC/ISCO. This is an adoption measure, not an AI exposure index.
- **Access:** Current and historical XLSX core tables, interactive visualizations and unauthenticated API. API endpoints include period lists, question catalogues, question/answer metadata, period data and stratified period data. [3] [4] [5]

### BTOS AI Supplement, 2023–2024

**Short citation:** U.S. Census Bureau, *BTOS AI Supplement* (collection December 4, 2023–February 25, 2024; released March 28, 2024), supplement questionnaire. [9] [10]

- **Description and unit:** One pooled supplement round giving detail beyond the two core adoption questions. It asks about AI use across business functions; uses such as performing an employee task, augmenting an employee task, or creating a new task; the number of employee tasks replaced; AI's effect on total employment; employees' generative-AI use and task categories; changes made to implement AI (including staff training/hiring); planned use by function; and barriers to planned adoption. The Bureau describes 13 additional questions beyond the two core AI questions. Questions cover the last six months and the next six months; results were pooled across six panels rather than published as a biweekly time series. [1] [9] [10]
- **Frequency and geography:** One pooled survey snapshot using the full sample across six biweekly panels. It is not a recurring annual panel estimate. Supplement products should be treated as combined weighted estimates, not as firm-level matched responses available publicly.
- **Dates:** First observation/data-collection year 2023; AI content collected 2023–2024; latest year 2024. Years available 2023, 2024.
- **Classification:** Business functions and task-response categories, tabulated in BTOS business industry/geography strata; no occupation code, SOC or ISCO. “Tasks” are not occupations.
- **Access:** Historical XLSX supplement workbook listed under AI Supplement 2023–2024 in the BTOS downloads catalogue. Public estimates only; confidential microdata require an approved FSRDC project. [3] [6] [9]

### BTOS AI Supplement, 2025–2026

**Short citation:** U.S. Census Bureau, *AI Supplement Table 2026* and *BTOS Core and AI Content* questionnaire; collection November 17, 2025–February 8, 2026; published April 23, 2026. [2] [11] [12]

- **Description and unit:** Pooled supplement asking about firm AI adoption and business functions, employee task performance/augmentation/new tasks, task counts replaced, use of generative AI by employees and types of work-related tasks, staffing effects, and implementation choices. The questionnaire explicitly separates firm adoption from employees' use on work tasks. The Census Bureau's methodology says all six biweekly panels were pooled after panel-level nonresponse adjustment. The workbook is the released summary estimate product; the Census page also lists a supplement URR workbook. [2] [11] [12]
- **Frequency and geography:** One pooled snapshot across the six panels (12 weeks), not a recurring biweekly measure. Tabulations use BTOS firm/geography/industry framework where released.
- **Dates:** Collection November 17, 2025–February 8, 2026; first/earliest year 2025; latest year 2026. Years available 2025, 2026.
- **Classification:** Business function and task response categories; BTOS tabulation strata based on NAICS, location and employment size. No occupations or SOC/ISCO codes.
- **Access:** Direct XLSX workbook, *AI Supplement Table 2026*, and AI26 URR, linked from the historical BTOS download catalogue; questionnaire PDF is available directly. Restricted business microdata require an approved FSRDC project. [3] [6] [11] [12]

### BTOS SI Supplement, 2026–2027 — in field, no released estimates by cutoff

**Short citation:** U.S. Census Bureau, *BTOS Content V5 Core and SI Instrument—Cycle 2*, fielded October 19, 2026–January 17, 2027; BTOS About page. [1] [13]

- **Description and unit:** Fourth detailed AI/SI supplement. It repeats questions about business-function use, employee task automation/augmentation/new tasks, task counts, generative-SI-assisted employee tasks and implementation changes, and adds/retains direct questions on SI's reported effects on total headcount and new employees hired in the prior six months. The questionnaire is a source for instrument content only; no published supplement estimates were available as of December 6, 2026. [1] [13]
- **Frequency and geography:** Planned pooled supplement, following BTOS supplement practice; fieldwork runs October 19, 2026–January 17, 2027. No published geography table yet as of the cutoff.
- **Dates:** Collection started in 2026. Latest available year: not yet available as a published data year by December 6, 2026. Analysis-window availability: no published estimates; 2026 fieldwork only.
- **Classification:** Business-function and work-task response categories with the BTOS NAICS/geographic framework; no SOC/ISCO occupation coding.
- **Access:** Official questionnaire PDF; future output is not yet in the published download catalogue. Census says the planned supplement is intended for October 2026–January 2027. Do not report questionnaire answers as estimates. [1] [3] [13]

### BTOS Work From Home Supplement, 2024–2025 — contextual work-arrangement series

**Short citation:** U.S. Census Bureau, *WFH Supplement* and *WFH Questions 27–29* workbooks; questionnaire and BTOS methodology. [2] [3] [14]

- **Description and unit:** Separate supplement about the share and frequency of employees working from home, employer policies, challenges and effects on the business. It is useful as a workplace-arrangement covariate when interpreting AI/job relationships, but it does not measure AI adoption, wages, occupations or worker-level outcomes. [1] [2]
- **Frequency and geography:** One pooled supplement across six panels, November 4, 2024–January 26, 2025; not a continuous time series. Public products include combined WFH estimates and a separate workbook for percentage-intensity questions.
- **Dates:** Earliest/only observation years 2024 and 2025; latest year 2025. Years available 2024, 2025.
- **Classification:** Business responses and percentage ranges; BTOS industry/geography categories, without occupation codes.
- **Access:** Two XLSX workbooks in the historical download catalogue; questionnaire PDF and methods notes are also posted. Microdata remain restricted. [2] [3] [14]

## What BTOS can and cannot measure for an AI-and-employment study

The strongest direct labor outcomes are directional firm reports of changes in paid employees and employee hours, and (in certain questionnaire vintages) hiring difficulties. The AI supplements add firms' own retrospective reports of AI's effect on employment/headcount and hiring, and task-level questions about whether AI replaced, complemented or introduced work tasks. These are useful establishment/business-level measures, but they do not observe individual workers or independently measure net job creation. An answer that AI “decreased” employment is a business respondent's retrospective assessment, not a causal estimate.

No BTOS item identified in the questionnaires or core outputs measures pay or wages, actual job vacancies/openings, separations/layoffs/turnover, occupations, credential requirements, or numeric staffing levels. Hiring difficulties are not vacancies. The task response lists are descriptive categories, not SOC-coded tasks or occupation exposure. The survey therefore cannot by itself yield occupational AI exposure or worker-level displacement rates.

Published BTOS percentages and indexes are official survey estimates. BTOS percentage estimates use nonresponse-adjusted weights; indexes are weighted composites of categorical response estimates. They are not raw microdata. The official AI-use share is a weighted response statistic, not a modeled exposure measure. No model-based/occupation-level AI exposure index was found in the BTOS data catalog. [2] [4]

## Coverage, sample and breaks

BTOS began collecting on July 18, 2022, succeeding the Small Business Pulse Survey. It is a voluntary survey targeting nonfarm employer businesses in the United States, DC and Puerto Rico, subject to specified industry exclusions. About 1.2 million businesses are selected annually and distributed across six biweekly panels of roughly 200,000 cases. A business is generally contacted once every 12 weeks for about a year. Collection is biweekly and most core questions refer to the prior two weeks, with a six-month outlook. [1] [2] [15]

The main coverage break is September 11, 2023. In sample year 1 (July 18, 2022–September 10, 2023), estimates represent single-location employer businesses. From September 11, 2023, BTOS includes all single- and multi-location employer businesses. Multi-location firms spanning states, MSAs or NAICS sectors can be coded as unclassified (“XX”) and excluded from some detailed totals. The Bureau warns that V1-to-V2 comparisons can be affected by this coverage expansion and questionnaire/content changes. A new sample is drawn each year, so it is not a publicly released firm-level longitudinal panel. [1] [2]

An additional discontinuity matters for AI use: original core AI wording (“producing goods or services”) versus the expanded “any business function” wording from November 17, 2025. Census explicitly reports a level shift and publishes the old series separately through October 5, 2025. A federal funding lapse then left structural gaps for October 6–November 16, 2025. From October 19, 2026, the questionnaire relabels AI as SI and updates examples and definition. [2] [3] [7] [13]

BTOS publishes by NAICS sector/subsector, state, MSA and employee-size class; it does not classify businesses by worker occupation. Current target-population documentation refers to 2022 NAICS. Do not assume an exact crosswalk or occupational classification exists in BTOS. [2] [5]

## Researcher access and confidentiality

Public products are aggregated XLSX estimates, visualizations and an unauthenticated API. The API's metadata endpoints provide periods, questions, answers and geography/industry strata. The Census Bureau states explicitly that researcher microdata may be accessed only at an FSRDC for a project approved by the Bureau. Applicants use the Standard Application Process; the definitive list of datasets currently available to applicants is maintained in the SAP portal, so the researcher must verify current BTOS eligibility before planning a restricted-data study. Title 13 confidentiality restrictions and disclosure review apply. [3] [5] [6] [15] [16]

## References

[1]: https://www.census.gov/hfp/btos/about "BTOS About: scope, core and supplemental content"
[2]: https://www.census.gov/hfp/btos/methodology "BTOS methodology"
[3]: https://www.census.gov/hfp/btos/data_downloads "BTOS downloads and documentation"
[4]: https://www.census.gov/hfp/btos/data "BTOS visualizations and latest published data"
[5]: https://www.census.gov/hfp/btos/api_docs "BTOS API documentation"
[6]: https://www.census.gov/hfp/btos/api/periods "BTOS API collection periods"
[7]: https://www.census.gov/hfp/btos/downloads/AI%20Question%20Wording%20Updates.pdf "BTOS AI core question wording updates"
[8]: https://www.census.gov/hfp/btos/downloads/BTOS%20Content%20V5%20Core%20Round%203,%204.pdf "BTOS 2026 core questionnaire"
[9]: https://www.census.gov/newsroom/press-releases/2024/business-trends-outlook-survey-artificial-intelligence-supplement.html "BTOS AI supplement release, March 2024"
[10]: https://www.census.gov/hfp/btos/downloads/BTOS%20Core%20and%20AI%20Content.pdf "BTOS AI supplement questionnaire"
[11]: https://www.census.gov/hfp/btos/downloads/AI_Supplement_Table_2026.xlsx "BTOS AI supplement table 2026"
[12]: https://www.census.gov/hfp/btos/downloads/AI26_URR.xlsx "BTOS AI supplement unit response rate 2026"
[13]: https://www.census.gov/hfp/btos/downloads/BTOS%20Content%20V5%20Core%20and%20SI%20Instrument%20-%20Cycle%202-Tagged.pdf "BTOS 2026 SI supplement questionnaire"
[14]: https://www.census.gov/hfp/btos/downloads/BTOSContentV311.20.24Cycle2WFHSupplement.pdf "BTOS work-from-home supplement questionnaire"
[15]: https://www.census.gov/hfp/btos/help "BTOS help and researcher microdata access"
[16]: https://www.census.gov/topics/research/guidance/restricted-use-microdata.html "Census Bureau restricted-use data access"
