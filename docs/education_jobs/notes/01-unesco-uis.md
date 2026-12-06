# UNESCO Institute for Statistics (UIS): education supply, skills and labour-market linkage source map

**As-of date:** 6 December 2026. The current education database release is the UIS November 2026 release (published 12 November 2026), not the February refresh. UIS reports 9,691,670 published national and aggregate education datapoints for 240 countries and territories in this release. Its documented reference-year coverage is not a balanced country panel: the reported ranges can contain gaps, and source coverage depends on country submissions, indicator, and disaggregation. [1] [2]

## What UIS can and cannot supply for this project

UIS is a strong source for comparable education-system inputs: enrolment and participation, graduates by tertiary level and field, attainment stocks, institution type, education finance, and selected adult skills/training indicators. For aggregate education records, country/geography and reference year are available; education level is commonly ISCED 2011. Tertiary field data use ISCED-F 2013. UIS does not publish fields coded to CIP or occupations coded to SOC as part of these education indicators. The UIS classifications provide cross-country education mappings, not a graduate-to-job occupational crosswalk. [1] [4] [5]

The UIS source family does **not** provide graduate employment or unemployment, graduate earnings, overqualification, job vacancies, employer skill requirements, or an indicator directly measuring skills mismatch. SDG 4.3.1, 4.3.3, 4.4.1 and 4.4.2 can inform training participation or selected skill prevalence, but they are not graduate labour-market outcomes and do not measure mismatch against labour demand. The November 2026 background document says UIS aggregates some attendance, attainment and literacy measures derived from harmonized ILO household-survey microdata; that is not evidence that UIS supplies employment-outcome variables in these linked education series. [1]

## Dataset and series inventory

### 1. UIS Survey of Formal Education (SFE), tertiary enrolment — questionnaire C, table C2; SDG 4.3.2

This annual administrative collection reports tertiary student counts and feeds the gross enrolment ratio for tertiary education by sex (SDG 4.3.2). Enrolment is a participation **stock/count**, not a count of annual completers. The UIS series includes administrative and, in some cases, household-survey estimates. SDG 4.3.2 has published reference years from **1970 through 2026** in the November 2026 national-availability table. It is annual in collection design, but country-year observations and sex/location/wealth disaggregations are uneven; the full range can contain gaps. [1] [5]

UIS/ED/C covers tertiary education at ISCED 5–8 and reports students by education level, sex and age; UIS also uses the joint annual UOE collection. UOE enrolment counts students (not enrolment events) and can distinguish public and private institutions. The all-country 4.3.2 SDG indicator is not itself a private-institution-only series. The UIS identifies UOE collection as annual since **1993**; that is the confirmed start of the UOE collection, not proof that every UIS tertiary series starts in 1993. [1]

**Linkage:** country/geography + reference year + ISCED level; sex; UOE institution type where present. No field of study or occupation in the gross-enrolment indicator. **Access:** UIS Data Browser downloads; UIS Data API JSON/CSV/Excel export; bulk CSV. API queries accept indicator/geography and inclusive start/end years, with a 100,000-record cap per request. [2] [3]

### 2. Tertiary graduates by level and field — SFE questionnaire C, table C7; OPRI graduate-by-field series

This is the closest UIS measure of graduate supply. Table C7 collects the **number of graduates by tertiary education level and field of education**; the UIS describes the administrative system as covering formal education in public and private institutions, but C7's published described disaggregation is level and field (plus sex in the UIS dynamic template), not necessarily an institution-type split. Treat the graduate count as a completion **flow for the reference period**, distinct from current enrolment and from the stock of adults with a qualification. The UIS describes the UOE GRAD module as tracking successful programme completions and distinguishing total graduates from first-time graduates. [1]

The UIS public November 2026 background documentation confirms this series/table, but does not give its exact indicator-specific first collection year, minimum/maximum reference years, or a release-history count. Those exact dates are therefore **unverified** here; they must be retrieved from the current OPRI/API or by inspecting the release CSV. Do not substitute the 1970 start of other SDG indicator series. UIS's 2026 release says that graduate-by-field data are among OPRI produced from the administrative template, which collects tertiary graduates by field and sex. [1]

