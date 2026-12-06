# World Bank EdStats and WDI: education supply, learning and labour indicators

**As-of date: 6 December 2026.** This note maps the World Bank’s Education Statistics (EdStats) database and the education- and education-linked labour indicators in the World Development Indicators (WDI). The EdStats catalogue describes an annual national database covering 1969–2099 and over 4,000 internationally comparable indicators; its 2099 endpoint includes projections, not observed education outcomes. The portal warns that it is being revamped and that some indicators may not be current. EdStats is a collection of indicator series, not a person-level graduate or worker file. [1] [2]

## Findings for education-to-work linkage

EdStats has useful country-year education indicators, but the central “supply of graduates by field” measure is not an annual count of graduates. The tertiary field-of-study indicators report the **percentage share** of tertiary graduates in broad subject fields, usually tertiary levels 5–8. The API’s global observed range for these field series ends in 2020; no 2021–2026 values were returned for the representative UIS field series. Do not interpret enrolment as completion or graduate flow. [3]

The current WDI offers enrolment, attainment and expenditure series, with at least some values through 2025. WDI attainment is generally a population stock—often a cumulative percentage of people aged 25 and over who have completed a threshold level—not an annual graduate flow. WDI’s education-linked labour coverage is materially narrower than a graduate-outcomes dataset: it has unemployment and labour-force indicators by broad education tier, but no field-specific employment, graduate earnings, occupation, overqualification, skills-mismatch or visa-selection measure. The World Bank indicator catalogue search found no WDI indicator names for mismatch, overqualification, occupation, earnings or underemployment; the education-linked labour series are chiefly ILO-derived basic/intermediate/advanced education categories. [5] [6] [11]

## Dataset and series records

### 1. EdStats / UIS tertiary graduates by field of study

**What it measures.** Shares of all tertiary graduates completing programmes in broad subject groups. Example API series include agriculture/forestry/fisheries/veterinary (`SE.TER.GRAD.AG.ZS`), education (`SE.TER.GRAD.ED.ZS`), engineering/manufacturing/construction (`SE.TER.GRAD.EN.ZS`), health/welfare (`SE.TER.GRAD.HL.ZS`), arts/humanities (`SE.TER.GRAD.HU.ZS`), natural sciences/mathematics/statistics (`SE.TER.GRAD.SC.ZS`), social sciences/journalism/information (`SE.TER.GRAD.SS.ZS`), services (`SE.TER.GRAD.SV.ZS`), and unspecified fields (`SE.TER.GRAD.OT.ZS`). Additional UIS series identify Business/Administration/Law (`UIS.FOSGP.5T8.F400`), ICT (`UIS.FOSGP.5T8.F600`), STEM (`UIS.FOSGP.5T8.F500600700`) and non-STEM (`UIS.FOSGP.5T8.FNON500600700`). The UIS API metadata defines the business series as a share of all tertiary graduates who completed those programmes in the reference year. These are **field shares**, not the number of people graduating; the source does not provide a reliable annual absolute headcount of tertiary graduates by field in these series. [3]

**Unit, geography and frequency.** Country-year percentage of tertiary graduates; annual reference-year series, with irregular reporting by country. National coverage varies. For the `5T8` UIS field series, the level grouping denotes tertiary ISCED levels 5–8. Subject areas align to broad ISCED-F 2013 field groupings, not CIP or SOC. ISCED-F 2013 complements ISCED 2011, which classifies education programmes and qualifications by level. Older observations may have country-specific reporting/classification changes; EdStats does not present one universal break date or a complete crosswalk in the indicator API. [3] [4]

**Observed range and analysis window.** API observations across countries for the field-of-study share series begin in 1998 and end in 2020; no observations were returned for 2021–2026. Actual first and last years vary by country and field. [3]

**Variables and linkage.** Key variables are country/economy, year, field code, tertiary-level group, percentage share, and—where the series includes it—sex. Use country-year plus field of study and tertiary education level as the linkage keys. These data do not provide occupation, employer, wages, employment status or visa category.

**Access and citation.** Public country-level indicators are available in EdStats DataBank, through the World Bank Indicators API, and as catalogue downloads; no authentication is required for the Indicators API. No researcher microdata are attached to these aggregates. [1] [12]

### 2. WDI tertiary enrolment (not graduate completion)

**What it measures.** `SE.TER.ENRR` and its female/male variants measure gross tertiary enrolment: total enrolment regardless of age divided by the population of the official age group for tertiary education. It is a participation/enrolment measure, not the number of completers or graduates. WDI series use UNESCO Institute for Statistics (UIS) data. [6]

