# OECD Education at a Glance: education supply and labour-market source map (2021–2026)

## What the source can and cannot link

The OECD Education at a Glance (EAG) database is the preferred series-level source for comparable country statistics on attainment, enrolment, entrants, graduates, student mobility, labour-market outcomes and education finance. OECD describes the database as containing the raw data and indicators presented in EAG, with explanatory metadata and more available breakdowns than the print report. It is periodically updated and historical values may be revised. For time-series analysis, OECD explicitly recommends using one latest vintage rather than stitching values across annual editions, because methods and revisions can make edition-to-edition figures non-comparable. [1]

The best supply-flow series is the UOE dataset *Number of enrolled students, graduates and new entrants by field of education*: it separates enrolment (a participation stock), entrants (a flow into programmes) and graduates (a completion flow), in counts, by education level, field, mobility status and sex. In the 2026 database release, reference year 2024 is the newest year shown in the field dataset; the page warns that latest-year values were preliminary prior to final release on 29 September 2026. It is not a count of unique people ever graduating, and a student can be counted in more than one year of enrolment. [2]

The LSO / National Educational Attainment Classification (NEAC) series describe residents’ highest attained qualification and labour-force status. These are population stocks or rates, not annual degree-completion flows. Standard attainment and labour outcomes can be aligned to country-year and highest ISCED level. Field-specific labour outcomes add an ISCED-F field dimension, but those tables are less frequent and have less complete country coverage. EAG does not provide CIP or SOC fields. In the special EAG occupational analysis using PIAAC, occupations use ISCO-08, not SOC; field-of-study and occupation are separate dimensions, permitting only coarse country/reference-year cross-tabulation, not person-level matching. [3] [4] [5]

## Dataset and table records

### 1. Annual education supply: enrolment, entrants and graduates by field

**Name / citation:** *Number of enrolled students, graduates and new entrants by field of education* (OECD Data Explorer dataflow `DSD_EAG_UOE_NON_FIN_STUD@DF_UOE_NF_RAW_FIELD`). [2]

**What it measures:** Absolute number of enrolled students, new entrants and graduates, including tertiary ISCED 5–8, by field. The observable is a person/student count reported through UOE national submissions. Treat `ENRL`, `ENTR` and `GRAD` separately: enrolment is a stock, while entry and graduation are annual flows. The dataset includes mobility status and sex, enabling separate national/international student analyses. It does not itself identify institutional ownership; use the institution-type dataset below for public/private distinctions.

**Coverage verified:** Annual. The Data Explorer page displayed reference year 2024 as latest for the 2026 release and stated that final 2024 values would be released 29 September 2026. Actual 2021–2026 window observed in the page: 2021, 2022, 2023 and 2024; no 2025 or 2026 observations were verified for this dataflow. Earliest historical year was not exposed by the official landing page in the captured view and is therefore **unverified** here; do not infer it from the publication year. [2]

**Classification and linkage:** ISCED 2011 levels 5, 6, 7 and 8; field codes F00–F10 follow ISCED-F 2013 (including broad and detailed fields as available). Linkage keys: reference area/country, reference year, ISCED level, field, measure, sex and mobility. No occupation dimension; no CIP/SOC crosswalk. [2] [6]

**Access:** Public Data Explorer table/download and public SDMX REST API, with a dataflow structure endpoint. The published figures also have chapter StatLinks to Excel. EAG supplies aggregated country statistics, not respondent-level UOE microdata. Direct landing page/API entry: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_RAW_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0

### 2. Shares/distribution of enrolment, entrants and graduates by field

**Name / citation:** *Distribution of enrolled students, new entrants and graduates by field of education* (`DSD_EAG_UOE_NON_FIN_STUD@DF_UOE_NF_DIST_FIELD`). [7]

**What it measures:** Shares/distribution, rather than counts, for students enrolled, new entrants and graduates by field. Use it to compare field composition across countries or levels when scale differs; do not treat shares as graduate numbers. This series is complementary to, not a substitute for, the raw-count dataset above.