**Classification:** ISCED 2011 levels 5–8; fields classified using ISCED-F 2013 in the international field-of-education reporting framework. UIS lists its ISCED-F 2013 manual as the global classification for study fields. No CIP or SOC coding is supplied. The documentation reviewed does not establish a series break date for the graduate-by-field OPRI; check indicator metadata and country notes before pooling. [1] [4]

**Linkage:** country/geography + year + ISCED level + ISCED-F field; sex where reported. The UIS does not document a common institution-type key for all graduate-by-field records. No occupation key. **Access:** aggregated record series via Data Browser/API/bulk download; no public UIS respondent-level graduate microdata documented. [1] [2] [3]

### 3. Distribution of tertiary graduates by field / STEM graduate composition — OPRI

The UIS disseminates OPRI measures derived from graduates by field, including the distribution of graduates across fields and a female share/distribution for STEM graduates (the latter added to the February 2026 release). These are **shares/compositions of annual graduate output**, not student enrolment shares and not employment shares. They can characterize the field mix of new graduates, but not whether those graduates enter a matching occupation. The November 2026 background document's table of data added by template includes OPRI “Grad. by field”; it does not provide the exact start/end years for each derived field-share series. Accordingly, earliest/latest year and the precise country-year field-year cells are **unverified** without the current series-level extract. [1]

**Classification/linkage:** ISCED 2011 tertiary level and ISCED-F 2013 field; country/geography + year + field + sex where the sex-specific STEM series exists. No CIP, SOC or occupation. **Access:** public aggregated browser/API/bulk series. [2] [3] [4]

### 4. Enrolment by type of institution / private-institution share — OPRI

UIS OPRI includes enrolment broken down by institution type, supporting the distinction between public and private education providers. In the February 2026 release, UIS states that the earlier “Enrolment in private institutions” indicator was replaced by “Enrolment by type of institution.” Do not assume the new series is identically defined to the legacy private-enrolment share: the release note establishes a series replacement but does not supply a complete bridge or country-level break table. UOE enrolment data explicitly track public versus private institution type. [1]

This is student enrolment, not graduates or institutions themselves. Exact earliest and latest years of the OPRI institution-type series are **unverified** in the release documentation reviewed; no annual availability should be inferred from UOE's annual collection schedule. The UIS overall education database includes the series, but each country's records and institution categories need checking before harmonization. **Classification/linkage:** country + year + ISCED level + institution type; no field/occupation by default. **Access:** aggregated UIS Browser/API/bulk downloads. [1] [2] [3]

### 5. Educational attainment stock — SDG 4.4.3 and UIS Literacy and Educational Attainment (LITEA)

SDG 4.4.3 reports youth/adult educational attainment rates by age group and level of education. It is a household/census-derived **population stock**—highest level successfully completed—not a graduate completion flow. UIS collects LITEA data through a **biennial** survey and web-scraping and supplements national submissions with census and household survey sources, including DHS and MICS. In 2025 UIS contacted over 100 countries for new data and validation. The November 2026 indicator table reports 215 countries/territories and a published year range of **1970–2026** for SDG 4.4.3; it includes sex, location, wealth and immigrant-status disaggregations. The range may have gaps and is not the start year of the LITEA survey itself. The first year of the LITEA collection as a survey is **unverified** in the reviewed official documentation. [1]

**Classification:** ISCED 2011 level/attainment categories; no field-of-study field in the SDG 4.4.3 series. The 2026 UIS note describes ILO source microdata as contributing aggregated attainment indicators; respondent microdata are not the UIS series. **Linkage:** country/geography + survey/reference year + age group + education level; sex, immigrant status and socioeconomic/location dimensions where observed. No occupation or field key. **Access:** aggregate data through UIS browser/API/bulk. UIS does not document general researcher access to the underlying LITEA, census, DHS, MICS or ILO respondent microdata through this dataset; access is governed by the source survey/provider. [1] [2] [3]

