# Eurostat EU-LFS by citizenship and birth: source map

**Cut-off:** 6 December 2026. This inventory concerns the Eurostat EU Labour Force Survey (EU-LFS) and the closely related Eurostat migration, population-stock and residence-permit series needed to interpret or link LFS outcomes. Public table values were checked on Eurostat Data Browser pages and Eurostat metadata/documentation; dates below describe the dataset/table, not the first year of the survey in general.

## What the source can and cannot measure

The LFS is a household sample survey of persons aged 15+ living in private households. Its core outcomes include employment, unemployment, occupation, economic activity, working time and related job characteristics. “Citizenship” is nationality under national law; it is not birthplace. “Country of birth” identifies foreign-born residents, including naturalised people. The 2021 module additionally derives migration status from respondent and parents’ birth countries. These categories are not interchangeable. The headline annual tables are published by country of residence and commonly offer citizenship/birth groupings rather than unrestricted individual origin countries. [1] [2] [3]

The annual migrant-specific headline tables cover data from 1995 through 2025 in the current dissemination API/table series (the broader annual EU-LFS collection is documented from 1983). As of this cut-off, 2026 annual outcomes have not been published. The distinct scientific-use microdata collection is documented from 1983 and the current release page states that anonymised SUFs for 1983–2024 became available in December 2025. [1] [3]

There is no continuous public EU-LFS wage table by citizenship or birthplace and no direct wage amount in the SUF described on Eurostat’s LFS access page. Income is available only as national deciles: reported by countries through 2020; from reference year 2021 Eurostat derives deciles from reported gross income and supplies full-time and part-time variants. Treat this as an earnings-rank proxy, not a wage level or hourly wage. [3]

There is likewise no continuous annual public LFS table of migrants’ occupation distribution identified here. Occupation can be studied in SUFs (ISCO at three digits in the Eurostat SUF description; current-job occupation is collected at finer detail in the survey documentation) and appears as a dimension in selected one-off 2021 module tables. Overqualification is a published outcome: among employed people with tertiary attainment (ISCED 5–8), the percentage working in ISCO major groups 4–9, where a tertiary qualification is not required. [2] [3] [4]

The related migration series below are not LFS outcomes. International migration flows are an annual national statistical collection assembled from data sources chosen by national statistical institutes; many countries rely largely on administrative registers, but sources differ and some use surveys, censuses, estimation or combinations. Eurostat’s residence-permit series is administrative, counts persons receiving permits, and covers permits for third-country nationals; it is neither an LFS employment measure nor a comprehensive visa count. [5] [6]

## EU-LFS annual outcome tables

The annual table metadata identify the reporting geography, time, sex, age, and the migrant-status dimension. Absolute counts are usually thousands of persons; rate tables are percentages. For all records below, 2021–2025 are in the currently disseminated series; no 2026 annual observation was available at the cut-off. In each case, some country-years or migrant subgroups may be suppressed, low reliability, or missing. Tables are downloadable in Data Browser and available through Eurostat’s Dissemination API / bulk download. [1]

### Employment and employment rate by citizenship (non-national status)

- **Employed persons by citizenship — `lfsa_egan`.** Annual, thousand persons, 15–64 in the default view; citizenship is the dimension. The table series is available 1995–2025. This is a count of employed people by nationality group, not foreign-born population. The 2021 entries in the displayed table carry break flags for many geographies. [7]
- **Employment rates by citizenship — `lfsa_ergan`.** Annual, percentage, default age 15–64; employment-rate denominator is the relevant population in the age group. Series 1995–2025. The citizenship dimension distinguishes national/non-national groupings and, subject to table availability, other citizenship groups. [8]

### Employment and employment rate by country of birth (foreign-born status)

- **Employed persons by country of birth — `lfsa_egacob`.** Annual, thousand persons, series 1995–2025; employed count by country/region-of-birth grouping. Foreign-born is distinct from non-national: naturalised immigrants remain foreign-born, while a foreign citizen born in the reporting country is not foreign-born. [9]
- **Employment rates by country of birth — `lfsa_ergacob`.** Annual percentage, default age 15–64; country/region of birth is explicit. Series 1995–2025. The current table view includes 2021–2025 and displays break, definition-difference and reliability flags where applicable. [10]

