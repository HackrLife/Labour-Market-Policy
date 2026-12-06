# BLS Employment Situation and JOLTS: source note for AI-and-employment research

**Reference date:** 6 December 2026. **Source:** U.S. Bureau of Labor Statistics (BLS), limited here to the monthly Current Employment Statistics (CES) establishment survey, Current Population Survey (CPS) household survey, and Job Openings and Labor Turnover Survey (JOLTS), including BLS state JOLTS estimates. The listed datasets are official BLS statistical products except where specifically identified as model-based estimates. All claims below were checked against BLS pages, method documentation, or BLS data landing pages.

## Finding on AI and technology content

None of the three core monthly instruments collects an AI-use, AI-adoption, or AI-exposure measure. CES collects payroll employment and, for covered groups, hours and earnings; its current report forms are organized around payroll/pay-group reporting. JOLTS collects openings, hires, and separations. The monthly CPS classifies people’s labor-force status and job characteristics. The CPS questionnaire page also notes that topic-specific supplemental questions are added nearly every month, but the scoped basic labour-force series are not an AI module. Thus **first_ai_year is none** for every row in the inventory; there is no AI-question wording change to document for these products. [1] [2] [3] [4] [5]

There is a useful non-AI CPS work-arrangement measure. Starting in October 2022, CPS asks people who worked in the reference week whether they teleworked/worked at home for pay and how many hours they did so. This can describe remote-work patterns by occupation and industry, but does not ask which technologies were used and is not a measure of AI adoption or exposure. The question introduction changed in December 2023 from asking how the pandemic affected where people work to asking where people work. Retrospective questions about telework in February 2020 and relative changes versus that month ended after November 2023. [6]

Occupation-based AI-exposure scores or other measures created by joining these BLS occupation codes to external task/exposure data are **derived indicators**, not observations collected by CES, CPS, or JOLTS. BLS occupation and industry employment counts can serve as outcome denominators or strata, but do not themselves reveal AI use, task content, or exposure.

## Dataset inventory

### 1. CES National — payroll employment by industry

CES-N is a monthly establishment survey that publishes nonfarm payroll employment estimates by industry for the United States. The reporting unit is an establishment/worksite; the public statistic is a weighted industry employment count (jobs/payroll positions), not a person-level panel. CES began collecting employment and payroll data in October 1915 for four manufacturing industries. The aggregate total-nonfarm series was later reconstructed continuously back to 1919; the first national nonfarm wage-and-salary estimate was published in 1936. Treat 1915 as the first CES employment observation/collection year, while recognizing that the historical span differs by series and level of aggregation. [1] [7]

For the requested window, monthly estimates are available in each of 2021–2026, with November 2026 the latest Employment Situation reference month available by 6 December 2026. CES classifies establishments by NAICS, not occupation. BLS converted CES from SIC to NAICS in 2003; in the window, the material classification break is the conversion from NAICS 2017 to NAICS 2022 for January 2023 data. Detailed all-employee employment series are generally more detailed than CES hours-and-earnings series. Preliminary estimates are revised for two months and annual benchmarking can revise history. CES excludes agricultural employment and private households from its nonfarm scope. [1] [7] [8]

**Key fields for jobs research:** total and industry payroll employment; all-employee and production/nonsupervisory employee counts where published; month-to-month change; seasonal-adjustment status; public/private or government/industry detail where available. No occupation, skill, worker demographic, AI, or technology-use variables are collected. Public files are at industry/geography/time aggregation, not employer-identifiable microdata. [1] [8]

### 2. CES National — hours and earnings

This is the companion monthly CES industry series family for average weekly hours and average hourly earnings, with additional aggregates such as aggregate weekly hours and manufacturing overtime. BLS reports first collection of production-worker hours and first hours-and-earnings publication for production workers in selected manufacturing industries in 1932; the earliest year is therefore 1932 for this product family, not the 1915 employment/payroll start. The public measures are industry averages/aggregates calculated from establishment reports and do not give an individual worker’s wage or occupation. [7] [8]