### 6. Participation in education and training — SDG 4.3.1

SDG 4.3.1 measures youth/adult participation in formal and non-formal education and training in the previous 12 months, by sex. It is a participation measure and a potential contextual indicator of ongoing skills investment, not a measure of unmet training need, employer demand, graduate employment, or mismatch. UIS restructured it in the November 2026 release to report **formal and non-formal** participation separately and added age groups 15–24, 15–64, 25–54 and 55–64; previous combined series were removed. The November availability table gives published observations from **1992–2025** for 134 countries and territories. Thus the documented range intersects 2021–2025; there is no 2026 reference-year observation in that table. Country-specific gaps remain. The classification of activity as formal/non-formal is not an ISCED-F field code. [1] [5]

**Linkage:** country + year + age group + sex, activity/formality type; no field-of-study or occupation crosswalk. **Access:** aggregate API/browser/bulk. **Break:** November 2026 reporting restructuring; use the release's indicator metadata to avoid combining discontinued combined series with newly split series. [1] [2]

### 7. Participation in technical-vocational programmes — SDG 4.3.3

SDG 4.3.3 reports participation in technical-vocational programmes among 15–24-year-olds by sex. It can inform education supply/training participation but is not a direct employer demand or mismatch measure. The November 2026 table reports a national reference-year span of **1970–2026** (206 countries/territories). The indicator's pre-2018 method is not fully comparable: UIS methodological notes flag an earlier basis for the participation-rate series and changes in 2006 and 2012; use the official metadata/country notes when modelling a long panel. The aggregate span contains gaps and does not imply all six analysis years exist for every country. [1] [5]

**Classification/linkage:** country + year + sex; participation in TVET, not a specific ISCED-F occupation pathway unless a separate field dimension is documented. No SOC/occupation key. **Access:** UIS Browser/API/bulk. [2] [3]

### 8. Adult skills proxies — SDG 4.4.1 ICT skills and SDG 4.4.2 digital literacy

SDG 4.4.1 reports ICT skill prevalence by skill type. The November 2026 release added series for basic ICT skills across five skill areas and above-basic proficiency across all five, while removing selected activity-specific series. The release table lists years **2002–2025** (117 countries/territories), so the 2021–2025 window is represented at database level, but no 2026 reference year is reported there. SDG 4.4.2 measures a minimum level of digital literacy; UIS reports coverage only for **2012–2017**, so it has no observations in the project's 2021–2026 period in the November 2026 table. Neither is a graduate-specific outcome or a measure of skills demand/mismatch. [1]

**Classification/linkage:** country + year + skill type and available sex/location dimensions; no ISCED-F field, CIP, SOC or occupation dimension inherent in these indicators. **Access:** aggregate records through API/browser/bulk; no individual microdata from UIS indicated. The changed 4.4.1 series definition in November 2026 needs series-level metadata review before time-series comparisons. [1] [2] [3]

### 9. Education expenditure and funding — SDG 4.5.4, SDG 4.5.6, UIS/ED/B

UIS/ED/B collects formal education expenditure from early childhood through tertiary (ISCED 0–8), by funding source (government, international, private), destination, level, transaction and nature. SDG 4.5.4 is expenditure per student by education level and source of funding; it combines expenditure and enrolment inputs. SDG 4.5.6 is expenditure by source of funding (public, private and international) as a share of GDP. The November 2026 availability table reports 4.5.4 at **1970–2026** and 4.5.6 at **1970–2026**. They capture system financing, not spending specifically on a field of study, graduate outcome or vacancy/job demand. “Private source of funding” is distinct from “private institution.” [1] [5]

The UIS annual education survey includes an expenditure questionnaire, while the finance MYDT uses underlying government expenditure data and covers 2010–2025 in the documented template. For UOE, FIN is an annual collection using cash accounting. Public/private/international funding and level are useful keys, but the series' actual national availability is uneven; no field-of-study dimension is standard. **Classification/linkage:** country + year + ISCED level + funding source and measure; no field or occupation. **Access:** aggregate data API/browser/bulk; national expenditure reports are indexed separately in UIS's repository. [1] [2] [3]

