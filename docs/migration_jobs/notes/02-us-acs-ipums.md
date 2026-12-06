# US ACS and IPUMS USA: immigration, labour markets, migration and linkage keys

**As-of date: 6 December 2026.** This note covers the U.S. Census Bureau’s American Community Survey (ACS) published estimates and public-use microdata, plus the IPUMS USA harmonized ACS extracts. ACS is a household/group-quarters survey, not a visa or work-permit administrative register. The most recently released one-year tables are for 2025; the latest released five-year estimates are 2020–2024. Census announced on 4 December 2026 that the 2021–2025 five-year release is being worked toward for January 2027, so it was not available on the as-of date. The Census Bureau’s 2025 one-year PUMS has not been released; its current PUMS page links data through 2024. [1] [2] [3] [4]

## What the source can and cannot measure

The ACS asks place of birth, citizenship and year of entry. “Foreign-born” means not a U.S. citizen at birth. It includes naturalized citizens, noncitizens, lawful permanent residents, temporary migrants, refugees/asylees and unauthorized migrants. “Noncitizen” is only one subset of foreign-born people; naturalized citizens are foreign-born too. People born in Puerto Rico and other U.S. territories are not classified as foreign-born under the ACS convention. ACS does not collect legal immigration status, visa category or work authorization, and it cannot separate unauthorized migrants or other legal-status groups. Thus ACS/IPUMS records must not be interpreted as visa-holder/work-permit counts. [5] [6]

ACS distinguishes (1) stocks of residents by birthplace/nativity/citizenship, (2) broad period-of-entry cohorts, and (3) recent internal/geographic mobility measured by residence one year before interview. Year of entry is not a count of annual admissions. The state-to-state flow tables include people whose prior residence was “abroad,” but do not identify the foreign country. The separate state-of-residence-by-place-of-birth tables pair a current U.S. state with state/country of birth; despite “flows” in the product title, they describe lifetime migration/birthplace stocks rather than the date or route of a migration event. [7] [8] [9]

For labour-market outcomes, the best published foreign-born/native-born contrast is S0501; the 1-year Selected Population Profile S0201 can provide topic indicators for selected country/region-of-birth groups subject to release thresholds. The 2023 Employment Status and Class of Worker package adds a useful one-off cross-tabulation by place of birth, occupation and industry. Standard detailed tables such as B23025, B24010–B24012 and B24030–B24032 contain labor-force, occupation, industry and occupation/industry earnings outcomes, but are not generally jointly tabulated with birthplace. PUMS/IPUMS enables researchers to create that joint breakdown. ACS does not contain a direct “overqualified” measure; an overqualification indicator must be constructed by matching education to occupation/skill requirements, with an explicit analytic definition. [10] [11] [12] [13]

## Dataset inventory

### 1. ACS 1-year estimates: nativity, birthplace and labour-market tables

**What it contains.** Annual aggregate person estimates and margins of error. Use S0501, *Selected Characteristics of the Native and Foreign-Born Populations*, for native/foreign-born employment, labour-force, occupation, industry and economic characteristics. Use the 1-year Selected Population Profile S0201 for broader economic and social characteristics of selected place-of-birth populations. Use B05001/B05002/B05003/B05005/B05006/B05007/B05008 for nativity, citizenship, birthplace and period-of-entry stocks. Use B23025 for overall employment status, B24010 for occupation, B24011/B24012 for median earnings by occupation, B24030 for industry and B24031/B24032 for median earnings by industry. B tables are not generally foreign-born cross-tabs; pair them with S0501/S0201 or use microdata. [10] [13] [14]

**Unit/frequency/geography.** Aggregate person estimates, percentages and margins of error; annual 12-month survey estimates. First published 1-year estimate year 2005; latest is 2025. The 2021–2026 analysis window has estimate years 2021, 2022, 2023, 2024 and 2025; no 2026 ACS estimates existed by 6 December 2026. 1-year estimates cover nation, states, D.C., Puerto Rico, congressional districts, metro/micro areas, and counties/places at population 65,000+; individual table availability can impose additional universe/population thresholds. Current ACS data can be searched/downloaded in data.census.gov and queried via the Census API; 2025 API queries require an API key. [1] [15]