**Coverage verified:** Annual UOE dataflow. Latest observed year shown in 2026 release is 2024; latest-year figures were flagged preliminary before the 29 September 2026 final release. Window verified: 2021–2024. Historical first year **unverified** on the landing page. Country coverage follows data availability and EAG participant/economy definitions. [7]

**Classification/linkage:** ISCED 2011 levels and ISCED-F 2013 field; country-year, education level, field, measure, sex and mobility status. No occupation, CIP or SOC key.

**Access:** Public Data Explorer / SDMX API and download; no EAG researcher microdata. Direct page: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_DIST_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0

### 3. Enrolment and graduates by type of institution

**Name / citation:** *Distribution of enrolled students and graduates by type of institution* (`DSD_EAG_UOE_NON_FIN_STUD@DF_UOE_NF_SHARE_INST`). [8]

**What it measures:** Proportion of enrolled students and graduates in public educational institutions, private institutions, government-dependent private institutions and independent private institutions. This provides a public/private distinction absent from the field-count dataset. The related raw institution-type dataflow is titled *Number of enrolled students and graduates by type of institution* (`...DF_UOE_NF_RAW_INST`); the main official landing page describes the corresponding distribution dataflow. Do not assume public/private breakdowns are complete for every country or field.

**Coverage verified:** Annual. In the 2026 Data Explorer release the default selected observations were 2024, with final values released on 29 September 2026. Verified window: 2021–2024; earliest historical year is **unverified** from the official page consulted. [8]

**Classification/linkage:** ISCED 2011 education levels; institution type (public, private, government-dependent private, independent private); measure (enrolled/graduates); country-year and sex. No field or occupation in this share series, so it cannot by itself link a public/private graduate flow to study field.

**Access:** Public Data Explorer download and SDMX REST API; aggregated country data, no researcher microdata via EAG. Direct page: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_SHARE_INST&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0

### 4. Attainment stock and attainment by field

**Name / citation:** *Adults’ educational attainment distribution, by age group and gender* (`DSD_EAG_LSO_EA@DF_LSO_NEAC_DISTR_EA`); related EAG 2026 Chapter A1 Tables A1.1–A1.3. [9] [10]

**What it measures:** Distribution of adult population by highest educational attainment; a resident/population stock, not a count of graduates produced in a year. EAG 2026 tables report age groups (including 25–34 and 25–64), gender and attainment. The regular country-level series aligns attainment to labour-market outcomes, but does not provide a rich international field-of-study cross-tab in the basic table.

**Coverage verified:** Annual population/LFS-style country observations; EAG 2026 reports attainment through reference year 2025 and comparisons back to 2015. Latest year differs for some countries. The full Data Explorer view’s exact earliest observation was not retrievable in the captured page; therefore earliest year is **unverified**. Within the study window, 2021–2025 appear in the current/revised country series where reported; 2026 was not verified. A country-specific break in Switzerland in 2020 is explicitly flagged in the 2026 A1 chapter. [9] [10]

**Classification/linkage:** ISCED 2011 highest level, age, sex, country-year. The separate field-of-study attainment table is `DF_LSO_NEAC_DISTR_EA_FIELD`, *Field of study distribution of tertiary-educated adults, by level of tertiary educational attainment, age group and gender*; it is an adult population stock by principal field, not a graduate-completion flow. This field series uses ISCED-F field categories and has limited/cyclical coverage; exact country-year availability must be taken from the API query. Neither table uses CIP/SOC.

**Access:** Public Data Explorer and EAG A1 StatLink workbook; no EAG person-level microdata. Basic-series URL: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_DISTR_EA&df%5Bag%5D=OECD.EDU.IMEP. Field-stock URL: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_DISTR_EA_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0

### 5. Youth transition from education to work

**Name / citation:** *Distribution of young adults’ education and work status, for a given level of educational attainment, age group and gender* (`DSD_EAG_LSO_EA@DF_LSO_TRANS`); full dataflow `DF_LSO_TRANS_ALL`. [11]

