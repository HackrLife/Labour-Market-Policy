# U.S. NCES/IPEDS education supply and labour-market outcomes

**Research note, verified against official source pages on 6 December 2026**

The U.S. source family provides unusually strong institution-by-program data on annual postsecondary awards, plus national and subnational population estimates that describe the educational stock and labour outcomes of U.S. residents. The series are not a single linked longitudinal system. IPEDS measures institutions and cohorts, the College Scorecard reports selected federal-aid recipients in institution/field/credential aggregates, the ACS measures residents, and the BLS CPS measures the civilian noninstitutional population. Their time units, populations, and field classifications differ.

For linking supply to labour demand, IPEDS Completions is the principal annual flow by program and award level. College Scorecard adds graduate earnings by field but is not a complete census of graduates and does not report their occupations. ACS includes both first-major stocks and earnings by bachelor's field, and ACS PUMS allows analysts to derive employment and occupation outcomes by education/field. BLS provides robust employment and unemployment rates and wage comparisons by attainment level but does not ask about college major. None of these sources directly measures skill mismatch, employer training requirements, or visa eligibility/selection.

IPEDS public/private distinctions are available through institution characteristics/control; aggregate IPEDS files are not student-level records. The practical institutional crosswalk is IPEDS UNITID. Scorecard reports OPEID and makes an OPEID-to-UNITID crosswalk available. All sources are U.S.-only; the country key is therefore U.S., not a multi-country panel. Education levels can be harmonized approximately, but neither ISCED 2011 levels nor ISCED-F 2013 fields are native classifications in these products. Do not label U.S. award levels or CIP codes as ISCED without applying and documenting an external crosswalk.

## Dataset records

### 1. IPEDS Completions (C; annual awards by program)

**Description and unit.** Annual institution-level counts of postsecondary awards/degrees conferred by six-digit CIP program, award level, recipient sex and race/ethnicity. This is an annual flow of awards—not an enrolment stock and not necessarily a count of unique graduates, because one person can receive multiple awards and the survey also records double majors. The separate completers tables count people in broader demographic breakdowns but do not substitute for the CIP-level award file. Program and institutional characteristics can be joined by UNITID.

**Frequency/geography/years.** Annual, by U.S. postsecondary reporting institution across the states, D.C. and other U.S. jurisdictions. NCES archive files reach the 1979–80 awards year (1980 file); latest public data as of this review are provisional 2024–25 awards, released with the 2025–26 fall collection in July 2026. Analysis window available: 2021–22, 2022–23, 2023–24, 2024–25. The 2025–26 collection-year label does not mean 2025–26 awards are already observed: the most recent released awards year is 2024–25. [1] [2] [3]

**Classification and labour content.** Native U.S. CIP, six digits, and U.S. award-level categories; no native ISCED 2011 or ISCED-F 2013 classification. IPEDS moved from CIP 2010 to CIP 2020; the 2020 CIP version is the current standard and must be harmonized across the break with the official CIP crosswalk and substantive review. This is supply only: no graduate employment, earnings, overqualification, or skills-mismatch variables.

**Key/linkage fields.** UNITID; collection/award year; CIP code; award level; award count; recipient sex and race/ethnicity; program distance-education status where available. Link on U.S. country + award year + UNITID + CIP + award level. Control/public-private sector comes from institution-characteristics data (join by UNITID and year). CIP can be mapped to SOC as a many-to-many approximation using NCES’s CIP 2020–SOC 2018 crosswalk; it is not a direct observed graduate-to-job match. [4]

**Access.** Free bulk files (CSV ZIPs, dictionaries and code) and NCES Data Center tables/trend tools; no researcher student-level microdata from IPEDS. [1] [3]