**Unit, geography and frequency.** Annual country-year gross enrolment ratio, percent; countries and territories with reporting. Tertiary education is classified by education level, with level coverage depending on the UIS country mapping; no field-of-study detail is attached. ISCED level rather than CIP/SOC is the applicable education classification. [4] [6]

**Observed range and analysis window.** The API returns global non-null observations from 1970 through 2025 for `SE.TER.ENRR`; observed years in the analysis window are 2021, 2022, 2023, 2024 and 2025. No 2026 observation was present as of the check date. Country coverage and final observation year vary. [6]

**Variables and linkage.** Indicator code/name, country/economy, year, sex variant and gross enrolment ratio. Link by country-year and, where useful, education level and sex; there is no field-of-study or occupation key. [6]

### 3. EdStats private-institution enrolment shares

**What it measures.** EdStats includes enrolment shares in private institutions, including tertiary (`SE.TER.PRIV.ZS`) and other school-level series such as `UIS.PRP.0`, `.01`, `.2`, `.3` and `.4`. The tertiary definition concerns students enrolled in institutions not operated by a public authority but controlled and managed by a private body, whether for profit or not. It distinguishes provider ownership/control, not the student’s funding source. [7]

**Unit, geography and frequency.** Country-year percentage of enrolment in private institutions; annual/irregular reporting by country and education level. Classification is by education level (ISCED-aligned); no field-of-study, CIP or SOC code. [7]

**Observed range and analysis window.** For `SE.TER.PRIV.ZS`, the API’s global non-null range is 1998–2020, with no 2021–2026 observations. Other level-specific private-share series have their own coverage and should not be assigned the tertiary series’ dates without checking their codes individually. [7]

**Variables and linkage.** Country/economy, year, education level, private-institution enrolment share, and sex where a series variant exists. Link by country-year and level; no occupation key. It is not an enrolment headcount or graduate-output series.

### 4. WDI educational attainment (population stock)

**What it measures.** WDI/UIS attainment indicators include cumulative attainment among the population aged 25 and over, such as `SE.TER.CUAT.BA.ZS` (at least Bachelor’s or equivalent), `SE.TER.CUAT.MS.ZS` (at least Master’s or equivalent), `SE.TER.CUAT.DO.ZS` (Doctoral or equivalent), `SE.TER.CUAT.ST.ZS` (at least short-cycle tertiary), and upper-secondary/post-secondary thresholds (`SE.SEC.CUAT.UP.ZS`, `SE.SEC.CUAT.PO.ZS`). These measure an accumulated **stock** of residents with a qualification, not the flow of newly graduating students. [6]

**Unit, geography and frequency.** Country-year cumulative percentage of the population 25+, with sex-specific variants in many series; annual series with irregular UIS reporting. Education-level groupings align to ISCED; attainment data do not contain a field-of-study classification. They have no CIP or SOC occupation code. [4] [6]

**Observed range and analysis window.** The representative Bachelor’s-or-equivalent attainment series `SE.TER.CUAT.BA.ZS` has non-null global observations from 1970 to 2024; its observed analysis-window years are 2021–2024. Other thresholds and countries may differ; do not treat 2024 as a guaranteed common endpoint for every attainment code. [6]

**Variables and linkage.** Country/economy, year, age universe (25+), threshold/education level, sex and cumulative share. Link by country-year and education level. Attainment is potentially useful as a resident-workforce stock proxy, not as a field-specific supply count.

### 5. WDI public education expenditure

**What it measures.** `SE.XPD.TOTL.GD.ZS` is general government expenditure on education as a percentage of GDP; `SE.XPD.TOTL.GB.ZS` expresses total government education spending as a share of government expenditure. These indicators cover government spending, not the private share of institutions or student tuition. [6]

**Unit, geography and frequency.** Annual country-year percentage of GDP or government expenditure; national coverage is uneven. Education level and sector detail are not consistently present in the aggregate series. No ISCED-F, CIP or SOC classification. [6]

**Observed range and analysis window.** Global non-null observations for `SE.XPD.TOTL.GD.ZS` range from 1970 to 2025, with 2021–2025 available in at least one country. No 2026 value was present as of 6 December 2026. [6]

**Variables and linkage.** Country/economy, year, total government expenditure, GDP or government expenditure denominator, and reported ratio. Link by country-year only; these aggregates do not map spending to graduate fields, occupations or visa criteria.

### 6. EdStats education finance, including private spending (older series)

**What it measures.** EdStats includes supplementary education finance series, including private education expenditure as a share of GDP (`PER.SOR.PVT.GDP`), private share of tertiary expenditure (`PER.TER.SHARE.PRIV`), recurrent and capital public education expenditure (`PER.ALL.RCT.GDP`, `PER.ALL.CPL.GDP`), and some UIS public expenditure amounts in current/constant US dollars or PPP. These are distinct from the WDI government-expenditure ratio above and should not be conflated with the private-institution enrolment share. [8]

