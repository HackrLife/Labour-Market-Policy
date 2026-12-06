# India: AISHE and Ministry of Education higher-education data

The All India Survey on Higher Education (AISHE) is an annual, institution-reported survey run by the Ministry of Education’s Department of Higher Education. It has been conducted since academic year 2010–11 and covers universities/university-level institutions, colleges, and standalone institutions. The survey collects information on institutions, student enrolment, programmes, examination results, staff, finance, and infrastructure. As of December 2026, the latest final reports posted are AISHE 2023–24 and 2022–23, released in July 2026; the final 2021–22 report is also available. The 2025–26 collection is open, but its being open is not evidence that results are already released. [1] [2]

## What is available for the project

The annual reports and report tables are the core public products. Their supply-side information covers enrolment by level, programme and broad discipline/subject; gender; state/UT; and, where reported, institutional type and management (including Government, Private Aided, and Private Un-aided). Counts of graduates are published as examination-result “out-turn” or “pass-out.” These are annual completion flows, not an enrolled-student stock. Conversely, enrolment tables measure students enrolled during an academic session, and institution tables measure institutions registered/responding in that survey year. [3] [4] [5]

AISHE is not a graduate labour-market survey. The reports and the published metadata do not provide linked graduate employment, unemployment, earnings, occupation, overqualification, employer-reported skill mismatch, or training-need outcomes. The relevant AISHE series therefore have `jobs_content = none`. Employment-related visa or labour-demand matching cannot be done directly with AISHE; occupation/SOC and employer-demand keys must come from another source. The AISHE field categories are broad Indian discipline/subject classifications, not CIP or an explicit ISCED-F 2013 taxonomy. No direct AISHE-to-SOC occupation crosswalk is published in the sources reviewed. [3] [4]

## Dataset and series inventory

### 1. Annual AISHE final reports and detailed tables: enrolment by level, programme and discipline

**Description and use.** The annual report tables give student counts by level and, in more detailed tables, programme and major discipline/subject. Examples in the 2021–22 report include Table 12 (undergraduate enrolment in major disciplines/subjects) and Table 13 (Ph.D., M.Phil. and postgraduate enrolment by major discipline/subject). The reports also include state-wise estimates, gender, social groups and enrolment by institutional or management type. Use these for education supply stocks, not graduate output. Where shown, discipline/subject enrolment is based on actual response; some aggregate and level-wise totals are estimated or use pooled prior-year responses to handle institutional nonresponse. [3] [4] [5]

**Coverage and keys.** Frequency is annual; survey-year coverage begins 2010–11, the first AISHE collection. The public final-report archive reviewed provides the in-window survey years 2021–22, 2022–23 and 2023–24. Latest available survey year is 2023–24. Geography includes India and state/UT; some detailed tables identify institutions. Unit is student/person counts (aggregated in published tables), with institutional and geographic count tables also available. Key variables include academic/survey year, state/UT, institution type, institution management, education level, programme, discipline/subject, gender, and enrolment count. [1] [3] [4] [5]

**Classification and linkage.** Internally, AISHE reports native levels such as undergraduate, postgraduate, Ph.D., M.Phil., diploma, PG diploma, certificate and integrated; subject groupings use AISHE’s own major discipline/subject terms. AISHE metadata says data published through UNESCO UIS uses ISCED level classification, but does not identify the in-country subject classification as ISCED-F 2013. Do not label AISHE’s raw fields as ISCED-F 2013, CIP or SOC without a documented crosswalk. Linkable keys are India/country and academic survey year, state/UT, AISHE education level, and AISHE discipline/subject or programme text/category. Occupation is absent. [3] [4]

**Access.** Public PDF reports and report-table workbooks are linked on AISHE’s final-report page. The reports are downloadable; the Excel report links open a web report interface. No public API was identified on the official sources reviewed. AISHE does not publicly disseminate unit-level data, so the downloadable tables are not institution/student microdata. [2] [3]

### 2. Annual AISHE examination results / “out-turn” / pass-out (graduates)