**Direct source:** [IPEDS Completions component](https://nces.ed.gov/ipeds/survey-components/7); [IPEDS complete data files](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx?year=-1).

### 2. IPEDS Fall Enrollment (EF)

**Description and unit.** Fall snapshot of full- and part-time students enrolled in credit-bearing programs, by institution and broad student level, with demographic breakdowns. Treat as a stock at a point in time, not annual student throughput or graduate completions. In even years, four-year institutions report enrollment for nine selected fields for civil-rights reporting; this is not a comprehensive CIP-by-level enrolment series for every institution.

**Frequency/geography/years.** Annual fall observation by institution in the U.S. and U.S. jurisdictions. The historical archive contains Fall 1980; latest released observation at the review date is Fall 2024 (2024–25 spring collection, released January 2026). Analysis window available: Fall 2021, 2022, 2023 and 2024; Fall 2025/2026 are not yet in the published EF release schedule as of 6 December 2026. [1] [2] [3]

**Classification and labour content.** Student level and status categories are U.S. IPEDS categories, not ISCED; the nine special-field breakdown is limited and should not be treated as CIP-wide coverage. No employment, earnings, overqualification, or skills-mismatch data.

**Key/linkage fields.** UNITID; fall year; student level; attendance status; sex; race/ethnicity; residency/high-school status in even years; age in odd years; selected fields in applicable years. Link institution-year to completions by UNITID and time; there is no general CIP field key for the complete enrollment universe. Public/private control joins from Institutional Characteristics.

**Access.** Free institution-level bulk files/tables; no student microdata. [1] [3]

**Direct source:** [IPEDS Fall Enrollment component](https://nces.ed.gov/ipeds/survey-components/8); [IPEDS release schedule](https://nces.ed.gov/ipeds/survey-components/data-release-schedule).

### 3. IPEDS 12-Month Enrollment (E12)

**Description and unit.** Annual unduplicated headcount across the 12-month reporting period (July 1–June 30), with student level and demographic breakdowns, plus instructional activity and derived FTE. Unlike Fall Enrollment, a student is counted once over the year; the measure can better represent institutions with short-term or year-round programmes. It is still an enrolment stock/service-volume measure, not awards or graduates.

**Frequency/geography/years.** Annual by institution, U.S. and U.S. jurisdictions. Archive records begin with 1996–97; latest is 2024–25, released July 2026. Available analysis years in the requested window: 2020–21 through 2024–25 (2021–22, 2022–23, 2023–24, and 2024–25 fall within 2021–2026; 2020–21 is noted because the reporting period starts in 2020). [1] [2] [3]

**Classification and labour content.** U.S. undergraduate/graduate and other IPEDS student-level categories; no ISCED or CIP field identifier. No graduate labour outcomes or mismatch measure.

**Key/linkage fields.** UNITID; July–June academic/reporting year; student level; unduplicated headcount; race/ethnicity; sex (IPEDS began using “sex” in 2025–26 materials); distance education; instructional activity; FTE. Link to IPEDS characteristics/completions on UNITID and year; no general field-of-study key.

**Access.** Free bulk downloads, dictionaries and institution tables; no student-level researcher microdata. [1] [3]

**Direct source:** [IPEDS 12-Month Enrollment component](https://nces.ed.gov/ipeds/survey-components/5); [IPEDS complete data files](https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx?year=-1).

### 4. IPEDS Graduation Rates (GR)

**Description and unit.** Institution/cohort rates and counts for full-time, first-time, degree- or certificate-seeking undergraduate students. Outcomes include completion within normal time and 150% of normal time (plus transfer/enrolment status items in applicable forms). Cohort establishment and collection timing vary by institutional calendar/reporting type. It is not an annual count of all graduates and excludes transfer-in and part-time entrants from its core cohort.

**Frequency/geography/years.** Annual collection by eligible institution in the U.S. and jurisdictions. The GR component began in 1997–98. Latest released collection year is 2024 (2024–25 winter collection); analysis-window collection years available are 2021, 2022, 2023 and 2024. Reported outcomes refer to earlier entering cohorts because completion is measured years after entry. [1] [5]

**Classification and labour content.** Institution type, degree-seeking cohort and award category; no CIP/field-of-study or ISCED field. No graduate labour-market content.

**Key/linkage fields.** UNITID; collection year; entering cohort year/period; institution level/reporter type; full-time/first-time status; award sought; cohort counts; completers at 100%/150%; transfer/enrolment statuses; subgroups (race/ethnicity, sex and aid where reported). Link to institution-year, not a field-of-study key.

**Access.** Public aggregate files/tables; no individual student microdata. [1] [5]

**Direct source:** [IPEDS student success and GR/GR200/OM definitions](https://nces.ed.gov/ipeds/use-the-data/measuring-student-success-in-ipeds); [IPEDS release schedule](https://nces.ed.gov/ipeds/survey-components/data-release-schedule).

### 5. IPEDS Graduation Rates 200% (GR200)

**Description and unit.** Extends the GR full-time, first-time undergraduate cohorts to completion/enrolment outcomes at 200% of normal time. The 2008–09 collection had a spring supplemental precursor; the component was fully implemented in its current form in 2009–10. Do not interpret these delayed cohort outcomes as current-year graduate supply.

**Frequency/geography/years.** Annual institution/cohort measure in the U.S. and jurisdictions. Latest released collection is 2024 (2024–25 winter collection); available collection years in-window: 2021–2024. Outcomes are delayed relative to entering cohorts. [1] [5]

**Classification and labour content.** IPEDS institution/cohort/award-level categories, not CIP, ISCED or occupation. No labour-market outcomes.

**Key/linkage fields.** UNITID; collection year; cohort period; institution level/reporter type; full-time/first-time degree/certificate-seeking status; cohort size; number completing by 200%; enrolment status at 200%. Join institution and reporting year only; no CIP key.

**Access.** Public aggregate data through IPEDS files and tables; no student microdata. [1] [5]

**Direct source:** [IPEDS student success and GR/GR200/OM definitions](https://nces.ed.gov/ipeds/use-the-data/measuring-student-success-in-ipeds); [IPEDS release schedule](https://nces.ed.gov/ipeds/survey-components/data-release-schedule).

### 6. IPEDS Outcome Measures (OM)

**Description and unit.** Completion outcomes for four entering undergraduate cohorts (full-/part-time by first-time/non-first-time), with award status at 4, 6 and 8 years; 8-year status also records enrolment outcomes. This broadens the GR cohort beyond first-time full-time entrants, but outcomes are still institution-level and not field-of-study specific. Introduced in the 2015–16 collection; expanded to its current form in 2017–18.

**Frequency/geography/years.** Annual institution-level collection, U.S. and jurisdictions. Latest released collection year 2024; analysis-window collection years 2021–2024. The cohort’s entering year is earlier than the outcome/reporting year by up to eight years. [1] [5]

**Classification and labour content.** U.S. institution/cohort and credential categories; no CIP/ISCED/SOC. No employment or earnings.

**Key/linkage fields.** UNITID; collection year; entering cohort year; first-time/non-first-time; full-/part-time; Pell status; 4/6/8-year credential outcomes; 8-year enrolment status. Link by institution-year; no field key.

**Access.** Public aggregate files/tables; no student-level microdata. [1] [5]

**Direct source:** [IPEDS student success and GR/GR200/OM definitions](https://nces.ed.gov/ipeds/use-the-data/measuring-student-success-in-ipeds); [IPEDS release schedule](https://nces.ed.gov/ipeds/survey-components/data-release-schedule).

### 7. U.S. Department of Education College Scorecard — field-of-study files

**Description and unit.** Institution × credential level × four-digit CIP aggregates. Field files report federal-aid-recipient graduates’ debt and earnings, including median post-completion earnings, and counts of graduates working and not enrolled in school during the measurement period. The measured group is not all graduates: earnings exclude those not in the federal-aid population and generally exclude non-workers and students still enrolled. Thus it gives an earnings outcome for selected graduates, not a complete employment rate or unemployment rate. Data are institution-reported program classifications joined to administrative earnings records.

**Frequency/geography/years.** Updated releases are not a continuous annual field-by-year panel; cohorts and measurement periods are pooled/delayed. The current public download page, last updated 2 November 2026, describes historical field files from pooled 2014–15/2015–16 through pooled 2018–19/2019–20 award years. The current glossary identifies the latest field median-earnings metric as `EARN_MDN_4YR` for pooled 2017–18/2018–19 award cohorts, measured in calendar years 2022–2023 and adjusted to 2024 dollars; other data elements can have newer cohorts (for example, credential-level variables). Hence the verified 2021–2026 window consists of outcome measurement years that vary by metric, including earnings measurements through 2023, not 2021–2026 award cohorts. Latest publicly listed field file was updated 15 October 2026. [6] [7] [8]

**Classification and labour content.** CIP 2020, generally the first four digits, crossed with one of eight credential levels; no native ISCED-F, ISCED 2011 or SOC. Has post-completion earnings and a “worked/not enrolled” count, but no direct overqualification or skills-mismatch measure. Because employed persons are selected into median earnings, non-employment cannot be inferred from the median.

**Key/linkage fields.** OPEID; UNITID crosswalk; pooled award/cohort year; four-digit `CIPCODE`/`CIPDESC`; `CREDLEV`/credential description; earnings median/percentiles and measurement-year variants; counts working and not enrolled; debt measures. Link on U.S. country + institution ID + pooled cohort + CIP-4 + credential level. Crosswalk OPEID to IPEDS UNITID before joining IPEDS completions. The CIP-to-SOC crosswalk is many-to-many and describes possible occupation links, not actual graduate jobs. [6] [7] [8]

**Access.** Free public bulk ZIP files and data dictionary/technical documentation; Scorecard API requires an API key. Data are aggregates; no public researcher-level NSLDS/IRS records in the field files. [6] [7]

**Direct source:** [College Scorecard downloads](https://collegescorecard.ed.gov/data/); [most recent field-of-study ZIP](https://ed-public-download.scorecard.network/downloads/Most-Recent-Cohorts-Field-of-Study_10152026.zip); [field technical documentation](https://collegescorecard.ed.gov/files/FieldOfStudyDataDocumentation.pdf).

### 8. ACS 1-Year Detailed Table B15003 — Educational Attainment

**Description and unit.** Estimated number of U.S. residents aged 25 and over by detailed educational attainment, including high-school, some-college, associate, bachelor’s, graduate and professional-degree categories. This is a population stock, not a count of new awards or completions.

**Frequency/geography/years.** Annual ACS 1-year detailed estimates. The ACS 1-year series begins in 2005; latest release is 2025, released 29 October 2026. Years available for this window: 2021, 2022, 2023, 2024 and 2025; 2026 ACS annual estimates are not yet available. One-year estimates cover nation, states, D.C., Puerto Rico and geographies with population 65,000 or more. [9] [10]

**Classification and labour content.** Census educational attainment response categories, not a direct ISCED coding. It measures education stock, with no field-of-study, occupation, employment, earnings or mismatch variable in this table.

**Key/linkage fields.** ACS estimate year; geographic identifier/name (e.g., state/county/metro where product supports it); attainment category; sex/race variants in related tables; estimate and margin of error. Link by U.S. geography-year-education level; no CIP/occupation.

**Access.** Public table on data.census.gov and Census Data API (Census API now requires a key); downloadable estimates and margins of error. No table microdata, but ACS PUMS can be used for custom person-level estimates. [9] [10]

**Direct source:** [B15003 table](https://data.census.gov/table/ACSDT1Y2025.B15003); [ACS 1-Year Data API and years](https://www.census.gov/data/developers/data-sets/acs-1year.html).

### 9. ACS 1-Year Detailed Table B20004 — Earnings by Educational Attainment

**Description and unit.** Median past-12-month earnings in inflation-adjusted dollars by sex and educational attainment for people aged 25 and over with earnings. This is an earnings distribution/statistic for residents, not earnings linked to an institution, a graduation cohort, or degree major.

**Frequency/geography/years.** Annual ACS 1-year table, available from the ACS 1-year series beginning in 2005. Latest 2025 estimates released 29 October 2026; requested-window 1-year releases are 2021–2025. For 1-year estimates, geography is nation/state/D.C./Puerto Rico and areas with at least 65,000 residents. [9] [10]

**Classification and labour content.** Census attainment categories by sex; no ISCED, CIP or SOC. Direct earnings content; no direct employment, unemployment, overqualification or mismatch content.

**Key/linkage fields.** ACS year; geography; sex; educational attainment; median earnings; estimate/MOE. Link on U.S. geography-year-education level; not field or occupation.

**Access.** Public data.census.gov table and Census API (API key required); no individual records in the table. [9] [10]

**Direct source:** [B20004 table](https://data.census.gov/table/ACSDT1Y2025.B20004); [ACS 1-Year Data API and years](https://www.census.gov/data/developers/data-sets/acs-1year.html).

### 10. ACS Detailed Table B15010 — Detailed Field of Bachelor’s Degree, First Major

**Description and unit.** Resident stock aged 25 and over with a bachelor’s degree or higher, tabulated by detailed field for the first major. It is a population stock of degree holders, not annual degree production. The Census confirms field-of-bachelor’s data were first collected in 2009; the B15010 2009 table is present in the official table catalogue.

**Frequency/geography/years.** Annual ACS detailed estimates; latest 2025, available 2021–2025 for 1-year products. 2025 1-year estimates cover geographies with population 65,000 or more; ACS 5-year data provide smaller geographies. [9] [11] [13]

**Classification and labour content.** Census field-of-degree codes/taxonomy for first major, not CIP or ISCED-F 2013. Census’s original field-of-degree coding grouped 188 detailed majors; the Census explicitly cautions that its classifications are similar to, but not identical with, NCES/NSF classifications. B15010 itself is educational stock only, without earnings or employment outcomes.

**Key/linkage fields.** Year; geography; first-major field category; population count; estimate and MOE. Link on geography-year-field-of-degree; harmonization to CIP is an external crosswalk task.

**Access.** Public table/API and 1-/5-year products; no microdata in table. [9] [11] [13]

**Direct source:** [B15010 2025 table](https://data.census.gov/table/ACSDT1Y2025.B15010); [Census field-of-degree history](https://www.census.gov/library/publications/2012/acs/acs-18.html).

### 11. ACS Detailed Table B15012 — Total Fields of Bachelor’s Degrees Reported

**Description and unit.** Counts total reported bachelor’s fields among residents aged 25 and over with a bachelor’s degree or higher. A respondent with majors in multiple fields can contribute more than one field; it is not a count of distinct people or new awards. Useful as a complementary multi-major supply stock, not a replacement for B15010’s first-major stock.

**Frequency/geography/years.** Annual ACS detailed table; the field-of-degree question began in 2009. Latest 2025; 1-year estimates are available for 2021–2025. One-year detailed tables are limited to geographies of 65,000+ residents; 5-year product supports smaller geographies. [9] [11] [13]

**Classification and labour content.** Census field-of-degree categories, not CIP or ISCED-F; no job outcome content.

**Key/linkage fields.** Year; geography; reported field category; total field counts; estimate/MOE. Link on geography-year-field category; counts can be multi-major and should not be interpreted as unique people.

**Access.** Public detailed table/API; no individual microdata in the table. [9] [11]

**Direct source:** [B15012 2025 table](https://data.census.gov/table/ACSDT1Y2025.B15012).

### 12. ACS Detailed Table B15013 — Median Earnings by Sex and Field of Bachelor’s Degree, First Major

**Description and unit.** Median past-year earnings for people aged 25–64 with earnings and a bachelor’s degree or higher, cross-classified by sex and first major. This is the strongest published ACS table for field-specific labour earnings, but covers residents with that first major rather than a recent graduation cohort.

**Frequency/geography/years.** Annual ACS detailed table; field-of-degree data collection began 2009. Latest 2025 1-year estimate; 2021–2025 releases available. One-year geography threshold is 65,000 population; the 5-year product provides smaller areas. First-year availability of this exact earnings table is less clear than the start of the field-of-degree question, so interpret earliest_year as the field-of-degree series start and check the historic table shell before claiming a fully consistent earnings run from 2009. [9] [11] [13]

**Classification and labour content.** Census first-major field categories and sex; not CIP/ISCED-F/SOC. Direct earnings; not graduate cohort earnings, employment probability, unemployment, overqualification or skills mismatch.

**Key/linkage fields.** ACS year; geography; field of bachelor’s degree for first major; sex; median earnings; estimate/MOE. Link on geography-year-field-sex; field requires harmonization to CIP for IPEDS/Scorecard joins.

**Access.** Public table/API; no person-level data in the table; ACS PUMS provides custom individual records. [9] [11] [13]

**Direct source:** [B15013 2025 table](https://data.census.gov/table/ACSDT1Y2025.B15013).

### 13. ACS Detailed Table B15014 — Median Earnings by Age and Field of Bachelor’s Degree, First Major

**Description and unit.** Median past-year earnings by age and first major for people aged 25–64 with earnings and bachelor’s-or-higher attainment. Adds age bands to the field earnings profile; remains a resident stock statistic rather than a new-graduate outcome.

**Frequency/geography/years.** Annual ACS detailed estimate. Latest 2025; available 2021–2025. Field-of-degree question started in 2009, but the exact first year of the B15014 table series is unverified from the landing pages inspected; do not assume the table is consistently available from 2009 without checking year-specific table shells. One-year estimate geography threshold: population 65,000+. [9] [11] [13]

**Classification and labour content.** Census first-major field taxonomy and age categories; no CIP/ISCED-F/SOC. Direct earnings only; not employment or mismatch.

**Key/linkage fields.** Year; geography; first-major category; age; median earnings; estimate/MOE. Link on geography-year-field-age.

**Access.** Public detailed table/API; no individual microdata in table. [9] [11]

**Direct source:** [B15014 2025 table](https://data.census.gov/table/ACSDT1Y2025.B15014).

### 14. ACS Public Use Microdata Sample (PUMS), 1-year and 5-year person records

**Description and unit.** Disclosure-protected sampled person records support custom cross-tabs that are not pretabulated, including educational attainment/field, labour-force status, occupation, wages/earnings, nativity, citizenship and year of entry. This is the main ACS route to estimating employment, unemployment, and a researcher-defined overqualification proxy by field/occupation. It does not contain visa class or a person’s originating institution/program. Person-level weights and replicate weights are needed for population estimates and uncertainty.

**Frequency/geography/years.** Annual 1-year and pooled 5-year PUMS, U.S. residents; geography is national, region/division, state and Public Use Microdata Area (PUMA), not institution or county. The ACS/PUMS series starts in 2005. 2021–2024 PUMS files are documented and released; the 2025 release schedule, updated 29 October 2026, lists 2025 1-year PUMS as “TBD,” so 2025 microdata are not treated as available here. 2026 data are not available. [12]

**Classification and labour content.** ACS attainment and Census field-of-degree recodes (e.g., first/second field), Census occupation codes; these are not native CIP or SOC, and field codes are not ISCED-F. Labour content includes employment status, earnings and occupation. Overqualification is not directly asked: it must be defined analytically from education level and occupation/job requirements, and then validated. Nativity/citizenship/place of birth/year of entry are available variables, but visa class is not.

**Key/linkage fields.** Survey year; state/PUMA; person weight and replicate weights; educational attainment; first/second field of degree; employment status; occupation; wage/personal income; age; citizenship/nativity/place of birth/year of entry. Link to national or state-year labour outcomes and field/education categories; do not claim an institution-level link. Crosswalk ACS field-of-degree categories to CIP and Census occupation codes to SOC with documented external mappings.

**Access.** Free public use CSV/SAS files via Census FTP, data.census.gov microdata access tool, and API; records are disclosure-protected public microdata, not restricted identifiable records. Documentation includes data dictionaries, code lists, variable changes, weights and accuracy materials. [12]

**Direct source:** [ACS PUMS overview](https://www.census.gov/programs-surveys/acs/microdata.html); [PUMS access and files](https://www.census.gov/programs-surveys/acs/microdata/access.html); [2024 PUMS API variable list](https://api.census.gov/data/2024/acs/acs1/pums/variables.html).

### 15. BLS CPS Annual Average Table 7 — Employment status by educational attainment

**Description and unit.** National estimates (numbers in thousands and rates) for the civilian noninstitutional population age 25 and over by educational attainment, sex, race and Hispanic/Latino ethnicity. Includes labour force, employed, unemployed, participation, employment-population ratio and unemployment rate. This is an outcome benchmark by attainment, not a graduate/major outcome series.

**Frequency/geography/years.** Annual average, U.S. national table. Education attainment has been defined as highest diploma/degree obtained since 1992; pre-1992 “years of school completed” categories are not directly comparable. Latest published average is 2025, released February 2026. Requested window years actually available: 2021–2025; no annual average for 2026 as of 6 December 2026. The 2025 annual average excludes October due to the federal shutdown and is not strictly comparable with normal 12-month averages. [14] [16]

**Classification and labour content.** BLS attainment groups (less than high school, high school no college, some college/associate, bachelor’s and higher, with detailed subgroups), not ISCED/CIP/ISCED-F. Employment and unemployment direct; no field, occupation, earnings or overqualification in Table 7.

**Key/linkage fields.** Calendar year; attainment; employment status; sex; race; Hispanic/Latino ethnicity; population/labour force/employment/unemployment counts and rates. Link country-year-education level; no CIP/occupation key. CPS public-use microdata allow additional analysis subject to CPS geography and sample limitations.

**Access.** Free HTML/PDF/XLSX annual tables, CPS database and public-use files; no special researcher permission for public-use data. [14] [16]

**Direct source:** [BLS CPS Table 7](https://www.bls.gov/cps/cpsaat07.htm); [BLS education attainment definitions](https://www.bls.gov/cps/demographics/educational-attainment.htm).

### 16. BLS CPS Annual Average Table 37b — Median weekly earnings by education

**Description and unit.** Number of full-time wage-and-salary workers age 25 and over and median weekly earnings, by sex and educational attainment. It is not field-of-study earnings and excludes self-employed workers and part-time wage/salary workers from the median’s target universe.

**Frequency/geography/years.** Annual average, national U.S. estimates. The degree-attainment classification break is 1992 (prior educational-attainment concept is not directly comparable). Latest 2025 annual average; 2021–2025 available in the 2026 release; 2026 annual estimate not yet available. The 2025 value is an 11-month average excluding October, so not strictly comparable with standard years. [15] [16]

**Classification and labour content.** BLS educational-attainment categories, no CIP/ISCED-F/SOC. Direct earnings; no field, employment rate, unemployment, overqualification or skill-mismatch measure in this table.

**Key/linkage fields.** Year; educational attainment; sex; number of workers; median weekly earnings. Link country-year-education level; no occupation/field key. CPS microdata can support custom occupation cross-tabs, but CPS does not ask college major. [16]

**Access.** Public HTML/PDF/XLSX annual tables, database and downloadable public-use microdata. [15] [16]

**Direct source:** [BLS CPS Table 37b](https://www.bls.gov/cps/cpsaat37b.htm); [BLS educational attainment concepts](https://www.bls.gov/cps/demographics/educational-attainment.htm).

## Linkage and use caveats

- **Flow versus stock:** Completions is the annual award flow by CIP and level. Fall Enrollment and 12-Month Enrollment are enrolment stocks/headcounts, with the latter unduplicated across a full July–June year. ACS field/attainment tables describe the resident stock of degree holders. GR, GR200 and OM are delayed outcomes for entering cohorts, not annual completions.
- **Field harmonization:** IPEDS/Scorecard use CIP (Scorecard field data use CIP 2020 at four-digit level); ACS uses Census field-of-degree coding and PUMS field recodes; BLS attainment tables have no major field. NCES provides a 2020 CIP–2018 SOC many-to-many crosswalk. It can support a supply-to-occupation mapping, but not observed employment by actual degree-job match. BLS and ACS occupational codes also need to be reconciled to SOC.
- **Education-level harmonization:** U.S. IPEDS award levels, ACS attainment categories and BLS categories are not ISCED-native. Document any crosswalk to ISCED 2011 level categories; do not substitute labels without mapping assumptions.
- **Immigration/visa:** ACS PUMS can distinguish some foreign-born/citizenship/place-of-birth/year-of-entry populations. IPEDS completions do not provide citizenship or visa status at recipient level. College Scorecard field data are not a public student-level immigration file. None provides visa class, eligibility, lottery/selection outcome, or a global country-year programme supply series. The available stable country key is United States; state/PUMA/institution are domestic geographies.
- **Mismatch and training need:** ACS PUMS permits a derived education–occupation proxy. That is not an official overqualification measure. Scorecard earnings are conditional/selective, BLS has no majors, and IPEDS has no labour outcomes. No reviewed series directly measures employer skill shortages, skills mismatch, or training need.
- **Latest release cautions:** As of December 2026, IPEDS 2025–26 fall provisional release contains the 2024–25 Completions and 12-Month Enrollment period; the latest Fall Enrollment observation is Fall 2024, and latest GR/GR200/OM collection is 2024. ACS 2025 one-year tables are available but 2025 PUMS is still listed TBD. BLS annual averages are through 2025; its 2025 averages omit October. Scorecard field earnings are delayed and pooled, with most recent earnings cohort older than latest non-earnings program variables.

## Licence and reuse

The listed federal tables, files, documentation and public-use records are publicly accessible without a paid licence, subject to each agency’s privacy, disclosure-protection, API-key, attribution and technical-use conditions. ACS PUMS are disclosure-protected sample records, not identifiable respondent files. IPEDS publishes aggregates, not student-level microdata. College Scorecard field outcomes are public aggregates derived from protected federal administrative data; individual administrative records are not released in these files. The reviewed landing pages did not specify a single open-data licence applying uniformly to every product, so record “public federal data; product-specific reuse terms apply” rather than asserting a blanket licence.

## References

[1]: https://nces.ed.gov/ipeds/survey-components/data-release-schedule "IPEDS Data Release Schedule"
[2]: https://nces.ed.gov/ipeds/report-your-data/overview-survey-components-data-cycle "IPEDS Survey Components and Data Collection Cycle"
[3]: https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx?year=1980 "IPEDS Historical Complete Data Files"
[4]: https://nces.ed.gov/ipeds/cipcode/Default.aspx?y=55 "NCES Classification of Instructional Programs"
[5]: https://nces.ed.gov/ipeds/use-the-data/measuring-student-success-in-ipeds "IPEDS Graduation Rates and Outcome Measures"
[6]: https://collegescorecard.ed.gov/data/ "College Scorecard Data Downloads"
[7]: https://collegescorecard.ed.gov/data/glossary/ "College Scorecard Glossary"
[8]: https://collegescorecard.ed.gov/files/FieldOfStudyDataDocumentation.pdf "College Scorecard Field of Study Technical Documentation"
[9]: https://www.census.gov/data/developers/data-sets/acs-1year.html "ACS 1-Year Data 2005–2025"
[10]: https://data.census.gov/table/ACSDT1Y2025.B20004 "ACS Table B20004"
[11]: https://data.census.gov/table/ACSDT1Y2025.B15013 "ACS Table B15013"
[12]: https://www.census.gov/programs-surveys/acs/microdata.html "ACS Public Use Microdata Sample"
[13]: https://www.census.gov/library/publications/2012/acs/acs-18.html "Field of Bachelor's Degree in the United States 2009"
[14]: https://www.bls.gov/cps/cpsaat07.htm "BLS CPS Annual Average Table 7"
[15]: https://www.bls.gov/cps/cpsaat37b.htm "BLS CPS Annual Average Table 37b"
[16]: https://www.bls.gov/cps/demographics/educational-attainment.htm "BLS Educational Attainment Concepts"
[17]: https://nces.ed.gov/ipeds/cipcode/Files/CIP2020_SOC2018_Crosswalk.xlsx "NCES CIP 2020 to SOC 2018 Crosswalk"
[18]: https://www.census.gov/programs-surveys/acs/news/data-releases/2025/release-schedule.html "ACS 2025 Data Release Schedule"
