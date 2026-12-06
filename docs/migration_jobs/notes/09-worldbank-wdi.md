# World Bank World Development Indicators: migration and remittances

**Source family:** World Development Indicators (WDI), World Bank Group. **Snapshot checked:** 6 December 2026. WDI’s public DataBank indicator catalogue and v2 API were checked alongside each series’ official WDI Metadata Glossary page. The API returns the aggregate time series; the Glossary provides definitions, sources, periodicity and reference periods. WDI has no researcher-accessible person-level migration microdata in this source family. [1] [2]

## What WDI can and cannot answer about jobs

WDI contains **no immigrant employment or unemployment rate, occupation, wage, skills-match/overqualification, work-permit, or visa series**. Its relevant content is aggregate migration/population estimates, protection/displacement counts, balance-of-payments remittances and remittance prices. These may be linked to country-year economic indicators but cannot identify an individual migrant's labour-market outcome. Personal remittances include a balance-of-payments component called compensation of employees, including pay to certain short-term nonresident workers; this is an aggregate macroeconomic item, not a migrant wage series and not a measure of employment. [14] [15] [16] [19]

The WDI indicator-catalog search for migration, migrant, immigration/emigration, refugees/asylum and remittances yields the 16 indicators listed below. WDI provides no visa/work-permit admission counts or gross migrant inflows/outflows. The single general migration-balance series is *Net migration*, an estimate of immigrants minus emigrants, not separate observed gross flows. The asylum/refugee series are administrative population/caseload counts, not entries under visas or work permits. [1] [2]

## Series inventory

### International migrant stock and net migration

1. **International migrant stock, total (SM.POP.TOTL).** This is a mid-year count of people living in an economy other than the one where they were born, including refugees. Most source observations classify migrants by place of birth (foreign-born). Where birth-place information is unavailable, foreign citizenship/non-nationality is used as a proxy; estimates may therefore mix foreign-born and foreign-citizen concepts across countries. Data are based mainly on census rounds, with population registers and nationally representative surveys also used; estimates for missing countries/areas may be imputed. This is a stock, not an annual admission or migrant flow. WDI labels the series annual, but actual values are available at irregular multi-year reference points: 1990, 1995, 2000, 2005, 2010, 2015, 2020 and 2024. Within 2021–2026, only 2024 has data. There are no age, sex, occupation, industry, visa or origin-country cross-tabs in this WDI series. [3]

2. **International migrant stock (% of population) (SM.POP.TOTL.ZS).** The same broad migrant definition and foreign-born/foreign-citizen fallback apply; refugees are included. This is the stock divided by the UN Population Division's population denominator, not necessarily the WDI population series. It has the same 1990–2024 reference period and observed-value years as the total stock; only 2024 is populated in 2021–2026. The WDI documentation warns that multiplying this share by WDI population need not reproduce the total migrant-stock series. [4]

3. **Net migration (SM.POP.NETM).** A net count of immigrants minus emigrants during the period, including citizens and noncitizens. This is a population-change estimate, not a count of gross border crossings, visa issuances, or work-permit holders. WDI identifies the source as UN World Population Prospects. Where direct information is insufficient, the estimate can be derived residually from population growth less natural increase; it can also draw on foreign-born/foreign-population data and varied sources such as border statistics, administrative records, surveys and censuses. The documentation cautions that the quality and quantity of inputs vary by country and the estimates can be volatile. It is annual, 1960–2025; each year 2021–2025 is present, but 2026 is not. [5]

### Protection and displacement indicators

The following UNHCR and UNRWA indicators are annual country/territory counts. They describe protection status or caseload, not immigrant-worker stocks or visa flows. An “asylum” series is indexed by country/territory of asylum; an “origin” series is indexed by country/territory of origin. These are separate one-dimensional series, **not a bilateral origin–destination matrix**. They cannot be joined to make a precise corridor count from WDI alone. WDI presents national/economy-level aggregate observations, not individual records. [6]–[13]

4. **Asylum-seekers by country or territory of asylum (SM.POP.ASYS.EA).** Count of people who have sought international protection and whose claims have not yet been determined, potentially including different procedural stages and certain complementary/temporary protection claims. Source: UNHCR Refugee Population Statistics Database; collection is principally through national administrative records. Treat as an asylum-seeker caseload/count, not new applications or migration flow. Reference period 2000–2025; annual; each year 2021–2025 is available and 2026 is not. [6]

5. **Asylum-seekers by country or territory of origin (SM.POP.ASYS.EO).** Same status and definition as the asylum-country series, indexed by origin rather than place of asylum. It is not paired with the asylum-country series at origin–destination level in WDI. Reference period 2000–2025; annual; 2021–2025 are available, 2026 is not. [7]

6. **Refugees under the mandate of the UNHCR by country or territory of asylum (SM.POP.RHCR.EA).** Refugee and refugee-like populations under the UNHCR mandate in the place of asylum. Includes several internationally and regionally recognized categories, complementary/temporary protection, and people in refugee-like situations; UNRWA-mandate Palestine refugees are generally excluded from the UNHCR series. The official methodology describes the data as administrative/registration-based **stocks**, generally at calendar year-end. Reference period 1960–2025; annual; 2021–2025 available, 2026 not available. [8]