### Unemployment by citizenship and country of birth

- **Unemployed persons by citizenship — `lfsa_ugan`.** Annual, thousand persons; unemployed counts by citizenship group, series 1995–2025. [11]
- **Unemployment rates by citizenship — `lfsa_urgan`.** Annual percentage, default age 15–74; unemployed divided by the labour force, not by the full population. Series 1995–2025. [12]
- **Unemployed persons by country of birth — `lfsa_ugacob`.** Annual, thousand persons; unemployed counts by country/region of birth, series 1995–2025. [13]
- **Unemployment rates by country of birth — `lfsa_urgacob`.** Annual percentage, default age 15–74; country/region-of-birth breakdown, series 1995–2025. Current table values carry flags for breaks, definitional changes and low reliability in some country/group cells. [14]

Unemployment is the ILO-based LFS status: no employment in the reference week, available for work and actively seeking work (or having found a job starting within the allowed window). Do not confuse these rates with claimant counts or administrative unemployment registration. [2]

### Overqualification

- **Over-qualification rates by citizenship — `lfsa_eoqgan`.** Annual percentage, series 1995–2025; employed tertiary-educated persons who work in ISCO major groups 4–9, divided by tertiary-educated employed persons with usable occupation data. Citizenship is not birthplace. [15]
- **Over-qualification rates by country of birth — `lfsa_eoqgac`.** Same outcome/denominator and annual percentage, but broken down by birthplace; series 1995–2025. [16]

These are occupation/education mismatch proxies, not direct measures of credential recognition, occupational licensing, or individual skill utilisation. Eurostat’s LFS methodology defines the denominator as employed persons with tertiary education, ISCED 5–8, and treats occupations in ISCO major groups 4–9 as not requiring a tertiary level. [2]

## 2021 ad hoc migrant module: one-off outcome/proxy tables

The 2021 LFS module “Labour market situation of migrants and their immediate descendants” was fielded for people aged 15–74 in private households, with 2021 as its only reference year. Although the module title says “migrants”, Eurostat says its dissemination products mostly distinguish people born abroad from those born in the reporting country. Outputs are thousands of persons and originate in the LFS, not visa records. [17]

Relevant table families in the official module metadata include:

- **Skill transfer / skill change, `lfso_21educ05`, `lfso_21educ06`, `lfso_21educ07`:** employed foreign-born people by reported change in skill level from the last job before migration to the current job, broken out respectively by birthplace and educational level; birthplace and professional status; or main reason for migrating. This is a self-reported job/skill-match proxy, not an ISCO-based occupational mismatch rate. `lfso_21educ09` provides parental education by country of birth and labour status. [17]
- **Obstacles and transition into first work, `lfso_21obst01`–`lfso_21obst05`:** foreign-born persons by main obstacle to getting a suitable job (by birthplace/education; citizenship/labour status; or birthplace/reason for migration), and by time required to find the first paid job in the host country (by birthplace or citizenship). These are integration/job-access proxies; the first-job duration is retrospective and only measured in this 2021 module. [17]
- **Job satisfaction, `lfso_21jsat01`, `lfso_21jsat03`, `lfso_21jsat05`:** employment by satisfaction and birthplace/education; citizenship/occupation; or migration status/professional status. Occupation appears as a cross-tab in `jsat03`; it is not a continuous migrant occupation-distribution series. [17]
- **Discrimination at work, `lfso_21disc01`–`lfso_21disc03`:** employment by reported reason for discrimination, with birthplace/education, migration status/professional status, or citizenship/occupation breakdowns. The third table directly crosses occupation and citizenship for this work-related outcome. [17]