**What it measures:** Shares/distribution of young adults across in/not in education and labour-force status, including employed, unemployed and outside the labour force. This supports NEET analysis (not employed and not in formal education or training), but it is not a measure of overqualification or field-job mismatch.

**Coverage verified:** Annual; Data Explorer page gives 2020–2025, defaulting to 2025. Thus 2021, 2022, 2023, 2024 and 2025 are available in the current view; no 2026 observation verified. Earliest year in the long-running series was not confirmed and is **unverified**. [11]

**Classification/linkage:** ISCED 2011 attainment; age group (including 18–24), gender, education status and labour-force status; country-year. No field or occupation, so useful for transitions but not for matching a specific graduate field to demand.

**Access:** Public Data Explorer, download and SDMX API; EAG provides only aggregated data. Direct page: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_TRANS&df%5Bag%5D=OECD.EDU.IMEP

### 6. Employment and unemployment by attainment level

**Names / citations:** *Employment rates of adults, by educational attainment, age group and gender* (`DF_LSO_NEAC_EMP`); *Unemployment rates of adults, by educational attainment, age group and gender* (`DF_LSO_NEAC_UNEMP`); related unemployed share and labour-force participation tables. [12] [13] [14]

**What they measure:** Employment rate (employed population divided by relevant population) and unemployment rate (unemployed among labour force) by highest attainment, age and sex. These are outcomes of the current adult population by qualification; they do not follow a cohort of recent graduates and do not identify the qualification’s completion year. The unemployment share among all adults is a distinct denominator/measure and should not be confused with the unemployment rate.

**Coverage verified:** Annual. OECD Data Explorer search result for the employment series displays start 2010 and the 2026 edition page reports 2025 outcomes (including unemployment). Employment data include 2021–2025; 2026 not verified. The main rate series’ historical first year is shown as 2010 in the official Data Explorer; other tables and national availability vary. [12] [13]

**Classification/linkage:** ISCED 2011 attainment; age, gender, country-year, employment/labour-force status. No field or occupation in the core outcome tables. A migration-status version exists separately and distinguishes country of birth/age at migration, but it does not create a visa-selection key.

**Access:** Data Explorer table/download, SDMX API and EAG A3 workbook. No EAG individual-level microdata. Direct employment page: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_EMP&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0. Unemployment page: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_UNEMP&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0

### 7. Employment and unemployment by tertiary field of study

**Names / citations:** *Employment rates of tertiary-educated adults, by field of study, tertiary educational attainment, age group and gender* (`DF_LSO_NEAC_EMP_FIELD`); *Unemployment rates of tertiary-educated adults, by field of study, tertiary educational attainment, age group and gender* (`DF_LSO_NEAC_UNEMP_FIELD`). [15] [16]

**What they measure:** Employment and unemployment rates for tertiary-educated adults cross-classified by broad field, tertiary level, age and gender. These are the closest EAG series for comparing field-level graduate supply with field-level outcomes, but remain adult stock outcomes rather than outcomes of the year’s graduate cohort. Field aggregates do not represent all detailed national degree programmes.

**Coverage verified:** Employment-by-field Data Explorer result displays 2017–2024 and unemployment-by-field is available in the same EAG LSO field suite; field data are less frequent/cyclical than annual headline outcomes. 2021–2024 are within the employment series’ shown time range, but not every year is observed for each country/field; exact observation years are therefore to be checked against the API. 2025 and 2026 field outcome observations were not verified. Earliest year for unemployment-by-field is **unverified**. [15] [16]

**Classification/linkage:** ISCED 2011 tertiary levels and ISCED-F 2013 field, plus country/reference year, age and sex. No occupation, CIP or SOC. A field-to-demand link is ecological and cross-sectional unless an external job-demand series uses matching country-year and compatible field categories.

**Access:** Public Data Explorer/API and EAG A3 StatLink files; no EAG respondent microdata. Employment URL: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_EMP_FIELD&df%5Bag%5D=OECD.EDU.IMEP. Unemployment URL: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_UNEMP_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0