All 2021–2026 calendar years have observations; the latest regular CES reference month is November 2026. Classification is industry NAICS with the January 2023 NAICS 2017-to-2022 transition described above. Some non-AE series have less detail than all-employee employment series, and series may be combined, split, renamed, or reconstructed at NAICS conversions. Average hourly earnings is not a matched-worker wage measure; changes can reflect changes in industry/workforce composition as well as pay changes. [1] [8]

### 3. CPS — monthly labor-force, occupation, and industry statistics

The CPS is a monthly household survey conducted by the Census Bureau for BLS. Its core population estimates are for the civilian noninstitutional population age 16 and over. The monthly survey began in 1940 as the Sample Survey of Unemployment, later renamed the CPS. National status measures include employment, unemployment, unemployment rate, labor-force participation, employment-population ratio, hours, full-/part-time status, duration and reason for unemployment, and demographic breakdowns. BLS also publishes occupation- and industry-based employment/unemployment tables; occupation means the kind of work done, industry the employer’s business activity. For unemployed people, occupation and industry refer to the last job. Annual occupation tables are available alongside the monthly CPS products; the detailed occupation and industry classification captures broad job groups, not task or skill content. [2] [3] [9] [10]

The CPS monthly national series is observed in every year 2021–2026, latest November 2026. CPS survey collection dates to 1940, but individual tables/series have varying historical spans. For 2021–2024, industry classification was the prior Census industry system; effective January 2025, BLS adopted the 2022 Census industry classification derived from NAICS 2022, without revising historical values. Occupation classification from January 2020 is the 2018 Census occupational classification, crosswalked to 2018 SOC and less detailed than SOC. These changes affect comparisons of detailed industry groups across the 2025 break, but not the classification basis for occupations across this window. Annual population controls also change estimates; BLS has released experimental series to account for January 2026 population-control effects. [3] [9]

**Key fields for jobs research:** person-level employment status and weights; occupation and industry of main/last job; usual and actual hours; full-/part-time status; class of worker; demographics; unemployment duration/reason; multiple jobholding; educational attainment. The occupation codes are the closest in-scope BLS monthly input for linking employment outcomes to external AI-exposure/task taxonomies, but are not a direct task, skill, or AI-exposure survey. [3] [9] [10]

Census provides CPS basic monthly public-use microdata and supplement files; identifiers are removed. BLS says it does not produce, maintain, or support those microdata. Public-use microdata can reproduce estimates similar to, but rarely exactly equal to, BLS official estimates. From January 2023, privacy disclosure methods particularly affect geography and earnings variables. Researchers use Census’s public-use data access tools/files; BLS’s restricted-data catalog does not list CPS as a BLS restricted microdata product. [11]

### 4. CPS — usual weekly earnings and earnings by occupation

BLS’s quarterly Usual Weekly Earnings product measures usual weekly and hourly earnings for wage-and-salary workers. The estimates exclude self-employed people and use earnings for the main job. Earnings questions are asked of one-fourth of CPS households each month; BLS publishes quarterly and annual averages. The official series begins in 1979. Median usual weekly earnings are published for full-time workers (usually 35+ hours) and part-time workers; occupational tables include median weekly earnings by detailed occupation and sex. Latest available at the reference date is third quarter 2026, released 21 October 2026. The 2021–2026 window is represented, with 2026 available through Q3 rather than a full-year estimate. [12] [13]

Occupation coding is the 2018 Census occupational classification (crosswalk to 2018 SOC); industry uses the Census classification applicable to the observation period, including the January 2025 switch to 2022 Census industry coding. Small occupational cells can have material sampling error. The earnings measure is a group median, not a matched individual wage record; it cannot establish equal pay for the same specific job. [9] [12]

### 5. CPS — telework/work-at-home questions and tables

This supplemental-to-core set of questions began in October 2022. It measures whether people who worked in the reference week teleworked or worked at home for pay and the number of hours teleworked. Tables include occupation, industry, class of worker, full-/part-time, demographics, telework status and hours. It is a person-level measure and a work-arrangement descriptor only—not technology adoption. The first collection year is 2022 and first AI-specific year is none. [6]