## Linkage design and limits

The most defensible UIS supply panel keys are country/geography identifier, reference year, ISCED 2011 level, ISCED-F 2013 field (for tertiary graduates), sex, and where available institution type. For attainment, add age group and immigrant-status/wealth/location disaggregation; for expenditure, add funding source and expenditure concept. API output includes an indicator code, geography ID, year, value, magnitude, qualifier and footnotes; its metadata includes the indicator definition, disaggregation metadata and availability. Export data in manageable indicator/geography/year slices because the API rejects queries exceeding 100,000 records. [2]

UIS data are aggregated country/series observations, not person-level education-to-job records. There is no UIS occupation/SOC join key and no CIP. Visa selection cannot be linked directly to a UIS record: country-year and field of study can join education output to other labour-demand or visa sources only after harmonizing geography, reference-year conventions, field classifications and tertiary-level definitions outside UIS. Treat aggregate ratios, graduate counts, and attainment stocks as different denominators and populations.

## Coverage, breaks, microdata and reuse cautions

The November 2026 release table explicitly says its year ranges span published observations and can contain gaps. The `years_2021_2026` entries therefore describe the intersection of the official national range with the analysis window, not an assertion that every country has every year. For series where UIS did not publish an indicator-specific range in the background document, exact 2021–2026 record years and first observation are marked unverified rather than guessed. The API can resolve them from the live default version by indicator ID, country and year. [1] [2]

The collection vintage also changed in 2026: the main release moved from September to November, followed by a May refresh rather than February. SFE is annual; UIS LITEA is biennial; household surveys, censuses, and learning assessments have their own irregular cycles. Don't infer source frequency from the annual database update. There are significant series-specific changes: 4.3.1 was split into formal/non-formal series in November 2026; 4.4.1 received new basic/above-basic ICT-skill series and discontinued some old activity series; 4.4.2 has no reference year after 2017 in the November table; 4.3.3 includes historical methodological breaks; and the OPRI enrolment-by-institution indicator replaced the earlier private-enrolment indicator in the February 2026 release. Check the relevant indicator and country notes before creating a continuous panel. [1]

UIS provides aggregated records for browser/API/bulk download. No public UIS facility for obtaining person-level student, graduate, attainment or job-outcome microdata was identified in the official sources reviewed. UIS uses household-survey microdata from source organizations to produce some aggregates; researcher microdata access is governed by those providers and their respective eligibility/registration/terms, not by the UIS aggregate download. This note does not assert a common access condition across DHS, MICS, ILO or national census sources. [1] [2] [3]

The UIS Data Browser terms license UIS work under **Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)**. Credit UIS, include the complete URL and extraction date, and check the terms for third-party material. The February 2026 background PDF states CC BY-SA 3.0 IGO for that publication; for the data extracts, the current Data Browser terms/API license state CC BY-SA 4.0. [1] [6] [7]

## References

[1]: https://download.uis.unesco.org/bdds/202611/UIS-Data-Release-Background-Doc-EN-Nov-2026.pdf "Background information on statistics in the UIS database November 2026"
[2]: https://api.uis.unesco.org/api/public/documentation/ "UIS Data API documentation"
[3]: https://databrowser.uis.unesco.org/resources/bulk "UIS Data Browser bulk data download"
[4]: https://www.uis.unesco.org/en/methods-and-tools/isced "International Standard Classification of Education and ISCED-F resources"
[5]: https://www.uis.unesco.org/en/methods-and-tools/sdg4-indicators "UIS SDG 4 indicator metadata index"
[6]: https://databrowser.uis.unesco.org/terms-and-conditions "UIS Data Browser terms and conditions"
[7]: https://www.uis.unesco.org/en/questionnaires "UIS Questionnaires"
[8]: https://databrowser.uis.unesco.org/ "UIS Data Browser"
[9]: https://www.uis.unesco.org/en/themes/education-literacy "UIS Education and Literacy"