### 8. Earnings by educational attainment and field

**Names / citations:** EAG LSO *Education and earnings (EARNINGS) full dataset* (`DF_LSO_EARN_ALL`) and *Earnings differences by field of study among tertiary-educated workers, by age group, gender and level of tertiary educational attainment* (`DF_LSO_EARN_FIELD`). [17] [18]

**What they measure:** The general earnings suite reports relative earnings by education level, age, gender and work-time arrangement (including earnings compared with upper secondary, below-upper-secondary, all workers, or male earnings). In A4, country tables commonly restrict comparison to full-time full-year workers; the online suite permits broader work-time selections. Field dataset compares field-specific earnings to the earnings baseline for tertiary-educated workers from all fields. The outcome is relative earnings, not causal returns to a degree, not earnings of the graduating cohort and not annual income for all residents.

**Coverage verified:** General earnings page is an annual country series, but each table may use a different reference year and the publication explicitly notes that survey methods vary. EAG 2026 A4 reports 2024 for its main earnings table and warns that country reference years may differ. Field dataset page reports frequency **triennial**, with time selection shown as 2018–2025 and default data 2023; the page’s exact sequence of actual country observations is not fully clear, so years 2021–2026 are **partly verified / exact field-wave years unverified**. Confirm per-country periods in API before modeling. No 2026 reference-year earnings observations verified. [17] [18]

**Classification/linkage:** ISCED 2011 attainment, ISCED-F 2013 fields in field series, age, sex, work-time arrangement, country/reference year and earnings measure/baseline. No occupation/CIP/SOC. Field-specific earnings dataset default displays age 25–34, tertiary attainment and full-time workers, with broad fields F01–F10. [18]

**Access:** Public Data Explorer download and SDMX API; publication tables/chapter StatLink; no EAG individual microdata. General earnings URL: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_EARN_ALL&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0. Field earnings URL: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_EARN_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0

**Return-to-education qualification:** A4 earnings differentials are descriptive monetary advantages. They should not be described as a private internal rate of return or a causal estimate. EAG 2021–2026 edition materials include changing indicator structures; this review did not verify a continuous 2021–2026 public/private IRR or NPV panel with consistent annual country-year data. Treat such an IRR series as **unverified/not established from the examined 2026 database pages**; do not proxy it with earnings ratios without explicit qualification.

### 9. Adult education and training participation

**Citation:** EAG 2026 Chapter A5, *To what extent do adults participate in education and training?*; underlying sources and definitions are itemised in the 2026 Sources, Methodologies and Technical Notes, Part A. [19] [20]

**What it measures:** Adult participation in formal and non-formal education/training, generally disaggregated by age and educational attainment and, depending on table/source, employment status and participation characteristics. This is the relevant EAG evidence for continuing learning/training, not a direct employer survey of skill shortages or training needs. Chapter A5 also cites EU Continuing Vocational Training Survey (CVTS) evidence about types of skills targeted by employer-financed training; this is an underlying source-specific indicator, not an annual EAG-wide graduate training panel.

**Coverage verified:** The chapter combines survey sources with different years and periodicities (including adult skills and national/regional surveys); there is no one common country-year frequency or single start year for all A5 tables. Exact annual observations and earliest collection for each underlying measure are therefore **unverified without the table-specific technical note/workbook**. The dataset is not safely characterized as annual for all countries. This series does not report a standardized occupation-linked training-need variable.

**Classification/linkage:** Usually ISCED 2011 attainment, age and country/reference year; field and occupation generally absent. Some PIAAC/country surveys provide skill or learning characteristics but not a common EAG field-to-occupation key. No CIP/SOC.

**Access:** EAG chapter tables/StatLinks and technical notes; available aggregate tables, not EAG respondent microdata. Individual source surveys may have separate access regimes; EAG itself does not grant underlying microdata access. Chapter: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/to-what-extent-do-adults-participate-in-education-and-training_f0527225.html. Technical notes: https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/09/education-at-a-glance-2026-sources-methodologies-and-technical-notes_77c77a1d/dcf64a14-en.pdf