All these module tables are annual with exactly one observed year (2021). Their specific table pages are linked from the official module metadata; example direct table links: [skill-change table `lfso_21educ05`](https://ec.europa.eu/eurostat/databrowser/view/lfso_21educ05/default/table?lang=en), [first-job-time table `lfso_21obst04`](https://ec.europa.eu/eurostat/databrowser/view/lfso_21obst04/default/table?lang=en), [job satisfaction by citizenship and occupation `lfso_21jsat03`](https://ec.europa.eu/eurostat/databrowser/view/lfso_21jsat03/default/table?lang=en), and [discrimination by citizenship and occupation `lfso_21disc03`](https://ec.europa.eu/eurostat/databrowser/view/lfso_21disc03/default/table?lang=en). [17]

## Scientific-use microdata

**EU-LFS scientific-use files (SUFs).** Eurostat documents the collection from 1983 onward; the current available release cited on the collection page is 1983–2024, released December 2025. For analysis in the requested window, reference years 2021–2024 are available; 2025–2026 SUFs were not listed as available on the page at the cut-off. The files include employment status, occupation, industry and sociodemographic fields, including citizenship and country of birth (up to 16 predefined groups). Eurostat’s description states NACE at one digit, ISCO at three digits, and NUTS 2 region with further aggregation in some countries. They can support occupation and job-outcome analyses jointly by birth/citizenship, subject to anonymisation, country availability and cell-size constraints. Income is decile-only as described above. [3]

Access is not an open bulk download. The applicant’s organisation must first be on Eurostat’s recognised-research-entity list; the applicant needs the research-entity number and contact person; project proposals are submitted in Eurostat’s microdata access portal using EU Login with a professional email and two-factor authentication. Eurostat assesses proposals, and the SUFs are partially anonymised. Public-use files, where offered, are a different product and should not be assumed equivalent in detail. [18]

## Migration flows and population stocks to link with the LFS

Immigration and emigration are flows in the calendar year. Under the harmonised concept, an immigrant establishes usual residence for (or intending) at least 12 months after living in another country; emigration is the corresponding departure. The reporting country is the destination for immigration and origin for emigration. Use a country-year key for aggregate rate/count analyses; use country-of-previous-residence or country-of-next-residence for bilateral flows. Citizenship and birthplace flow tables provide population dimensions but do not themselves measure jobs. The 2021 census recalibrations and national source differences affect comparability; the flow metadata flags breaks, including the historical shift toward the 12-month definition between 2008 and 2009. [5]

- **Immigration by age group, sex and citizenship — `migr_imm1ctz`.** Annual flow, number of persons; incoming residents by destination country and citizenship. In the detailed citizenship flow series the documented coverage begins in 2008; current published flow years are through 2024. [19]
- **Immigration by age group, sex and country of birth — `migr_imm3ctb`.** Annual flow, number of persons, by destination and birthplace; foreign-born arrival flow, not the stock of residents. Detailed breakdown series begins in 2008; latest available year 2024. [20]
- **Immigration by age group, sex and country of previous residence — `migr_imm5prv`.** Annual flow, number of persons, by destination and previous-residence partner country. Current table shows 1998–2024 (27 annual periods); reporting geography and partner geography together provide the bilateral origin-to-destination key. [21]
- **Emigration by age group, sex and citizenship — `migr_emi1ctz`.** Annual flow, number of persons, by origin/reporting country and citizenship; current series covers 1998–2024. [22]
- **Emigration by age group, sex and country of birth — `migr_emi4ctb`.** Annual flow, number of persons, by reporting/origin country and birthplace; detailed breakdown begins in 2008; latest available year 2024. [23]
- **Emigration by age group, sex and country of next usual residence — `migr_emi3nxt`.** Annual flow, number of persons, by origin and next-residence partner country; current table covers 1998–2024. This is the bilateral destination key for emigrant flows. [24]

The Eurostat immigration metadata reports the standard 12-month concept but also notes that country sources and implementation differ: population registers and administrative systems predominate, while some countries use LFS, census, surveys or estimation. It also warns that bilateral mirror flows need not match. Thus these are harmonised official flow statistics, not one common administrative visa register. [5]

- **Population on 1 January by age group, sex and citizenship — `migr_pop1ctz`.** Annual stock (number of usual residents), 1998–2025. The citizenship key separates reporting-country citizens and non-citizen groups; it is not a foreign-born count. [25]
- **Population on 1 January by age group, sex and country of birth — `migr_pop3ctb`.** Annual stock (number of usual residents), 1998–2025. This is the foreign-born stock, including naturalised people. [26]

Population stocks are not additions to the LFS sample population and should be matched with care: the migration/demography series use usual-residence population concepts while LFS covers private-household residents; the LFS excludes collective/institutional households. [2] [5]

## Administrative residence/work permits (not LFS, not a visa count)

- **First permits issued for remunerated activities by reason, length of validity and citizenship — `migr_resocc`.** Annual administrative person count, first reference year 2008 and current availability through 2025. The reporting geography is the issuing Member State and the person’s country of citizenship, with permit reason and validity duration. In the default selection the reason is employment reasons. It records first residence permits for third-country nationals, not work outcomes, all work authorisations, EU citizens’ mobility, or visas issued abroad. [6] [27]

Eurostat defines a residence permit as an authorisation valid for at least three months allowing a third-country national to stay legally; certain long-term visas/statuses included under national law may enter the permits statistics. A first permit is a permit issued for the first time, including qualifying cases after at least a six-month gap. Permit data rely mainly on administrative records from ministries/interior and immigration authorities. Temporary-protection beneficiaries are excluded from the residence-permit statistics and covered by a separate collection. A flagged break affects Poland’s first-permit data in 2018, materially influencing EU totals for remunerated-activity and other-reason permits. These data measure authorisations, not employment or job matches. [6]

Eurostat does not provide a general EU-LFS “visa” series. The permit table is the closest official employment-related administrative permission series identified in this source map; visa issuance, work authorisations outside residence permits and temporary protection need separate source families. [6]

## Joining keys and analysis cautions

For linking LFS outcomes or permit/migration series to GDP, productivity or other economic change, the primary join is **reporting country × reference year** (Eurostat GEO/geo code and TIME). Use the same statistical territory and consistent EU membership vintages. Regional LFS tables can supply NUTS region × year when available, but NUTS versions change: NUTS 2021 applies 2021–2023 and NUTS 2024 from 2024; a regional panel needs code harmonisation. [28]

For bilateral migration, construct **origin/destination × year** from reporting GEO and partner GEO: immigration table reporting GEO = destination, partner = previous-residence origin; emigration table reporting GEO = origin, partner = next-residence destination. Do not substitute citizenship for residence-origin: people can reside in a different country from their citizenship or birth country. For LFS migrant composition, link reporting GEO × year plus harmonised citizenship group or birthplace group; the public aggregate categories may not give sufficiently detailed origins for every country. Microdata offers up to 16 predefined birth/citizenship groups, not unrestricted exact origin identifiers. Occupation and industry can be additional within-person keys only in microdata / tables that publish them. [3] [5] [17] [21] [24]

Recommended comparison discipline:

- Keep foreign-born and foreign citizens/non-nationals separate. The former is a birth-location concept; the latter is a current nationality concept.
- Keep flows (migr_imm/migr_emi) separate from stocks (migr_pop) and permits issued (migr_res). Do not interpret a permit count as an arrival count or employment count.
- Compare the 2021 LFS framework year using observation flags and documentation. The IESS framework and Regulation (EU) 2019/1700 took effect for the LFS from 2021; many table cells flag 2021 as a break, and some report break plus definition difference. Eurostat recoded pre-2021 SUF variables as far as possible, but this does not erase all breaks or country-specific implementation differences. [2] [3]
- Occupation coding changed from ISCO-88(COM) through 2010 to ISCO-08 from 2011. Do not bridge occupational categories across 2010/2011 without a concordance and sensitivity checks. NACE Rev. 2 applies 2008–2025; NACE Rev. 2.1 starts in 2026. [28]
- Annual LFS tables can be annual averages of quarterly variables or annual results for variables collected yearly. Eurostat says the weighting differs, so annual averages and annual results can differ slightly. [1]
- Migration flow data have national source and definition caveats; use flags (`b` break, plus estimate/provisional/imputation flags) and metadata. Permit data have administrative definition differences and the Poland 2018 break. [5] [6]

## Dataset citations and direct links

**EU-LFS and methodological sources**

[1]: https://ec.europa.eu/eurostat/cache/metadata/en/lfsa_esms.htm "LFS series – detailed annual data metadata"
[2]: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=EU_Labour_Force_Survey_-_new_methodology_from_2021_onwards "EU-LFS methodology from 2021 onwards"
[3]: https://ec.europa.eu/eurostat/web/microdata/collections-research/european-union-labour-force-survey "EU-LFS scientific-use microdata collection"
[4]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_eoqgac/default/table?lang=en "Over-qualification rates by country of birth"
[5]: https://ec.europa.eu/eurostat/cache/metadata/en/migr_immi_esms.htm "Immigration and international migration flow metadata"
[6]: https://ec.europa.eu/eurostat/cache/metadata/en/migr_resval_esms.htm "Residence-permit statistics metadata"
[7]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_egan/default/table?lang=en "Employed persons by citizenship"
[8]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_ergan/default/table?lang=en "Employment rates by citizenship"
[9]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_egacob/default/table?lang=en "Employed persons by country of birth"
[10]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_ergacob/default/table?lang=en "Employment rates by country of birth"
[11]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_ugan/default/table?lang=en "Unemployed persons by citizenship"
[12]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_urgan/default/table?lang=en "Unemployment rates by citizenship"
[13]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_ugacob/default/table?lang=en "Unemployed persons by country of birth"
[14]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_urgacob/default/table?lang=en "Unemployment rates by country of birth"
[15]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_eoqgan/default/table?lang=en "Over-qualification rates by citizenship"
[16]: https://ec.europa.eu/eurostat/databrowser/view/lfsa_eoqgac/default/table?lang=en "Over-qualification rates by country of birth"
[17]: https://ec.europa.eu/eurostat/cache/metadata/en/lfso_21_esms.htm "2021 migrant LFS module metadata and table inventory"
[18]: https://ec.europa.eu/eurostat/web/microdata/access "Access to European microdata"
[19]: https://ec.europa.eu/eurostat/databrowser/view/migr_imm1ctz/default/table?lang=en "Immigration by age, sex and citizenship"
[20]: https://ec.europa.eu/eurostat/databrowser/view/migr_imm3ctb/default/table?lang=en "Immigration by age, sex and country of birth"
[21]: https://ec.europa.eu/eurostat/databrowser/view/migr_imm5prv/default/table?lang=en "Immigration by age, sex and country of previous residence"
[22]: https://ec.europa.eu/eurostat/databrowser/view/migr_emi1ctz/default/table?lang=en "Emigration by age, sex and citizenship"
[23]: https://ec.europa.eu/eurostat/databrowser/view/migr_emi4ctb/default/table?lang=en "Emigration by age, sex and country of birth"
[24]: https://ec.europa.eu/eurostat/databrowser/view/migr_emi3nxt/default/table?lang=en "Emigration by age, sex and country of next residence"
[25]: https://ec.europa.eu/eurostat/databrowser/view/migr_pop1ctz/default/table?lang=en "Population on 1 January by age, sex and citizenship"
[26]: https://ec.europa.eu/eurostat/databrowser/view/migr_pop3ctb/default/table?lang=en "Population on 1 January by age, sex and country of birth"
[27]: https://ec.europa.eu/eurostat/databrowser/view/migr_resocc/default/table?lang=en "First permits issued for remunerated activities"
[28]: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=EU_labour_force_survey_-_documentation&stable=0&redirect=no "EU-LFS classifications and documentation"


## Reuse and citation

Eurostat authorises reuse of published statistical data and metadata for commercial or non-commercial purposes provided the source is acknowledged, subject to notices and exceptions for third-party material and certain non-EU/EFTA/candidate-country data. Cite each table by its Eurostat DOI (or datacode link for customised extracts) and access date. Scientific-use microdata are controlled-access research files, not a public bulk dataset; their separate approval and confidentiality rules apply. [29] [18]

[29]: https://ec.europa.eu/eurostat/help/copyright-notice "Eurostat copyright notice and free reuse of data"