**Unit, geography and frequency.** Country-year ratios or monetary aggregates; annual where reported, with irregular national coverage. Levels of education are present in some UIS expenditure series; not every series distinguishes private institutions from private financing. No field-of-study or occupation classification. [8]

**Observed range and analysis window.** Coverage differs sharply by series. API checks returned 1999–2009 for `PER.SOR.PVT.GDP`, 2002–2009 for `PER.TER.SHARE.PRIV`, 1990–2010 for `PER.ALL.RCT.GDP`, 1990–2011 for `PER.ALL.CPL.GDP`, and 1990–2019 for `UIS.X.PPPCONST.FSGOV`. None of these examples has observed values in 2021–2026. Treat every series’ own API metadata/data as authoritative; there is no common coverage span for the EdStats finance family. [8]

**Variables and linkage.** Country/economy, year, expenditure source/type, education level where specified, currency/price basis, and ratio or amount. Link by country-year, and by education level when available. No labour outcome or visa key.

### 7. EdStats learning outcomes and learning poverty

**What it measures.** EdStats’ assessment indicators include PISA mean scores in mathematics, reading and science (`LO.PISA.MAT`, `.REA`, `.SCI`) and proficiency/distribution variants. The API’s representative mean-score series has observations in 2000–2018. EdStats also exposes learning-poverty indicators, including `SE.LPV.PRIM`, the share of children at end-of-primary age below minimum reading proficiency adjusted for out-of-school children. This is a child learning outcome, not a graduate skill test or labour-market mismatch measure. [9]

**Unit, geography and frequency.** PISA is an assessment-cycle score (mean scale points) for 15-year-old students, not a regular annual series; learning poverty is a percentage, reported at irregular reference years. Country/economy coverage varies by assessment participation. The learning-assessment score is not classified by ISCED-F, CIP or SOC; it has no occupation or field-of-study key. [9]

**Observed range and analysis window.** PISA mean-score indicators in the EdStats API end at 2018, so none of their observed values fall in 2021–2026. Learning poverty has global observations from 2001 to 2023 and has observations in 2021, 2022 and 2023; these are not annual estimates for every country. No 2024–2026 learning-poverty values appeared in the queried series. [9]

**Variables and linkage.** Country/economy, assessment/reference year, assessment domain, score or proficiency group, age/grade population and sex where disaggregated. Link only by country-year and assessment characteristics; not by field of study, occupation or visa-selection category.

### 8. World Bank Human Capital Index database

**What it measures.** HCI is a country-level composite of the expected human capital of a child born today by age 18, combining education and health components; the database also offers gender-disaggregated measures. `HD.HCI.OVRL` is the overall index, on a 0–1 scale. It is not a graduate count or direct employment outcome. [10]

**Unit, geography and frequency.** National country-year, annual periodicity as recorded in the catalog, with gender and component measures; observed release years are not annual. The 2020 catalogue entry covers 2010–2020. No ISCED-F field-of-study, CIP or SOC classification. [10]

**Observed range and analysis window.** Catalogue temporal coverage is 2010–2020; the API’s overall HCI series has non-null observations in 2010, 2017, 2018 and 2020. None fall in 2021–2026. The latest HCI file shown in the catalogue is the 2020 file, last updated 23 September 2020; the catalogue metadata page was updated in October 2024. [10]

**Variables and linkage.** Country/economy, year/release, HCI value, gender and component/bounds. Link by country-year only; no level-of-study field, occupation or individual record.

### 9. WDI labour indicators by education level

**What it measures.** WDI exposes labor-force shares by basic/intermediate/advanced education (`SL.TLF.BASC.ZS`, `SL.TLF.INTM.ZS`, `SL.TLF.ADVN.ZS`) and unemployment rates within these education groups (`SL.UEM.BASC.ZS`, `SL.UEM.INTM.ZS`, `SL.UEM.ADVN.ZS`), with sex variants. It also includes youth not-in-education-employment-or-training indicators (`SL.UEM.NEET.*`). The education-unemployment series’ source metadata identifies ILO’s Education and Mismatch Indicators database; the series itself is an unemployment rate by broad education group, not a direct measure of overqualification or skills mismatch. The API catalog search found no WDI series named for education-specific employment rates, graduate earnings, mismatch, overqualification, occupation or underemployment. [11]

**Unit, geography and frequency.** Annual country-year percentages (labor force/population shares, unemployment rates or NEET shares); country coverage varies. Education categories are ILO basic/intermediate/advanced groupings. “Advanced” encompasses tertiary attainment groupings rather than a named field of study. There is no ISCED-F field code, CIP or SOC occupation key. [11]