### 10. International student mobility and field of study

**Names / citations:** UOE *Share of national tertiary students enrolled abroad* (`DF_UOE_NF_NAT_MOB`); inbound international/foreign students are in UOE enrolment/entry/graduation dataflows, including `DF_UOE_NF_RAW_FIELD` with mobility status. EAG 2026 Chapter B4 Tables B4.1–B4.3 report inbound/outbound mobility and international graduate field profiles. [21] [22]

**What they measure:** Outbound proportion of a country’s national tertiary students enrolled abroad; inbound counts/shares and international entrants/graduates by level and field in the associated UOE data. Inbound and outbound measures have different denominators. OECD notes that “international students” are those who crossed a border for study, but some countries instead report foreign students, defined by citizenship; the 2026 chapter explicitly identifies this definitional mixture. This is a student-mobility measure, not a visa application/approval or post-study retention measure.

**Coverage verified:** Annual. The national outbound Data Explorer landing page displays 2023 as latest at the time of its June 2026 preliminary data release and says final data would be released 29 September 2026. EAG 2026 B4 reports 2024 mobility and field-of-graduate profiles. Thus mobility window coverage is at least 2021–2024, with 2025/2026 not verified; there may be country-level lag/missingness. Earliest year **unverified** in captured metadata. [21] [22]

**Classification/linkage:** ISCED 2011 tertiary levels 5–8; mobility status, origin/destination or nationality-based status (country definitions vary), sex, measure and ISCED-F 2013 field for field-specific entrant/graduate counts. Link on country/year, level, field and inbound/outbound status. No occupation or visa attributes.

**Access:** Public Data Explorer download/API, B4 chapter StatLink and workbook; aggregate data only. Outbound URL: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_NAT_MOB&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0. Inbound/field data are selectable in raw field dataset [2]. B4 chapter: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/what-is-the-profile-of-international-students-and-how-is-mobility-evolving_ad1fea9c.html

### 11. Education spending, source of funds and institution type

**Citation:** EAG 2026 Chapter C5 Tables C5.1 onward, including Table C5.1/StatLink `https://stat.link/h7ub2s`; C1 includes system-level finance tables such as source-of-funds distributions. [23] [24]

**What it measures:** Expenditure on tertiary institutions per full-time-equivalent student, government/public versus private and non-domestic sources, institution type and (for several tables) teaching/R&D and expenditure categories. EAG 2026 C5 reports reference year 2023 for expenditure per student and funding sources. This is an institutional/system finance measure, not an individual/student record and not a graduate outcome.

**Coverage verified:** Annual UOE finance collection in general, but latest available reference period in the 2026 C5 comparison is 2023. The precise first year and country-specific 2021–2026 observations vary by table and were not verified in the captured table landing page. Within the analysis window, 2021–2023 may appear in the online time series, but the publication’s 2023 observation is the only year directly verified here; exact years beyond that are **unverified**. No 2024–2026 finance observation should be assumed merely from edition year.

**Classification/linkage:** ISCED 2011 level; public/private/government-dependent private/independent private institution categories; source of funds (government, household/other private, non-domestic), FTE, expenditure type and country-year. No field of study, occupation, CIP or SOC. The OECD definition classifies private institutions by non-governmental control; government-dependent private receive at least 50% core government funding or government-paid teaching personnel. [23]

**Access:** Chapter C5 table/StatLink Excel workbook and OECD Data Explorer/SDMX where the relevant dataflow is exposed. EAG provides aggregate country statistics, no institution-level microdata. Chapter: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/how-is-tertiary-education-financed_0ea46018.html. C5 figure data: https://stat.link/h7ub2s

### 12. Skills, occupations and qualification-to-job alignment (special EAG table)

**Citation:** EAG 2026 Chapter A3, Tables A3.4–A3.7 (available online), based on the 2023 Survey of Adult Skills (PIAAC). [4] [5]