BLS’s published telework documentation shows monthly time-series beginning October 2022, and its table archive shows 2022 (October–December), 2023, 2024, and 2025 monthly table files through April 2025; the annual CPS telework table for 2025 is an 11-month average because October 2025 CPS data were not collected during the federal government shutdown. I could not verify a published telework time-series observation later than 2025 from the BLS telework materials available at the reference date. Therefore the latest confirmed year is 2025; any 2026 telework data should be treated as **unverified**, not assumed available. The 2025 annual estimate is not strictly comparable with full-year averages. [6] [14]

Wording break: the opening introduction changed in December 2023; the retrospective February 2020 telework questions and comparison questions were discontinued after November 2023. The ongoing question is “At any time LAST WEEK, did you telework or work at home for pay?” followed, for yes respondents, by hours. This asks about location/work arrangement and hours, not use of computers, software, robots, AI, or any specific technology. [6]

### 6. JOLTS National — job openings, hires, separations and rates

JOLTS publishes monthly national estimates of job openings, hires, and separations for nonfarm private establishments and civilian federal, state, and local government. The public series start with December 2000 observations; collection began in 2000, first estimates were released experimentally in 2002, and the series became official in 2004. Latest national data available on 6 December 2026 refer to October 2026 (released 1 December). [4] [15] [16]

The survey unit is an establishment; published levels count positions/events and rates, not named jobs or people. Openings are positions open on the last business day of the month, requiring active recruiting and a start within 30 days. Hires and separations cover events during the entire month. Separations are published as quits, layoffs and discharges, other separations, and total separations. JOLTS does not publish employment levels; employment is used to validate/benchmark its measures. Tables provide national, regional, and industry estimates and (for relevant tables) establishment-size estimates. No occupations, skills, tasks, or AI/technology use are collected. [4] [15]

JOLTS uses NAICS; its current NAICS-based estimates are available from December 2000. The 2022 NAICS basis starts with January 2023 data; the older SIC series were discontinued and are available only for December 2000–April 2003. BLS revises monthly estimates and performs annual benchmarking; five years of history are subject to annual revision. Hires/separations estimates include model-based birth/death adjustments and alignment to CES employment, so they are official estimates combining survey information and estimation, not unweighted counts of every event. [15] [17]

### 7. JOLTS State — state openings and turnover estimates

BLS publishes total-nonfarm JOLTS estimates for the 50 states and the District of Columbia. Historical seasonally adjusted series are available in LABSTAT back to December 2000. State estimates were first experimental in 2019 and became official BLS series in 2021. Although the underlying data series are monthly, state estimates are now released annually for the prior calendar year; the latest release available by this note date covers 2025. Thus 2021–2025 are confirmed in the current official annual release set; no 2026 state annual estimate was yet available. [16] [18]

These are **official model-based estimates**, not separate direct state-level survey tabulations: BLS describes the state model as using JOLTS sample data, national/regional estimates, CES state estimates, and QCEW establishment counts. State outputs are total nonfarm only; other separations are not published. The state estimates are not individually aligned to CES state employment changes (their aggregate aligns). They are suitable for state-level openings/turnover context but not occupations or tasks. NAICS applies conceptually, but no industry breakdown beyond total nonfarm is published. [18] [19]

## Access, microdata and attribution

Released aggregate series can be retrieved through BLS’s Public Data API (v1 public without registration; v2 registration offers enhanced access), BLS online series/table explorers, and program bulk text files. CES provides online database and Employment and Earnings tables; CPS provides Labor Force Statistics (LN), Weekly and Hourly Earnings (LE), historical tables and downloadable series; JOLTS provides a series explorer and bulk files. CPS public-use microdata are available through the Census Bureau, as described above. [11] [20] [21]

BLS lists CES National/State and Area and JOLTS in its restricted-data catalog, but marks access as suspended in the catalog last modified 16 June 2026. The catalog describes an application process through the Standard Application Process portal and notes project/data restrictions; CES project access is currently limited as well. Accordingly, there is no basis here to promise access to CES or JOLTS establishment records for a new researcher application; confirm current status with BLS before proposing a project. Neither survey’s respondent-level data are public-use files. [22] [23]