**Observed range and analysis window.** Representative unemployment-by-education series have observations from 1970 through 2025, with 2021, 2022, 2023, 2024 and 2025 represented across countries. Representative global series: `SL.UEM.ADVN.ZS`, 1970–2025; `SL.UEM.INTM.ZS`, 1970–2025; `SL.UEM.BASC.ZS`, 1970–2025. Employment outcomes specifically for graduates are not present; do not relabel the labor-force share indicators as employment. [11]

**Variables and linkage.** Country/economy, year, education group, sex, labor-force denominator/share, unemployment rate, and NEET population/age group. Country-year and broad education level permit coarse linkage to enrolment/attainment. There is no field-of-study or occupation key, and no person-level key to join graduates to workers.

## Linking keys, data access and limits

The reusable common key is **country/economy + calendar/reference year**. Use standard country identifiers from the API/country dimension and preserve the source’s original country name/code and year. Graduate field shares add a broad field code and tertiary level group; enrolment, attainment and some expenditure series add education level; labour series add the ILO education group and sometimes sex. There is no common EdStats/WDI key for occupation, SOC, CIP, employer, individual, visa class, migration status or visa-selection criterion. A country-year merge can compare aggregates but cannot establish that graduates in a field obtained particular jobs or immigration visas. [1] [5] [12]

The public EdStats and WDI aggregates are downloadable through DataBank/catalog files and the World Bank Indicators API. The Indicators API is unauthenticated; official documentation says it provides programmatic access to the same indicator series found in DataBank/Open Data. EdStats catalogue access is classified Public. WDI’s catalogue offers CSV and Excel bulk downloads and says the current dataset coverage is 1960–2025. [1] [5] [12]

There is no researcher microdata access inside these country-level indicator tables. If the underlying source organization separately provides a survey microdataset, access is governed by that provider. The World Bank Microdata Library is a separate portal: its conditions vary by dataset, with “Direct access,” registered “Public use,” or application-based “Licensed” access; most microdata have a research license restricting use and redistribution. [13]

## Licensing

The EdStats dataset catalogue identifies the data as Public under the World Bank’s Access to Information classification. The World Bank Data Catalog says CC BY 4.0 is the default license for World Bank-produced datasets distributed as open data, but some records are third-party or carry other terms. WDI and HCI catalogue records explicitly state CC BY 4.0. For specific UIS/ILO-origin series, preserve attribution and check the series/catalogue license and provider terms before republishing; public access classification is not itself a reuse license. [1] [5] [10] [13]

## References

[1]: https://datacatalog.worldbank.org/search/dataset/0038480/education-statistics "Education Statistics dataset catalogue"
[2]: https://datatopics.worldbank.org/education/ "World Bank Education Statistics portal"
[3]: https://api.worldbank.org/v2/sources/12/indicators?format=json&per_page=10000 "World Bank Indicators API: EdStats series metadata"
[4]: https://www.uis.unesco.org/en/methods-and-tools/isced "UNESCO Institute for Statistics: ISCED and ISCED-F"
[5]: https://datacatalog.worldbank.org/search/dataset/0037712/world-development-indicators "World Development Indicators dataset catalogue"
[6]: https://api.worldbank.org/v2/indicator/SE.TER.ENRR;SE.TER.CUAT.BA.ZS;SE.XPD.TOTL.GD.ZS?format=json "World Bank Indicators API: enrolment, attainment and expenditure metadata"
[7]: https://api.worldbank.org/v2/indicator/SE.TER.PRIV.ZS?format=json "World Bank Indicators API: tertiary private-institution enrolment metadata"
[8]: https://api.worldbank.org/v2/sources/12/indicators?format=json&per_page=10000 "World Bank Indicators API: EdStats finance indicators"
[9]: https://api.worldbank.org/v2/indicator/LO.PISA.MAT;LO.PISA.REA;LO.PISA.SCI;SE.LPV.PRIM?format=json "World Bank Indicators API: PISA and learning-poverty metadata"
[10]: https://datacatalog.worldbank.org/search/dataset/0038030/human-capital-index "Human Capital Index dataset catalogue"
[11]: https://api.worldbank.org/v2/indicator/SL.UEM.ADVN.ZS;SL.UEM.INTM.ZS;SL.UEM.BASC.ZS;SL.TLF.ADVN.ZS?format=json "World Bank Indicators API: education-linked labour metadata"
[12]: https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation "World Bank Indicators API documentation"
[13]: https://datacatalog.worldbank.org/public-licenses "World Bank Data Catalog: data access, licensing and microdata conditions"