**What it measures:** Cross-sectional distributions of adults by educational attainment, numeracy proficiency, field of study and current occupation. OECD reports occupational concentration by field (for example, education graduates among teaching professionals) and occupational distribution by attainment/skills. This is a meaningful field–occupation alignment proxy, but it is not a direct overqualification rate, skill-shortage measure or graduate-specific mismatch measure; it is for adults generally. The 2026 A3 chapter notes the principal field associated with the respondent’s highest qualification and current occupation. PIAAC skills are measured, but employer-side training need is not.

**Coverage verified:** Reference year 2023 for the PIAAC cycle used in EAG 2026. It is a cross-sectional snapshot, not annual 2021–2026 series. The EAG A3 pages identify ISCO-08 occupations and PIAAC skill categories; the output is provided in EAG online tables/StatLink. Earlier PIAAC cycles are not treated as a continuous 2021–2026 series here.

**Classification/linkage:** ISCED 2011 attainment; ISCED-F 2013 field; ISCO-08 occupation (not SOC); PIAAC proficiency levels; country/year, age and sex where available. This is the only reviewed EAG table family with an occupation key, but it is aggregated and lacks graduate cohort/year-of-completion identifiers.

**Access:** EAG tables/StatLinks and PIAAC data infrastructure under PIAAC’s own access arrangements; EAG does not redistribute person-level microdata. Consult OECD PIAAC terms separately before using microdata. A3 chapter: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/how-does-educational-attainment-affect-participation-in-the-labour-market_b0fe0937.html

## Linkage design for education supply, labour demand and visa research

The strongest directly supported common keys are **country/reference area + reference year + ISCED 2011 level + ISCED-F 2013 field**. UOE flow counts can be linked to field-specific adult employment/unemployment/earnings only after confirming the same observation year, field aggregation, age group, denominator, mobility definition and national coverage. In many cases UOE graduate flows refer to year t while labour outcomes are rates among all working-age adults in year t or t−1; these are not outcomes for the same graduating cohort.

Occupation is not a standard dimension of the main EAG graduate, employment or earnings series. The A3 PIAAC special tables add ISCO-08 at reference year 2023, but they do not create an annual occupation series or identify recent graduates. There is no CIP or SOC key, and no OECD-provided translation to national degree majors, occupational codes or visa eligible-occupation lists in the reviewed EAG files. Visa selection variables (visa subclass, applications, approvals, admission criteria, post-study work/retention) are absent. International student status identifies mobility in education data, not a visa pathway.

## Classification, coverage and access notes

EAG’s education levels are based on **ISCED 2011**. UOE field-of-education codes shown by the current database (F00, F01–F10 and related groups) are **ISCED-F 2013**, not US CIP. Labour outcomes use highest educational attainment and labour-force categories; PIAAC occupation analysis uses **ISCO-08**, not SOC. Do not relabel ISCO as SOC or treat ISCED-F as a one-to-one CIP crosswalk. EAG Reader’s Guide cautions that series can change across editions due to annual historical revisions and methodological improvement; country-year coverage and flags must be retained. [1] [6]

Data Explorer supports public interactive tables/downloads and a public SDMX REST API (data query and structure query). EAG chapter StatLinks open the underlying chapter Excel file. EAG is an international aggregate indicator programme; its Data Explorer does not supply respondent-level or institution-level research microdata. Underlying surveys (e.g. LFS, PIAAC, AES, CVTS) may have their own separate national/OECD access rules, but those are not an EAG microdata entitlement. [1] [2]

The EAG editions are annual report vintages, not annual observations. As of December 2026, publication of EAG 2026 does **not** imply 2026 reference-year observations: the verified latest values range from 2025 for some labour-market and attainment measures, to 2024 for UOE student/field and international mobility statistics, 2024 for some earnings, and 2023 for tertiary finance. Missing or unverified years are not imputed in this note.

## Coverage gaps relevant to the PhD project