**Description and use.** AISHE reports examination-result counts as “out-turn,” “pass-out,” or students who passed out/were awarded degrees. The tables include level-wise, programme-wise and discipline/subject-wise counts, with some gender and state breakdowns. These are completion counts (annual graduate flow), not enrolment. For example, the 2021–22 report explicitly says its examination-result data concern students passing out/receiving a degree on or before 31 December 2021 for the previous academic year, 2020–21. This lag is essential when aligning completion counts to an academic-year series. [4] [5]

**Coverage and keys.** Annual reporting begins with AISHE in 2010–11; in the 2021–2026 analysis window the final reports are for survey years 2021–22, 2022–23 and 2023–24, latest 2023–24. The associated completion reference period is the previous academic session rather than necessarily the report’s survey-year label. Geography is India and state/UT, and tables aggregate by education level, programme and discipline/subject. Unit is persons completing/passing out, tabulated as aggregate counts. Key variables include survey year, result/reference academic year, state/UT, level, programme, discipline/subject, gender where shown, and pass-out count. [2] [4] [5]

**Classification and linkage.** Same native AISHE levels and discipline/subject groupings as the enrolment reports; no published CIP, ISCED-F 2013 field, or SOC occupation key. Use both survey year and the actual result academic year when joining to other sources. Country-year, field of study and level are feasible at the aggregate category level; occupation is not collected. [3] [4]

**Access.** Public report PDFs and Excel report interface; no publicly disseminated unit-level file or documented researcher microdata application route found in the official metadata. [2] [3]

### 3. Gross Enrolment Ratio (GER) and Gender Parity Index (GPI)

**Description and use.** AISHE defines higher-education GER as total enrolment, regardless of age, divided by the official population aged 18–23 for the academic year. GPI is female GER divided by male GER. Annual reports publish GER by state/UT, gender and social category. AISHE separately posts a revised time series titled “Time series for GER based on 2011 Pop Projection.” The separate PDF available on the official report page runs from 2011–12 through 2021–22; the 2023–24 final report also contains current GER tables and a time-series analysis, so the latest report-year GER coverage is 2023–24. [2] [3] [6]

**Coverage and keys.** Frequency is annual. GER’s underlying survey history starts with AISHE 2010–11, but the specific revised 2011-census-projection PDF starts 2011–12. For the analysis window, annual reports contain 2021–22, 2022–23 and 2023–24; the separately downloadable revised historical GER file contains 2021–22 only within the 2021–2026 window. Latest annual-report GER year is 2023–24. Unit is a percentage/ratio, by India or state/UT, gender and social group; not persons. Key variables are academic year, geography, gender, social group and GER/GPI value. [2] [3] [6]

**Classification and linkage.** GER is linked to India/country-year, state/UT, gender and age-group denominator (18–23) and sometimes social category. It is not broken down by field of study or occupation. The general AISHE level labels apply to the numerator; GER itself is an indicator, not an ISCED-F/CIP/SOC classification. A comparability break applies: through 2019–20 AISHE calculated GER/GPI using population projections based on the 2001 Census; from 2020–21 onward it uses 2011 Census population projections. AISHE says its historical time series was revised for comparability; use the revised series rather than mixing earlier unrevised figures. [3] [6]

**Access.** Public report tables and a public PDF time series; no API identified. [2] [6]

### 4. Institution stock and management/type counts

**Description and use.** AISHE reports counts of registered and responding higher-education institutions, including universities/university-level institutions, colleges and standalone institutions. Tables and report text distinguish management categories, enabling public/private splits where available. In the 2021–22 report, colleges are classified as Government, Private Aided or Private Un-aided; university management categories also distinguish Government and Private categories. These are institution stocks/counts, not student or graduate flows. [4] [5]

**Coverage and keys.** Annual since 2010–11; public in-window survey years are 2021–22, 2022–23 and 2023–24; latest 2023–24. Geography is India, state/UT and sometimes district or institution. Unit is institution. Key variables include academic/survey year, AISHE institution code where an institution listing is available, institution category/type, management, state/UT, district and registered/responded status. [1] [3] [4]