7. **Refugees under the mandate of the UNHCR by country or territory of origin (SM.POP.RHCR.EO).** Same UNHCR-mandate population, indexed by origin. The stock is not distributed jointly by origin and asylum country in this WDI indicator. Reference period 1960–2025; annual; 2021–2025 available, 2026 not available. [9]

8. **Refugees under the mandate of the UNRWA by country or territory of asylum (SM.POP.RRWA.EA).** Registered Palestine refugees under the UNRWA mandate, indexed by place of asylum. The definition traces eligibility to residence in Palestine in 1946–1948 and includes eligible descendants; it is not a generic foreign-born or non-national definition. UNRWA registration/administrative records are a key source. Reference period 1960–2025; annual; 2021–2025 available, 2026 not available. [10]

9. **Refugees under the mandate of the UNRWA by country or territory of origin (SM.POP.RRWA.EO).** The same UNRWA-defined Palestine refugee population, indexed by origin. This is not a bilateral corridor table. Reference period 1960–2025; annual; 2021–2025 available, 2026 not available. [11]

10. **Other people in need of international protection by country or territory of asylum (SM.POP.OPIP.EA).** Count of people outside their origin country/territory who are considered to need international protection but are not reported in other categories, including refugees and asylum-seekers. Source: UNHCR. The category begins in the documented WDI reference period in 2018. Reference period 2018–2025; annual; 2021–2025 available, 2026 not available. The glossary notes that category definitions can vary across countries, limiting comparison. [12]

11. **Internally displaced persons by country or territory of asylum/origin (SM.POP.IDPC).** Count of people forced from their homes who have **not crossed an internationally recognized border**. It is included here as migration/displacement-adjacent context, but it is not international migrant stock or a visa/immigration measure. Sources include UNHCR and IDMC. Reference period 2009–2025; annual; 2021–2025 available, 2026 not available. The WDI indicator combines “asylum/origin” in its title and does not provide a subnational location, individual history or migration corridor. Definitions and reporting vary; conflict settings can involve undercounting, incomplete coverage or double counting. [13]

### Remittances and remittance prices

12. **Personal remittances, received (current US$) (BX.TRF.PWKR.CD.DT).** Aggregate balance-of-payments receipts: personal transfers between resident and nonresident households plus compensation of employees, including income for border, seasonal and other short-term workers employed where they are nonresident. The amount is not restricted to a migrant's earnings, is not a count of migrants, and has no worker-level job attributes. Data are in current US dollars. Annual; reference period 1970–2025; all years 2021–2025 available, 2026 not available. The series documents a BPM6 basis beginning in 2005; informal channels and small transactions may be incompletely covered, and some countries use estimates/gap-filling. [14] [19]

13. **Personal remittances, paid (current US$) (BM.TRF.PWKR.CD.DT).** The outbound/paid counterpart, with the same personal-transfer plus compensation-of-employees definition and current-US-dollar unit. It is an aggregate paid by an economy, not a count of emigrants or a bilateral flow table. Annual; 1966–2025; years 2021–2025 available, 2026 not available. BPM6 applies from 2005. Measurement limitations include informal-channel undercoverage and reliance on estimates where data are incomplete. [15] [19]

14. **Personal remittances, received (% of GDP) (BX.TRF.PWKR.DT.GD.ZS).** Personal remittance receipts divided by GDP (current US$), reported as percent. This combines the transfer/employee-compensation concept above with a GDP denominator, making it a macroeconomic exposure measure, not a labour-market outcome. Annual; reference period 1970–2025; 2021–2025 available, 2026 not available. WDI metadata says missing country-years may be filled using last observation carried forward, next observation carried backward, historical ratios/trends, and other estimates, depending on data availability. BPM6 basis from 2005. [16]

15. **Average transaction cost of sending remittances to a specific country (%) (SI.RMT.COST.IB.ZS).** Average total provider cost for sending USD 200 **to** the specified country, as a percentage of the transfer. It is a remittance-access/cost proxy, not migration or labour data. Although represented as annual in WDI, the source is quarterly RPW data and the reference year represents third-quarter data. Reference period 2016–2023; 2021, 2022 and 2023 available, 2024–2026 not available. Provider observations are excluded if the exchange rate applied is not disclosed. [17]

16. **Average transaction cost of sending remittances from a specific country (%) (SI.RMT.COST.OB.ZS).** Average total provider cost for sending USD 200 **from** the specified country, as a percentage of the transfer. It is an origin-country remittance-cost average, not a bilateral corridor or visa measure. Quarterly RPW observations are represented annually, with reference years reflecting Q3. Reference period 2016–2023; only 2021–2023 among the requested window are available. Providers that do not disclose the applied exchange rate are excluded. [18]

## Linking keys and research use