* **Overqualification / qualification mismatch:** no verified standard EAG Data Explorer series directly identifies overqualified workers or compares an individual’s qualification to occupation requirements. Field-to-occupation concentration in PIAAC is only a related aggregate alignment measure.
* **Skills mismatch / shortage:** no harmonised EAG annual country–field–occupation series measures shortages, skill gaps or employer demand for graduates. A3 PIAAC skill proficiency and occupation are cross-sectional, 2023 evidence, not a country-year shortage panel.
* **Training need:** Chapter A5 reports adult participation and selected source-specific training characteristics. It is not a standard employer-identified skills-needs measure and has no uniform annual coverage.
* **Visa selection:** EAG has inbound/outbound education mobility status but no visa eligibility, points, selection, approval or post-study labour-market retention variables.
* **Returns:** observed earnings premiums are present; a continuous comparable private/public IRR or NPV panel for 2021–2026 was not verified in the current EAG database review.

## References

[1]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/readers-guide_9d408eac.html "Readers Guide Education at a Glance 2026"
[2]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_RAW_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Number of enrolled students, graduates and new entrants by field of education"
[3]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_EMP_FIELD&df%5Bag%5D=OECD.EDU.IMEP "Employment rates of tertiary-educated adults by field of study"
[4]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/how-does-educational-attainment-affect-participation-in-the-labour-market_b0fe0937.html "How does educational attainment affect participation in the labour market"
[5]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/readers-guide_9d408eac.html "Readers Guide Education at a Glance 2026"
[6]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/readers-guide_9d408eac.html "Readers Guide Education at a Glance 2026"
[7]: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_DIST_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Distribution of enrolled students, new entrants and graduates by field of education"
[8]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_SHARE_INST&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Distribution of enrolled students and graduates by type of institution"
[9]: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_DISTR_EA&df%5Bag%5D=OECD.EDU.IMEP "Adults educational attainment distribution by age group and gender"
[10]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/to-what-level-have-adults-studied_b5466dac.html "To what level have adults studied"
[11]: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_TRANS&df%5Bag%5D=OECD.EDU.IMEP "Distribution of young adults education and work status"
[12]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_EMP&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Employment rates of adults by educational attainment age group and gender"
[13]: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_UNEMP&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Unemployment rates of adults by educational attainment age group and gender"
[14]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_UNEMPLOYED&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Share of unemployed adults among all adults by educational attainment"
[15]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_EMP_FIELD&df%5Bag%5D=OECD.EDU.IMEP "Employment rates of tertiary-educated adults by field of study"
[16]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_NEAC_UNEMP_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Unemployment rates of tertiary-educated adults by field of study"
[17]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_EARN_ALL&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Education and earnings full dataset"
[18]: https://data-explorer.oecd.org/vis?lc=en&df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_LSO_EA%40DF_LSO_EARN_FIELD&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Earnings differences by field of study among tertiary-educated workers"
[19]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/to-what-extent-do-adults-participate-in-education-and-training_f0527225.html "To what extent do adults participate in education and training"
[20]: https://www.oecd.org/content/dam/oecd/en/publications/reports/2026/09/education-at-a-glance-2026-sources-methodologies-and-technical-notes_77c77a1d/dcf64a14-en.pdf "Education at a Glance 2026 Sources Methodologies and Technical Notes"
[21]: https://data-explorer.oecd.org/vis?df%5Bds%5D=dsDisseminateFinalDMZ&df%5Bid%5D=DSD_EAG_UOE_NON_FIN_STUD%40DF_UOE_NF_NAT_MOB&df%5Bag%5D=OECD.EDU.IMEP&df%5Bvs%5D=1.0 "Share of national tertiary students enrolled abroad"
[22]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/what-is-the-profile-of-international-students-and-how-is-mobility-evolving_ad1fea9c.html "What is the profile of international students and how is mobility evolving"
[23]: https://www.oecd.org/en/publications/education-at-a-glance-2026_b4968bbc-en/full-report/how-is-tertiary-education-financed_0ea46018.html "How is tertiary education financed"
[24]: https://stat.link/h7ub2s "Education at a Glance 2026 Chapter C5 table data"