**Classification and linkage.** Institution type/management is an AISHE classification, not ISCED/CIP/SOC. The institution’s geography/year can be joined to aggregate enrolment where released, but institutional microdata are not public. Not a graduate outcome series. [3] [4]

**Access.** Public report tables and the public higher-education institution directory/dashboard. AISHE’s metadata explicitly states that unit-level data are not publicly accessible; the portal login is for data submission/account access and does not itself grant researcher access to confidential survey records. No general researcher microdata access conditions are documented in the official materials reviewed. [3] [7] [8]

### 5. AISHE institution-level Web DCF records (restricted collection microdata)

**Description and use.** The Web Data Capture Format is the annual collection system completed by institutional nodal officers. AISHE describes it as covering student enrolment, programmes, examination results, teaching/non-teaching staff, finance and infrastructure. The 2025–26 page lists separate blank forms for universities (DCF-I), colleges (DCF-II) and standalone institutions (DCF-III). It is the underlying institution-level collection, rather than a separate publicly downloadable research dataset. [1] [8] [9]

**Coverage and keys.** Annual since 2010–11, latest collection reference found: 2025–26 is open; the latest final published survey-year results remain 2023–24. Years 2021–22 to 2023–24 have final reports; 2024–25 and 2025–26 final results were not found on the official final-report archive as of December 2026. Unit is institution record; fields also include aggregated student/person counts. AISHE metadata identifies the unique AISHE institution code as a data identifier. The collection is India-wide and institution-based. [1] [2] [3] [8]

**Classification and linkage.** The forms use AISHE institution, programme, level, discipline/subject and demographic categories; metadata says ISCED level classification is used for data published through UIS. They do not supply an occupation/SOC field or graduate employment/earnings/overqualification/mismatch outcome. Institution code and academic year could link internal records if authorized; public researcher linkage is blocked by the absence of public unit-level data. [3] [8] [9]

**Access.** Institutions submit through the authenticated online portal. The metadata states that reports are published but unit-level data are not disseminated publicly, and that confidential identifying particulars are not disseminated. No public researcher microdata access process or application conditions are specified in the metadata, so such access should be recorded as unavailable/unverified rather than assumed. [3] [7] [8]

## Keys and analytical limits

A usable aggregate country-year key is `India` plus AISHE academic/survey year. For out-turn, retain the result academic year separately because the examination-result reference period can precede the survey year. AISHE also offers state/UT geography. Education level is linkable using the AISHE native labels. Field-of-study linkage is possible only at AISHE’s broad discipline/subject/programme group level; a defensible ISCED-F 2013/CIP mapping would require a separate crosswalk and may lose detail. There is no occupation/SOC key in AISHE, and therefore no within-source mapping to jobs, visa occupations, graduate earnings or skill demand. [3] [4] [5]

The data are institution-reported, not a sampled graduate follow-up. AISHE metadata notes nonresponse and estimation for some college enrolment figures; report estimates, actual responses and pooled prior-year values should not be treated as equivalent. GER’s population-projection break at 2020–21 must be documented in longitudinal analyses. [3] [4]

## References

[1]: https://aishe.gov.in/ "AISHE official homepage and survey scope"
[2]: https://aishe.gov.in/aishe-final-report/ "AISHE final reports and downloadable series"
[3]: https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2025/06/202601051722360630.pdf "AISHE Metadata"
[4]: https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2026/07/202607131602421770.pdf "AISHE Final Report 2023-24"
[5]: https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2025/06/2025060466438560.pdf "AISHE Final Report 2021-22"
[6]: https://cdnbbsr.s3waas.gov.in/s392049debbe566ca5782a3045cf300a3c/uploads/2025/06/202506041164303308.pdf "Time series for GER based on 2011 Population Projection"
[7]: https://aishe.gov.in/login/ "AISHE login"
[8]: https://aishe.gov.in/web-dcf/ "AISHE Web DCF forms and manuals"
[9]: https://www.education.gov.in/en/statistics-new?shs_term_node_tid_depth=384 "Ministry of Education AISHE statistics archive"