**Classification and keys.** Occupation is a Census occupational classification crosswalked to SOC, not ISCO-08; ACS tables for 2021–2025 use the 2018 SOC-derived Census occupation classification. Industry is a Census classification derived from NAICS: the 2017 NAICS-derived scheme applies through 2022; the 2022 NAICS-derived list is used from 2023. Table geography/year, birthplace categories (country/region where available), nativity/citizenship, entry period, occupation and industry are potential linkage keys. The 2025 B05005/B05007 entry cohort includes a “2020 or later” category, not a precise annual inflow count. [14] [16] [17]

**Labour/visa content.** Explicit employment and unemployment rates, occupation, industry, earnings and some income/work indicators appear in S0501/S0201, with degree of detail varying by table and population group. No direct visa/work-permit/legal-status content; no direct overqualification measure. Country-of-birth groups can support an origin country-year stock panel if country labels are harmonized to stable country codes; this is not a visa series or origin-destination flow series. [5] [13] [14]

**Direct links.** [2025 ACS 1-year API product and variable changes](https://www.census.gov/data/developers/data-sets/acs-1year.html); [ACS tables guide](https://www.census.gov/programs-surveys/acs/data/data-tables.html); [data.census.gov S0501 2025](https://data.census.gov/table/ACSST1Y2025.S0501); [2025 API group B05007](https://api.census.gov/data/2025/acs/acs1/groups/B05007.html); [2025 API geography listing](https://api.census.gov/data/2025/acs/acs1/geography.html).

### 2. ACS 5-year estimates: nativity, birthplace and labour-market tables

**What it contains.** The five-year survey estimates offer the same relevant detailed/subject/profile table types over a pooled 60-month collection period. Use S0501 and relevant B05001–B05008 tables for native/foreign-born comparisons and immigrant stock/entry cohorts; detailed labor tables include B23025, B24010–B24012, B24030–B24032 and related B/C tables. ACS 5-year tables support small geographies and are suitable for state, metro, county, place, tract and block-group work where published. The estimate is a period average over five years, not a point-in-time count or annual flow. [18] [19]

**Unit/frequency/geography.** Aggregate person estimates, percentages and margins of error, released annually as overlapping five-year periods. The 5-year estimate series begins with 2005–2009 (release year 2009); latest available is 2020–2024 (release year 2024). Available estimate vintages relevant to 2021–2026 are release years 2021, 2022, 2023 and 2024, covering 2017–2021, 2018–2022, 2019–2023 and 2020–2024 respectively. The 2021–2025 file was not yet released as of 6 December; Census stated it was targeting January 2027. Five-year estimates are available down to block groups for detailed tables and down to tracts for most subject/profile tables. Access: data.census.gov, Census API and Summary File; API queries require a key under current Census API guidance. [2] [3] [18] [19]

**Classification, linkage and limits.** Same Census/SOC-derived occupation and NAICS-derived industry classifiers as the corresponding survey years; within the pooled samples, categories and geography vintages may be harmonized by Census to the release vintage. Link by estimate vintage, geography, birthplace/nativity/citizenship and occupation/industry where a table supports those dimensions. These tables are survey stocks/period estimates, not migration or visa admissions. No direct overqualification measure. [16] [17] [18]

**Breaks/cautions.** The 2020–2024 period includes 2020, when Census used entropy-balance methods in response to nonresponse bias and changed weighting for five-year files containing 2020; Census urges caution when comparing these estimates with earlier nonoverlapping periods. The 2020–2024 release also uses population controls informed by the 2020 Census. A processing error in 2022 residence-one-year-ago data was corrected for the 2020–2024 five-year estimates. [20] [21]

**Direct links.** [ACS 5-year API product page](https://www.census.gov/data/developers/data-sets/acs-5year.html); [2020–2024 five-year data release and comparison guidance](https://www.census.gov/programs-surveys/acs/news/updates.html); [2024 comparison guidance](https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data/2024.html).

### 3. ACS Selected Population Profiles (S0201/S0201PR), 1-year

**What it contains.** Profiles iterate broad ACS demographic, social and economic characteristics across eligible race, ethnicity, ancestry and place-of-birth groups. For immigrant-origin labor analysis, S0201 can provide employment status and unemployment rates, occupation, industry and earnings indicators for country/region-of-birth groups, not just the aggregate foreign-born group. When iterated for a foreign birthplace, its population universe is foreign-born; persons born at sea are excluded. It is a profile of resident stocks by origin, not a flow. [10] [14]

**Unit/frequency/geography.** Aggregate people/percentages; annual 1-year product. ACS 1-year profiles began in 2005; 2025 is the latest released. For 2021–2026, data years actually available are 2021–2025. Available only in the 1-year release; 65,000 estimated subgroup threshold applies, and geography/subpopulation thresholds and availability have changed. Since the 2025 ACS, the additional total-population geography threshold for selected population profiles was removed; previously, 2007–2024 generally required geographic population of 500,000 in addition to the subgroup threshold. Nation, state, metro/micro and other 1-year geographies may appear when thresholds are satisfied. Access: data.census.gov or Census API. [1] [10] [15]

**Classification/linkage/jobs.** Occupation categories are Census codes aligned to SOC; industry categories are Census classifications based on NAICS. Key dimensions include POPGROUP (profile population group), residence geography, survey year, birthplace group, labor force/employment/unemployment, occupation, industry and income/earnings. Explicit labor-market outcomes; no visa category, legal status or direct overqualification field. To link GDP, use birthplace origin code/group × survey year; country-to-country migration destinations are unavailable. [13] [14] [16]

**Direct links.** [2025 S0201 table on data.census.gov](https://data.census.gov/table/ACSSPP1Y2025.S0201); [2025 S0201 API variables](https://api.census.gov/data/2025/acs/acs1/spp/variables.html); [Census product/availability guidance](https://www.census.gov/programs-surveys/acs/data/data-tables.html).

### 4. ACS nativity subject table S0501

**What it contains.** *Selected Characteristics of the Native and Foreign-Born Populations* presents a direct native-versus-foreign-born profile, including labor-force and employment characteristics, occupation, industry and economic measures. This is a useful published contrast, but does not split foreign-born people into all individual birthplace countries. Use S0201 or microdata for origin-specific outcomes. It is a resident-stock survey table, not admissions or flows. [5] [13] [22]

**Unit/frequency/geography.** Aggregate person estimates/percentages and margins of error; annual ACS one-year and five-year subject table releases. ACS subject-table series began with 2005 1-year estimates and 2009 5-year estimates; latest one-year is 2025 and latest five-year is 2020–2024 (release year 2024). Thus 2021–2025 are the available one-year estimates; for five-year vintages, release years 2021–2024 are available. The geography/population threshold depends on one-year versus five-year release. Access through data.census.gov, API and Summary File as applicable. [1] [2] [18] [22]

**Classification/linkage/jobs.** Broad Census occupation categories derived from SOC and industry categories derived from NAICS. Key variables are nativity (native/foreign-born), age/sex/education, employment and unemployment, occupation/industry and income/earnings. Jobs content: explicit, but only a native/foreign-born split in this product; no individual country of birth, visa category or direct overqualification measure. [13] [16] [17] [22]

**Direct links.** [S0501 2025 one-year table](https://data.census.gov/table/ACSST1Y2025.S0501); [ACS foreign-born data table guide](https://www.census.gov/topics/population/foreign-born/data/tables/acs-tables.html); [ACS tables directory](https://www.census.gov/programs-surveys/acs/data/data-tables.html).

### 5. ACS Employment Status and Class of Worker package (2023 ACS 1-year)

**What it contains.** A special nine-table package based on 2023 ACS 1-year data and released 13 March 2025. Its nine tables cross employment status and class of worker with: (1) race/ethnicity, education and sex; (2) age and sex; (3) full-time/year-round work and sex; (4) place of birth and sex; (5) occupation; (6) industry; (7) field of degree; (8) income percentile and sex; and (9) selected CBSAs. It covers the civilian labor force (employed and unemployed) and classifies private-sector, government and self-employed workers. It is the most explicit Census aggregate bridge here between birthplace and labor force/class of worker, but it is one data-year package rather than a continuously available annual series. The “place of birth” table does not equate birthplace with citizenship or visa category. [11] [12]

**Unit/frequency/geography.** Aggregate person estimates; one-time 2023 survey year (package release year 2025); states and selected metropolitan/CBSAs as applicable by table. Earliest/latest survey year 2023; in-window survey year 2023 only. Table files are downloadable from the Census package page. [11]

**Classification/linkage/jobs.** Employment status/class of worker; Census occupation code (SOC-derived) and Census industry code (NAICS-derived); country/birthplace detail depends on table. Explicit jobs content includes employed/unemployed and class of worker, occupation, industry and income percentile. Key links: survey year, place-of-birth category, sex, occupation, industry, income percentile and selected CBSA. No overqualification measure, work authorization or visa category. [11] [12] [16] [17]

**Direct links.** [Census package with all nine downloadable tables](https://www.census.gov/data/tables/2025/demo/labor-force/cow-employment-characteristics.html); [Census announcement describing cross-tabs and universe](https://www.census.gov/newsroom/press-releases/2025/employment-status-class-of-worker.html).

### 6. ACS State of Residence by Place of Birth tables (1-year)

**What it contains.** Annual tabulations of current state of residence (including D.C. and Puerto Rico) crossed by state of birth for U.S.-born respondents or foreign country of birth for foreign-born respondents. This is a current-residence-by-birthplace stock/lifetime-migration matrix, not a recent annual immigration event or origin-destination flow. It is useful for state × birthplace country counts and origin-country-year stock linkages, but not visa, employment, or labor-force flow analysis. [7] [8]

**Unit/frequency/geography.** Person counts/estimates; annual ACS 1-year table package. First year 2010; latest verified table 2024. Available in the analysis window: 2021, 2022, 2023 and 2024; the official page did not list a 2025 table as of 6 December 2026. Geography: U.S. states plus D.C. and Puerto Rico, crossed with U.S. state/country-of-birth categories. Downloadable Excel files from Census. [8]

**Classification/linkage/jobs.** Not applicable (no occupational/industry classification). Jobs content: none. Key linkage: destination/current state × birthplace origin code × ACS year. No occupation, industry or visa category. [7] [8]

**Direct links.** [ACS state-of-residence by place-of-birth series and 2010–2024 spreadsheets](https://www.census.gov/data/tables/time-series/demo/geographic-mobility/state-of-residence-place-of-birth-acs.html); [Census guidance on lifetime migration and availability](https://www.census.gov/topics/population/migration/guidance/state-to-state-migration-flows.html).

### 7. ACS State-to-State Migration Flows (1-year)

**What it contains.** Counts of people age one or older by current state and state of residence one year before the survey, including D.C. and Puerto Rico. The tables include migration to the United States from abroad as an origin category, but do not name the foreign country. This is an annual survey estimate of recent geographic movers, not an administrative visa/admission record; it does not identify legal status or provide labor-market outcomes in the published flow matrix. [9] [23]

**Unit/frequency/geography.** Person flow estimates; annual 1-year ACS. True first full ACS year 2005; latest posted/reviewed tables 2024. Verified years in 2021–2026 window: 2021, 2022, 2023, 2024; 2020 is absent from the regular downloadable sequence, and the 2025 state-flow table was not listed on the official page as of the as-of date. Geographic key is prior-residence state/abroad → current-residence state/DC/Puerto Rico. Annual table files are downloadable as Excel from Census. [9]

**Classification/linkage/jobs.** Not applicable. Jobs content: none in the core flow table. Linkage is origin-destination geography × ACS year; for foreign arrivals, the origin key is only “abroad,” not country. No occupation, industry, visa category or country-year origin GDP linkage. [9] [23]

**Comparability caveat.** Census identified a processing error in the 2022 flow tables involving Connecticut as current/previous residence; do not compare Connecticut’s 2022 estimates with other years, and use caution for other states/Puerto Rico. It was corrected for the 2023 flow release. [9]

**Direct links.** [Census State-to-State Migration Flows, definitions and yearly files](https://www.census.gov/data/tables/time-series/demo/geographic-mobility/state-to-state-migration.html); [Census migration series guidance](https://www.census.gov/topics/population/migration/guidance/state-to-state-migration-flows.html).

### 8. ACS State-to-County Migration Flows (five-year)

**What it contains.** Five-year period estimates crossing current county with state of residence one year before survey, including D.C. and Puerto Rico. The published product began with 2017–2021 (release year 2021) and the next currently available is 2018–2022 (release year 2022). It records recent internal mobility between state-origin geographies and destination counties; it does not report country of birth of international arrivals or visa classes. The product is not a clean annual flow count because five years of interviews are pooled. [24] [25]

**Unit/frequency/geography.** Person flow estimates; released by five-year period, with only two verified vintages available in this series. Earliest survey window 2017–2021; latest window 2018–2022. Analysis-window release vintages are 2021 and 2022 only. Origin geography is state/DC/Puerto Rico of residence 1 year ago; destination geography is current county. Bulk Excel and text files plus documentation are linked by Census. [24]

**Classification/linkage/jobs.** Not applicable. Jobs content: none in the state-to-county base file. Key linkage: prior-residence state/DC/Puerto Rico → current county × five-year period. No birthplace-country key, occupation, industry or visa category; not suitable for origin-country GDP linkage. [24] [25]

**Comparability caveat.** The 2018–2022 product suppressed Connecticut migration to/from other states or Puerto Rico; Census advises caution in comparing it to prior periods. [24]

**Direct link.** [Census State-to-County Migration Flows, file downloads and documentation](https://www.census.gov/data/tables/time-series/demo/geographic-mobility/state-to-county-migration.html).

### 9. Census ACS Public Use Microdata Sample (PUMS), 1-year

**What it contains.** Individual person and household records (including group quarters) from the ACS, disclosure-protected. Researchers can estimate labor outcomes jointly by birthplace, citizenship, year of entry, state/PUMA, education, occupation, industry, earnings and work hours. Core person variables include BPL (birthplace), CIT (citizenship), YRIMMIG (year entered), ESR/ESR-derived employment status, OCCP (occupation), INDP (industry), WAGP (wage/salary), WKHP (usual hours), WKW (weeks worked), SCHL (education) and person weights. Census occupation and industry are not ISCO/NAICS establishment codes without crosswalking. [26] [27] [28]

**Unit/frequency/geography.** Person/housing-unit records; annual sample. PUMS starts in 2005 for annual ACS release (ACS survey was piloted earlier); latest released 1-year file 2024. The PUMS documentation/access pages listed 2021, 2022, 2023 and 2024; no 2025 PUMS was listed as of 6 December 2026. Geography is nation/state/PUMA (minimum population 100,000) and Puerto Rico where applicable; metro areas are not detailed respondent-level CBSAs. Census access: FTP CSV/SAS, Census Microdata API and data.census.gov MDAT. [26] [27] [29]

**Classification and limitations.** ACS occupation is a Census occupation-code system based on SOC. The 2018 SOC-derived occupation code list applies in this study period. Industry classification changed from the 2017 NAICS-derived Census list to the 2022 NAICS-derived list beginning in ACS 2023. Earnings are past-12-month reports, not a uniform calendar-year wage; usual weekly hours relate to the prior 12 months. Occupation/industry refer to the main/current or most recent job within the prior five years, so they need not describe the exact job generating all reported earnings. Earnings are top-coded and inflation adjustment is needed for comparisons. No direct visa or work-authorization variable and no direct overqualification measure. [16] [17] [27] [28]

**Direct links.** [PUMS access/download page](https://www.census.gov/programs-surveys/acs/microdata/access.html); [PUMS documentation by year](https://www.census.gov/programs-surveys/acs/microdata/documentation.html); [PUMS landing page](https://www.census.gov/programs-surveys/acs/microdata.html).

### 10. Census ACS Public Use Microdata Sample (PUMS), 5-year

**What it contains.** Five pooled annual PUMS samples with the same person-level ACS content and custom-tabulation potential as 1-year PUMS; designed for more precision/smaller geographies. The current five-year file combines 2020–2024 person records. Pooled years are identifiable in the 5-year file, but observations are not independent annual estimates. Use person weights and correct multi-year estimation procedures. [26] [27] [30]

**Unit/frequency/geography.** Person/housing-unit records; released annually as a five-year pooled file. First PUMS pool 2005–2009; latest released file 2020–2024. Available five-year release vintages in 2021–2026 are 2017–2021, 2018–2022, 2019–2023 and 2020–2024; Census indicated 2021–2025 was targeted for January 2027, not available on the as-of date. Nation/state/PUMA and Puerto Rico, with PUMA as smallest public geography. FTP, data.census.gov MDAT and Census Microdata API access. [2] [3] [26] [27] [30]

**Classification/linkage/jobs.** Same variables and classification changes described under ACS 1-year PUMS. Explicit labor outcomes/proxies are employment status, occupation, industry, wages, usual hours/weeks and education; overqualification can be constructed but is not supplied. Link on survey year/period, birthplace, citizenship, entry year, state/PUMA, occupation, industry and weights. No visa category or country-specific international destination. [27] [28] [30]

**Comparability caveat.** The pooled 2020–2024 PUMS sample includes 2020 ACS pandemic weighting adjustments; treat precision/comparison carefully. [20] [30]

**Direct links.** [Census PUMS access page](https://www.census.gov/programs-surveys/acs/microdata/access.html); [2024 PUMS documentation](https://www.census.gov/programs-surveys/acs/microdata/documentation.2024.html); [Census microdata API product directory](https://www.census.gov/data/developers/data-sets/census-microdata-api.html).

### 11. IPUMS USA harmonized ACS microdata (one- and five-year samples)

**What it contains.** IPUMS USA provides harmonized extracts of ACS samples, with detailed documentation and consistent person-level variables. For the requested questions, key variables include BPL (birthplace), CITIZEN (naturalized/noncitizen among foreign-born), YRIMMIG (year entered the United States), EMPSTAT/LABFORCE, OCC, IND, INCWAGE, UHRSWORK, WKSWORK2/WORKEDYR, EDUC, YEAR/MULTYEAR, STATEFIP, PUMA and METRO. ACS microdata are listed by IPUMS from 2000 onward; annual samples are available through 2024, and five-year pools through 2020–2024. IPUMS reported no announced release date for the 2025 ACS 1-year PUMS, and its sample inventory ended at 2024 when checked. [31] [32] [33] [34] [35]

**Unit/frequency/geography.** Person microdata; annual 1-year extracts and pooled five-year ACS extracts. Earliest ACS sample in IPUMS is 2000; latest available survey-year sample 2024. For the analysis window, annual survey years 2021–2024 are available; 2025 not yet on IPUMS. Geography: state and PUMA (minimum 100,000 population). METRO indicates metro/nonmetro and central/principal-city status where determinable; it may be mixed/indeterminable because it is inferred from PUMAs and is not a respondent-level CBSA identifier. PUMA boundaries change decennially (2010 PUMAs through survey year 2021; 2020 PUMAs from 2022 onward), and pooled extracts may harmonize PUMA vintages. IPUMS Online Data Analysis is available; custom extracts require free registration/login and are generated for download. [32] [33] [34] [35]

**Classification/linkage/jobs.** OCC is a Census occupational code, not ISCO-08; IND is Census industry code, not a uniform NAICS establishment code. Census updates the industry classification beginning 2023. IPUMS harmonizes variable names/labels but warns that code meaning and detail change across years; pooled occupation/industry codes use the release-year vintage. BPL groups/country labels can form origin × survey-year stock keys after user country-code harmonization; state/PUMA are domestic location keys; OCC/IND are occupation/industry keys. Explicit labor outcomes/proxies include employment, unemployment, occupation, industry, wage/salary income, usual hours and weeks worked. There is no direct legal status, visa, work permit or direct overqualification measure. [27] [28] [33] [34] [35]

**Breaks/measurement.** Citizenship is only asked of, and categorized for, foreign-born people in ACS microdata; do not classify all noncitizens as foreign-born or vice versa. BPL is native state/territory or foreign country; political borders and country coding change, and birthplace general/detailed codes have varying specificity. YRIMMIG represents arrival year but categories prior to 1935 are collapsed; IPUMS documents changing bins for arrival before 2023 versus 2023 onward. Earnings are dollars for a past-12-month reference period and require inflation adjustment; ACS annual interview timing means those reports do not line up perfectly with calendar years. METRO/metro area definitions change; ACS microdata cannot directly provide a consistent CBSA panel without external geography crosswalks. [27] [28] [34] [35]

**Access conditions.** Documentation and analysis tools are free. Individual custom extracts require registration and login; IPUMS terms prohibit redistributing the data without permission (with limited publication-subset exception) and require appropriate citation and bibliography notification. Cite the underlying Census Bureau source as well as IPUMS. [31] [36] [37]

**Direct links.** [IPUMS USA landing page and ACS coverage](https://usa.ipums.org/usa/); [IPUMS samples list](https://usa.ipums.org/usa/sampdesc.shtml); [extract variable catalog](https://usa.ipums.org/usa-action/variables/group); [BPL documentation](https://usa.ipums.org/usa-action/variables/bpl); [CITIZEN documentation](https://usa.ipums.org/usa-action/variables/citizen); [YRIMMIG documentation](https://usa.ipums.org/usa-action/variables/yrimmig); [EMPSTAT documentation](https://usa.ipums.org/usa-action/variables/empstat); [OCC documentation](https://usa.ipums.org/usa-action/variables/occ); [IND documentation](https://usa.ipums.org/usa-action/variables/ind); [INCWAGE documentation](https://usa.ipums.org/usa-action/variables/incwage); [UHRSWORK documentation](https://usa.ipums.org/usa-action/variables/uhrswork); [PUMA documentation](https://usa.ipums.org/usa-action/variables/puma); [METRO documentation](https://usa.ipums.org/usa-action/variables/metro).

## Linkage design for country-year and origin-destination analysis

For country-of-birth stocks, construct a panel from survey year × harmonized birthplace code × residence geography. Use Census S0201 place-of-birth groups for selected origins, B05006/B05007 or IPUMS BPL for broader origin-country detail, and B05005/YRIMMIG for arrival cohorts. Pair origin-country/year stocks with GDP or economic-change series using a documented country-code concordance and a stated reference year. A survey estimate in year *t* is a stock of residents; it is not the number admitted in *t*. Entry-year cohorts are broad for published tables and exact only in microdata for recent periods, with older-year bins collapsed. [5] [14] [28]

For domestic mobility, ACS state-to-state offers previous-state → current-state, and state-to-county offers previous-state → current-county. Neither yields a foreign country of origin; “abroad” is an undifferentiated origin. The state-of-residence by birthplace series provides destination-state × origin-country/state, but it is a stock/lifetime-migration matrix, not a flow matrix. Metro areas can be used with aggregate 1-year ACS tables; PUMS/IPUMS metro is limited to metro status/principal-city classification and PUMA crosswalk approximations, not clean person-level CBSA identifiers. No ACS/IPUMS product listed here supplies visa category or permits direct country-of-origin × destination × visa × year analysis. [8] [9] [24] [29] [34]

## Research design cautions

- Use sampling errors/margins of error and person weights. Do not compare 1-year and 5-year estimates as if they had the same reference period or precision; 5-year estimates smooth change across five years. [18] [19]
- The pandemic-era 2020 1-year ACS estimates were experimental; five-year datasets containing 2020 use modified weighting. Be cautious with 2016–2020 and 2020–2024 comparisons. [20] [21]
- 2022 state-to-state migration flows have a Connecticut data-processing problem; revised for 2023. The 2018–2022 state-to-county series suppresses estimates involving Connecticut. [9] [24]
- Census occupation codes are SOC-derived, not literal SOC or ISCO-08. For 2021–2025 ACS, occupation is derived from 2018 SOC; industry changes from 2017 NAICS-derived Census categories through 2022 to 2022 NAICS-derived categories from 2023. Crosswalk before occupational/industry time-series analysis. [16] [17]
- Published ACS year-of-entry tables use grouped periods and cannot identify an annual entry flow. Country of birth is not last country of residence or citizenship nationality. [5] [14]
- Occupation and industry describe a current/most recent job within the last five years, whereas reported earnings and hours can refer to the preceding 12 months and may include jobs beyond the reported primary job. ACS earnings are not hourly wages; derive hourly measures carefully and adjust for inflation. [27] [28]
- IPUMS harmonization helps across samples but does not remove breaks in the original Census classifications, geography definitions or country-code meaning. PUMA and metropolitan area definitions shift, so use boundary crosswalks for metro comparisons. [33] [34] [35]

## References

[1]: https://www.census.gov/data/developers/data-sets/acs-1year.html "American Community Survey 1-Year Data"
[2]: https://www.census.gov/data/developers/data-sets/acs-5year.html "American Community Survey 5-Year Data"
[3]: https://www.census.gov/newsroom/press-releases/2026/statement-on-2021-2025-acs-5-year.html "Statement on 2021-2025 ACS 5-Year Estimates"
[4]: https://www.census.gov/programs-surveys/acs/microdata/access.html "ACS PUMS Access"
[5]: https://www.census.gov/topics/population/foreign-born/about.html "About the Foreign-Born Population"
[6]: https://www.census.gov/acs/www/about/why-we-ask-each-question/citizenship/ "Place of Birth, Citizenship, Year of Entry"
[7]: https://www.census.gov/topics/population/migration/guidance/state-to-state-migration-flows.html "State-to-State Migration Flows Guidance"
[8]: https://www.census.gov/data/tables/time-series/demo/geographic-mobility/state-of-residence-place-of-birth-acs.html "State of Residence by Place of Birth Flows"
[9]: https://www.census.gov/data/tables/time-series/demo/geographic-mobility/state-to-state-migration.html "State-to-State Migration Tables"
[10]: https://www.census.gov/programs-surveys/acs/data/data-tables.html "American Community Survey Data Tables"
[11]: https://www.census.gov/data/tables/2025/demo/labor-force/cow-employment-characteristics.html "Employment Status and Class of Worker Table Package"
[12]: https://www.census.gov/newsroom/press-releases/2025/employment-status-class-of-worker.html "Employment Status and Class of Worker Package Announcement"
[13]: https://data.census.gov/table/ACSST1Y2025.S0501 "Selected Characteristics of the Native and Foreign-Born Populations"
[14]: https://api.census.gov/data/2025/acs/acs1/groups/B05007.html "2025 ACS Place of Birth by Year of Entry by Citizenship Status"
[15]: https://www.census.gov/programs-surveys/acs/guidance/estimates.html "Using 1-Year or 5-Year ACS Data"
[16]: https://www.census.gov/topics/employment/industry-occupation/about/occupation.html "About Occupation"
[17]: https://www.census.gov/topics/employment/industry-occupation/guidance/code-lists.html "Industry and Occupation Code Lists and Crosswalks"
[18]: https://www.census.gov/programs-surveys/acs/news/updates.html "ACS Updates and Release Information"
[19]: https://api.census.gov/data/2025/acs/acs1.html "2025 ACS API Dataset Catalog"
[20]: https://www.census.gov/programs-surveys/acs/technical-documentation/user-notes/2022-03.html "Modifications to 5-Year Estimation with 2020 Data"
[21]: https://www.census.gov/programs-surveys/acs/guidance/comparing-acs-data/2024.html "Comparing 2024 ACS Data"
[22]: https://data.census.gov/table/ACSST1Y2025.S0501 "2025 ACS Table S0501"
[23]: https://www.census.gov/topics/population/migration/guidance/state-to-state-migration-flows.html "ACS and PRCS Migration Product Guidance"
[24]: https://www.census.gov/data/tables/time-series/demo/geographic-mobility/state-to-county-migration.html "State-to-County Migration Flows"
[25]: https://www.census.gov/data/developers/data-sets/acs-migration-flows.html "ACS Migration Flow Files"
[26]: https://www.census.gov/programs-surveys/acs/microdata.html "Public Use Microdata Sample"
[27]: https://www.census.gov/programs-surveys/acs/microdata/documentation.html "ACS PUMS Documentation"
[28]: https://www.census.gov/topics/employment/industry-occupation/about/industry.html "About Industry"
[29]: https://www.census.gov/programs-surveys/acs/microdata/access.html "ACS PUMS Data Access"
[30]: https://usa.ipums.org/usa/sampdesc.shtml "IPUMS USA Sample Descriptions"
[31]: https://usa.ipums.org/usa/ "IPUMS USA"
[32]: https://usa.ipums.org/usa-action/variables/group "IPUMS USA Variable and Extract Catalog"
[33]: https://usa.ipums.org/usa-action/faq "IPUMS USA Frequently Asked Questions"
[34]: https://usa.ipums.org/usa-action/variables/metro "METRO: Metropolitan Status"
[35]: https://usa.ipums.org/usa-action/variables/puma "PUMA: Public Use Microdata Area"
[36]: https://usa.ipums.org/usa/terms.shtml "IPUMS USA Terms of Use"
[37]: https://usa.ipums.org/usa/cite.shtml "Citation of IPUMS USA"