BLS material is public domain, except credited third-party photographs/illustrations; BLS requests source attribution. Cite each downloaded time series with its program, series identifier, observation vintage/access date, and seasonal-adjustment status. [24]

## Comparability and interpretation cautions

The core series are complementary but not interchangeable. CES counts payroll jobs at establishments and excludes self-employment; CPS counts people and includes self-employed people; a person holding multiple jobs can appear more than once in CES but is one person in CPS. JOLTS openings are point-in-time positions, while hires and separations are monthly flows. JOLTS state estimates use a model and have different alignment properties from national JOLTS. [1] [3] [15] [18]

Key breaks within 2021–2026: CES and JOLTS moved from NAICS 2017 to NAICS 2022 beginning January 2023. CPS industry moved to the 2022 Census industry classification in January 2025 without historical revision; occupation uses the 2018 Census occupational classification throughout the analysis window. CPS annual population controls change estimates. The CPS 2025 telework annual average excludes October because the survey was not fielded that month, and is an 11-month average. Monthly CPS/CES/JOLTS data for 2026 are partial-year, not annual 2026 observations. BLS revisions and rebasing mean downloaded time series are current revised vintages unless archived releases are deliberately used. [8] [9] [15] [18]

## References

[1]: https://www.bls.gov/ces/ "Current Employment Statistics - CES National"
[2]: https://www.bls.gov/cps/methods/questionnaire.htm "Questionnaire for the CPS"
[3]: https://www.bls.gov/cps/ "Labor Force Statistics from the Current Population Survey"
[4]: https://www.bls.gov/jlt/ "Job Openings and Labor Turnover Survey"
[5]: https://www.bls.gov/ces/report-forms/ "CES Report Forms"
[6]: https://www.bls.gov/cps/telework.htm "Telework or work at home for pay"
[7]: https://www.bls.gov/opub/hom/ces/history.htm "CES National History"
[8]: https://www.bls.gov/ces/naics/ "CES Industry Classification Overview"
[9]: https://www.bls.gov/cps/documentation.htm "CPS Technical Documentation"
[10]: https://www.bls.gov/cps/tables.htm "CPS Tables"
[11]: https://www.bls.gov/cps/data/public-use-file.htm "CPS Public-Use Microdata Files"
[12]: https://www.bls.gov/cps/earnings.htm "CPS Earnings"
[13]: https://www.bls.gov/cps/earnings-faqs.htm "Frequently Asked Questions about CPS Earnings Data"
[14]: https://www.bls.gov/cps/cpsaat59.htm "People at work by telework status and selected characteristics"
[15]: https://www.bls.gov/news.release/jolts.tn.htm "JOLTS Technical Note"
[16]: https://www.bls.gov/opub/hom/jlt/history.htm "JOLTS History"
[17]: https://www.bls.gov/jlt/jltnaics.htm "JOLTS NAICS Classification"
[18]: https://www.bls.gov/jlt/jlt_statedata_faq.htm "JOLTS State Estimates Frequently Asked Questions"
[19]: https://www.bls.gov/jlt/jlt_statedata.htm "JOLTS State Estimates"
[20]: https://www.bls.gov/developers/home.htm "BLS Public Data API"
[21]: https://www.bls.gov/ces/data-overview.htm "CES Data Overview"
[22]: https://www.bls.gov/rda/what-datasets-are-available.htm "BLS Restricted Data: Available Datasets"
[23]: https://www.bls.gov/rda/home.htm "BLS Restricted Data Access"
[24]: https://www.bls.gov/bls/linksite.htm "BLS Linking and Copyright Information"
[25]: https://www.bls.gov/cps/notices/2023/new-data-measuring-telework.htm "New data measuring telework"
[26]: https://www.bls.gov/cps/cpsaat60.htm "People at work by telework status, occupation, industry, and class of worker"
[27]: https://www.bls.gov/ces/data/ "CES Databases"
[28]: https://www.bls.gov/jlt/data.htm "JOLTS Databases"
[29]: https://www.bls.gov/cps/data.htm "CPS Databases"
[30]: https://www.bls.gov/news.release/jolts.nr0.htm "Job Openings and Labor Turnover Summary, October 2026"