For the country-level WDI indicators, the primary join is the WDI economy/country code plus calendar year; retain the indicator code and name so that levels, percentages and direction do not get conflated. This supports joins to WDI GDP and other country-year indicators, but the migrant-stock gap between 2020 and 2024, and the absence of 2026 observations, limit annual panel designs. For the migrant-stock share, use its supplied denominator and do not recreate the total stock from WDI population without reconciling the UNPD population base. For remittances as a share of GDP, GDP is already in the denominator; avoid treating the ratio as independent of economic change. [3] [4] [5] [14]–[18]

The UNHCR/UNRWA “origin” and “asylum” series use the country represented by each indicator, but WDI does not preserve the two dimensions jointly. For bilateral migration or refugee-route research, these margins cannot substitute for origin–destination data. Remittance-cost “from” and “to” series are also national averages, not paired corridor price quotations. Remittance amounts by themselves do not identify sender/recipient nationality, occupation, industry or employment. No WDI migration indicator has an occupation or industry linkage key. [6]–[11] [17] [18]

WDI’s API is public and does not require authentication. The API and DataBank provide indicator metadata and aggregate observations; the WDI DataBank interface also offers downloadable table formats (including CSV/Excel export). The API response is country/economy, indicator, year and value—not a microdata file. No researcher microdata access is supplied by WDI for these series. Some source methods use censuses, surveys, registration systems or administrative records, but access to any underlying records is governed separately by the original custodian/national source; WDI's public series does not confer access, and no universal microdata-access condition is stated on these WDI pages. [1] [2] [3]–[18]

## Interpretation cautions

- **Not a consistent foreign-born series everywhere:** migrant stock is foreign-born where possible, but foreign citizenship is used where place-of-birth data are unavailable. Refugees are included in both migrant-stock measures. Treat this as a source-definition difference, not a consistent foreign-born-only count. [3] [4]
- **Net migration is an estimate:** it includes citizens and noncitizens, may be calculated as a residual, and is not gross inflows/outflows or visa data. [5]
- **Protection categories are distinct:** UNHCR, UNRWA, asylum-seeker, “other people in need of international protection” and IDP series use different population definitions. IDPs have not crossed an international border; UNRWA-registered Palestine refugees are usually outside the UNHCR-mandate totals. Do not sum these series without resolving overlap and definitions. [6]–[13]
- **Remittance series break in definition:** personal remittances combine personal transfers and compensation of employees under BPM6, with data from 2005 onward based on BPM6; older series are not definition-identical. Data quality is affected by informal transfers, source coverage and estimation/gap-filling. The `% GDP` indicator can be filled using estimation methods described in its glossary. [14]–[16] [19]
- **Latest year is not uniform:** in this WDI snapshot, many annual series end in 2025; migrant stock last reports 2024, and the two remittance-price indicators end in 2023. Do not code missing years as zero. [3]–[18]
- **The metadata periods are reference periods:** earliest year here means the earliest year in the currently documented WDI series, not necessarily the date the original national collection program began. Where WDI gives no separate first-collection date, the report does not infer one. [3]–[18]

## Licence

WDI series metadata pages report **CC BY 4.0**. Reuse should retain attribution to the World Bank and the original data providers named in each series’ metadata. [3]–[18] [20]

## References

[1]: https://databank.worldbank.org/source/world-development-indicators "World Development Indicators DataBank"
[2]: https://datahelpdesk.worldbank.org/knowledgebase/articles/889392-about-the-indicators-api-documentation "World Bank Indicators API documentation"
[3]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.TOTL "International migrant stock total metadata"
[4]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.TOTL.ZS "International migrant stock population share metadata"
[5]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.NETM "Net migration metadata"
[6]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.ASYS.EA "Asylum-seekers by asylum country metadata"
[7]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.ASYS.EO "Asylum-seekers by origin metadata"
[8]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.RHCR.EA "UNHCR refugees by asylum country metadata"
[9]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.RHCR.EO "UNHCR refugees by origin metadata"
[10]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.RRWA.EA "UNRWA refugees by asylum country metadata"
[11]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.RRWA.EO "UNRWA refugees by origin metadata"
[12]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.OPIP.EA "Other people in need of international protection metadata"
[13]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SM.POP.IDPC "Internally displaced persons metadata"
[14]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/BX.TRF.PWKR.CD.DT "Personal remittances received metadata"
[15]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/BM.TRF.PWKR.CD.DT "Personal remittances paid metadata"
[16]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/BX.TRF.PWKR.DT.GD.ZS "Personal remittances received as GDP share metadata"
[17]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SI.RMT.COST.IB.ZS "Average cost to send remittances to a country metadata"
[18]: https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SI.RMT.COST.OB.ZS "Average cost to send remittances from a country metadata"
[19]: https://datahelpdesk.worldbank.org/knowledgebase/articles/114950-how-do-you-define-remittances "World Bank definition of personal remittances"
[20]: https://datacatalog.worldbank.org/public-licenses#cc-by "World Bank data licences"
