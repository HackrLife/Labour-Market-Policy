# CPS microdata via IPUMS: AI and employment source map

**As-of date:** 6 December 2026. **Statistical source:** the U.S. Current Population Survey (CPS), collected jointly by the U.S. Census Bureau and the Bureau of Labor Statistics (BLS), accessed through the IPUMS CPS harmonized microdata service. This is one household-survey source, not a collection of employer surveys. IPUMS CPS provides person-level microdata, including basic monthly files, the Annual Social and Economic Supplement (ASEC), and topic supplements. Its integrated series begins in 1962 for ASEC and 1976 for monthly samples. [1] [2]

## Finding on AI content

No AI-specific question, AI-use/adoption measure, or official AI-exposure index appears in the IPUMS CPS Basic Monthly, ASEC, Computer and Internet Use, Job Tenure, or Displaced Worker materials reviewed. The Computer and Internet Use Supplement is relevant only as a **technology-use proxy**: examples include internet use for job searching and use of a computer/internet at home for work. Those items ask about internet/computer access or use, not artificial intelligence. “No AI question” is not equivalent to “AI exposure is zero.” No AI exposure score should be attributed to CPS/IPUMS unless a researcher separately links a derived indicator; such an indicator would be derived, not an official CPS statistic. [11] [12] [13]

A useful scope guard: Census Bureau reporting on workers’ AI use in 2026 identifies the source as the **March 2026 Household Trends and Outlook Pulse Survey (HTOPS)**, not CPS. It is therefore outside this CPS/IPUMS source inventory. [19]

## Dataset and series records

### 1. Basic Monthly CPS (BMS)

- **Description / unit / frequency:** Monthly CPS household survey microdata, with a person record for each household member. Core labor-force questions and basic demographics are collected monthly; most labor items apply to civilians aged 15 or older in current samples. National U.S. household sample; public-use state and other geography detail is variable-specific and can change over time. [1] [2]
- **Earliest collection / IPUMS coverage:** CPS began in 1940; IPUMS’s Basic Monthly samples begin in 1976. [2] [20]
- **AI content:** None; `first_ai_year = none`. The Basic Monthly questionnaire is not a measure of AI use, adoption, or occupational AI exposure.
- **Useful variables:** `EMPSTAT`, `LABFORCE`, `LOOKING`, `WHYUNEMP`, `DURUNEMP`, `OCC`, `IND`, `CLASSWKR`, `UHRSWORKT`, `AHRSWORKT`, `CPSIDP`, `YEAR`, `MONTH`, `MISH`, `WTFINL`. These support employment/unemployment, hours, occupation/industry, reasons for unemployment, and researcher-constructed month-to-month transitions. `WHYUNEMP` distinguishes unemployed people who lost a job, quit, completed a temporary job, re-entered the labor force, or sought a first job; it is not a complete employer-side separation count. [4] [5] [6] [16]
- **Availability in 2021–2026 / latest:** Monthly files are available in all six calendar years. IPUMS listed October 2026 as the latest BMS month by December 2026. October 2025 was not collected during the federal government shutdown; 2025 has other monthly files. Thus the available window is 2021–2024 full calendar years, 2025 without October, and January–October 2026 at the as-of date. [3] [4]
- **Classification:** U.S. Census occupational and industry codes, not ISCO-08/NACE and not literal SOC/NAICS codes. Census occupation codes are developed from the 2018 SOC; Census industry codes are developed from NAICS. Industry codes switch to the Census 2022 classification in 2025. For occupation, the IPUMS `OCC` coding scheme changes across periods (including 2011 and 2020 code regimes); current Census classification is SOC-derived. `OCC1950` and `IND1950` are IPUMS harmonized long-run recodes, not original current classifications. [5] [6] [7]
- **Access:** Free documentation and microdata extracts through IPUMS CPS; create an account/register and agree to conditions of use to generate extracts. IPUMS also provides online analysis; no general API or precompiled CPS table explorer is the principal microdata access route. [8] [9]
- **Direct links:** [IPUMS CPS home](https://cps.ipums.org/cps/); [Basic Monthly notes](https://cps.ipums.org/cps/bms_notes.shtml); [EMPSTAT](https://cps.ipums.org/cps-action/variables/EMPSTAT); [OCC](https://cps.ipums.org/cps-action/variables/OCC); [IND](https://cps.ipums.org/cps-action/variables/IND).

### 2. Annual Social and Economic Supplement (ASEC)

- **Description / unit / frequency:** Annual person-level CPS supplement, usually interviewed in February–April (the main fielding is commonly described as March). Contains the usual CPS labor-force data plus annual work experience, earnings, income, and related measures. The ASEC sample is U.S. persons/households, not firms. [1] [10]
- **Earliest collection / IPUMS coverage:** IPUMS ASEC samples begin in 1962. [1] [10]
- **AI content:** None; `first_ai_year = none`. There are no AI-use, adoption, task-exposure, or AI-impact questions in the ASEC materials reviewed.
- **Useful variables:** `EMPSTAT`, `OCC`, `IND`, `CLASSWKR`, `WKSWORK1`, `UHRSWORK1`, `INCWAGE`, `INCEARN`, `ASECWT`, and `ASECWTH`. The ASEC supports annual earnings/work-experience outcomes; its income and work-experience reference period is generally the prior calendar year, while labor-force status and occupation/industry can describe the interview-period/current or most recent job. Analysts must distinguish survey year from income-reference year. [10]
- **Availability in 2021–2026 / latest:** One ASEC sample for each survey year 2021, 2022, 2023, 2024, 2025, and 2026. IPUMS announced 2026 ASEC availability in September 2026, so the latest survey-year sample at the cutoff is 2026. [3] [10]
- **Classification / access:** Same Census OCC/IND code families described for BMS. Free registered IPUMS extract; use ASEC-specific person and household weights where appropriate. [8] [10]
- **Important historical breaks:** Major CPS redesign in 1994 altered labor-force question wording and collection mode. In 2003 CPS adopted Census 2000 occupation/industry codes. The 2014 ASEC had a redesign; IPUMS directs users to the related ASEC user note. These are older than the analysis window, but matter for longer baselines. [5] [10]
- **Direct links:** [ASEC notes](https://cps.ipums.org/cps/asec_sample_notes.shtml); [ASEC sample/variable documentation](https://cps.ipums.org/cps-action/variables/group/asec_work); [IPUMS revision log](https://cps.ipums.org/cps-action/revisions).

### 3. Outgoing Rotation Group / Earner Study (ORG), within BMS/ASEC

- **Description / unit / frequency:** Not a separate survey of firms; this is the CPS respondents in outgoing month-in-sample groups 4 and 8, approximately one-quarter of each monthly CPS sample. A household is interviewed four months, out for eight, then interviewed four more months. Earner Study questions are asked of employed civilian wage/salary workers, excluding the self-employed. Person-level monthly observations. [14]
- **Earliest collection / IPUMS coverage:** The outgoing-rotation-group questions began in 1979; the weekly/hourly earnings series began in 1982. [14] [15]
- **AI content:** None; `first_ai_year = none`.
- **Useful variables:** `EARNWEEK2` (usual weekly earnings), `HOURWAGE2` (hourly wage for hourly paid workers), `PAIDHOUR`, `UHRSWORKT` and `EARNWT`. These are the CPS’s strongest repeated current-pay outcomes in the requested period, but they are not available for all employed people: self-employed workers and non-ORG interview months are outside the relevant universe. [14] [15]
- **Availability in 2021–2026 / latest:** `EARNWEEK2` and `HOURWAGE2` are listed for 2021, 2022, 2023, 2024, 2025, and 2026; the current IPUMS page confirms BMS availability through October 2026. [3] [15]
- **Classification:** The linked person records use the Census occupation and industry codes described above; ORG pay questions themselves do not define an occupation/industry classification.
- **Breaks to note:** Beginning April 2023, the Census Bureau phased in rounding and privacy-protective earnings changes. IPUMS introduced `EARNWEEK2`/`HOURWAGE2` to harmonize rounded versions backwards; from April 2024, weekly earnings use a dynamic topcode based on the top 3% of earnings. Avoid comparing raw topcodes across months without applying the official guidance. The older unrounded `EARNWEEK` and `HOURWAGE` series were not updated after the 2023 change. [15]
- **Access:** Select the BMS/ASEC samples and ORG variables in a registered IPUMS CPS extract; use `EARNWT`. This is microdata, not a standalone employer wage series. [8] [14] [15]
- **Direct links:** [ORG notes](https://cps.ipums.org/cps/outgoing_rotation_notes.shtml); [EARNWEEK2](https://cps.ipums.org/cps-action/variables/EARNWEEK2); [HOURWAGE2](https://cps.ipums.org/cps-action/variables/HOURWAGE2).

### 4. Computer and Internet Use Supplement

- **Description / unit / frequency:** Sporadic CPS supplement sponsored by NTIA. Person-level records, although some older waves’ computer/internet questions were asked at household level and repeated for household members. U.S. households/persons. It is a technology-access/use supplement, not an AI module. [11]
- **Earliest collection / IPUMS coverage:** Technology questions appeared sporadically from 1984. Internet-use questions began in 1998. [11] [13]
- **AI content:** None; `first_ai_year = none`. The relevant variables are technology proxies only.
- **Useful variables:** `CIHFORWK` (home computer/internet use for work-related tasks), `CINTJBSR` (internet job searching), `CINETHP` (home internet access), `CIEMAIL` (email use), and the supplement weights `CISUPPWT`/`CIPWT` as applicable. The 2021 and 2023 files contain no explicit AI-use, generative-AI, adoption, or exposure question. [11] [12] [13]
- **Availability in 2021–2026 / latest:** November 2021 and November 2023 are available; no later wave is listed in IPUMS’s variable documentation as of the cutoff. Thus years available in the requested window are 2021 and 2023; latest is 2023. [12] [13]
- **Classification:** No occupation/industry classification of its own; link the respondent’s CPS `OCC`/`IND` only as contextual characteristics. Codes are Census CPS categories, not ISCO/NACE.
- **Wording/comparability:** Questions and universes vary across waves. For `CINTJBSR`, 1998/2000 asks regular home internet use for job searches, while later samples ask whether internet was used to search for jobs “this year” (anywhere). `CIHFORWK` wording/universes also changed historically. The recent 2021 and 2023 samples are not AI questions and should not be treated as a continuous AI adoption series. [12] [13]
- **Access:** Registered IPUMS extract; supplement-specific weights matter. [8] [11]
- **Direct links:** [Computer and Internet Use notes](https://cps.ipums.org/cps/compint_sample_notes.shtml); [CIHFORWK](https://cps.ipums.org/cps-action/variables/CIHFORWK); [CINTJBSR](https://cps.ipums.org/cps-action/variables/CINTJBSR).

### 5. Job Tenure and Occupational Mobility Supplement

- **Description / unit / frequency:** Person-level supplement asking about time with the current employer and, for eligible workers, work/occupation/industry a year earlier. Collected usually in January or February; IPUMS records biennial waves. U.S. civilian workers. [17]
- **Earliest collection / IPUMS coverage:** The earliest form was fielded in 1973; IPUMS data are available beginning with 1983. [17]
- **AI content:** None; `first_ai_year = none`.
- **Useful variables:** `JTYEARS` (tenure at current job), `JTYEARAGO` (employment one year ago for the stated eligible universe), `JTOCC` (occupation one year ago), `JTIND` (industry one year ago), `JTCLASS`, and `JTSUPPWT`. This offers retention/occupational-mobility measures, not a complete monthly separation rate. [17] [18]
- **Availability in 2021–2026 / latest:** January 2022, January 2024, and January 2026; latest 2026. The 2021 survey year itself has no Job Tenure supplement wave. [17] [18]
- **Classification / comparability:** Uses CPS Census occupation and industry codes; coding schemes change over time. `JTYEARS` has a topcode of 39 from 2012, and pre-1996 tenure measurement differs in precision. Within the requested 2022/24/26 waves, use the contemporary classification and note that tenure topcoding. [5] [6] [18]
- **Access:** Supplement variables in registered IPUMS extracts, using `JTSUPPWT`. [8] [17]
- **Direct links:** [Job Tenure notes](https://cps.ipums.org/cps/jt_sample_notes.shtml); [JTYEARS](https://cps.ipums.org/cps-action/variables/JTYEARS); [JTYEARAGO](https://cps.ipums.org/cps-action/variables/JTYEARAGO); [JTOCC](https://cps.ipums.org/cps-action/variables/JTOCC).

### 6. Displaced Worker Supplement

- **Description / unit / frequency:** Biennial January/February person-level supplement that collects information on people who lost or left a job in recent years, including characteristics of the lost job and subsequent work. Universe for the supplement is civilians aged 20 or older. [16]
- **Earliest collection / IPUMS coverage:** First survey is 1984; IPUMS’s revision log and variables document waves from 1984 onward. [16] [3]
- **AI content:** None; `first_ai_year = none`.
- **Useful variables:** `DWSTAT`, `DWLOSTJOB`, `DWREAS`, `DWOCC`, `DWIND`, `DWYEARS`, `DWWKSUN`, and `DWSUPPWT` (where available). These measure involuntary job displacement and elapsed time to another job for defined universes, rather than all employer separations or quit rates. Core BMS `WHYUNEMP` complements the supplement by distinguishing unemployed job losers from quitters and entrants. [16] [3]
- **Availability in 2021–2026 / latest:** January 2022, January 2024, and January 2026; latest 2026. [3]
- **Definition break:** Before 1994, the displaced-worker definition uses job loss/exit over five years; after 1994, it centers on layoffs or business shutdowns in the previous three years; from 1998, additional restrictions include not self-employed and not expecting recall within six months. This matters for long historical comparisons, but the 2022/24/26 waves share the later definition. [16]
- **Access:** Registered IPUMS extract; apply `DWSUPPWT` to DWS variables and respect universe/nonresponse flags. [8] [16]
- **Direct links:** [Displaced Worker notes](https://cps.ipums.org/cps/dw_sample_notes.shtml); [IPUMS revision log](https://cps.ipums.org/cps-action/revisions); [WHYUNEMP](https://cps.ipums.org/cps-action/variables/WHYUNEMP).

### 7. Contingent Worker Supplement (CWS)

- **Description / unit / frequency:** Irregular person-level CPS supplement on contingent work, expected job duration, independent contracting, temporary help, on-call work, and alternative employment arrangements. Useful for job-quality/arrangement outcomes, not AI use or skills. [21] [22]
- **Earliest collection / IPUMS coverage:** The supplement began in 1995. IPUMS’s documented CWS variables are listed for 1995, 1997, 1999, 2001, 2005, and 2017; latest CWS year present in that IPUMS variable availability is 2017. [21] [22]
- **AI content:** None; `first_ai_year = none`.
- **Useful variables:** `CWDEFNARR`, `CWDEFMED`, `CWDEFBRD`, `CWCONTRACTIC`, `CWCONTRACT`, `CWPDTAG`, `CWONCALL`, and `CWSUPPWT`. [21] [22]
- **2021–2026 availability caveat:** IPUMS’s CWS variable availability does not list any 2021–2026 sample. Separately, BLS confirms it collected a CWS in the July 2023 CPS. Since that 2023 wave is not reflected in the IPUMS `CWDEFNARR` availability table reviewed for this inventory, do not assume the July 2023 CWS variables are currently available from an IPUMS extract; verify the IPUMS sample/variable catalog before analysis. [22] [23]
- **Classification:** CPS Census OCC/IND categories can be used as job characteristics; the CWS measures work arrangement, not a job-skills taxonomy. [7] [21]
- **Access:** IPUMS extract for the waves actually listed; BLS’s July 2023 release is an official CPS publication but is distinct from confirming IPUMS-harmonized microdata availability. [8] [22] [23]
- **Direct links:** [CWS notes](https://cps.ipums.org/cps/contingent_sample_notes.shtml); [CWDEFNARR](https://cps.ipums.org/cps-action/variables/CWDEFNARR); [BLS 2023 CWS collection notice](https://www.bls.gov/cps/notices/2024/contingent-release-date.htm).

## What CPS/IPUMS does not provide for this question

- **Vacancies / job openings:** No CPS/IPUMS household-person record measures employer job openings. The source is a household labor-force survey, not a firm vacancy survey. Do not label CPS unemployed-person counts or job-search items as vacancies.
- **Direct skills and task content:** CPS occupation/industry, education, hours, and selected work arrangements are not a direct task/skill inventory. Occupational exposure measures built by joining external task taxonomies are derived indicators, not official CPS series.
- **Direct separations:** `WHYUNEMP`, Displaced Worker items, tenure, and linked CPSIDP records can support particular separation/mobility analyses, but each has a distinct universe and reference period. Any person-level transitions constructed by matching monthly records are researcher-derived, not an official CPS separation series; rotation, nonresponse, and matching attrition matter.
- **AI measures:** No explicit AI content exists in these CPS/IPUMS records through the 2026 samples reviewed. Do not use the computer/internet items as AI adoption or AI exposure measures.

## Access and licensing

IPUMS documentation is publicly viewable and data are supplied free of charge through registered-user extracts; registration and acceptance of the data-use conditions are required before an extract can be created. IPUMS also offers online analysis. This review did not identify a separate Creative Commons or other open-data licence grant, so the safe description is “free research access subject to IPUMS terms,” not “unconditionally public domain.” [1] [8] [9]

## References

[1]: https://cps.ipums.org/cps/ "IPUMS CPS overview"
[2]: https://cps.ipums.org/cps/bms_notes.shtml "IPUMS CPS Basic Monthly sample notes"
[3]: https://cps.ipums.org/cps-action/revisions "IPUMS CPS revisions and sample availability log"
[4]: https://cps.ipums.org/cps-action/variables/EMPSTAT "IPUMS CPS EMPSTAT documentation"
[5]: https://cps.ipums.org/cps-action/variables/OCC "IPUMS CPS OCC documentation"
[6]: https://cps.ipums.org/cps-action/variables/IND "IPUMS CPS IND documentation"
[7]: https://www.census.gov/programs-surveys/cps/technical-documentation/methodology/industry-and-occupation-classification.html "Census CPS industry and occupation classifications"
[8]: https://cps.ipums.org/cps/instructions.shtml "IPUMS CPS data extraction instructions"
[9]: https://cps.ipums.org/cps-action/faq "IPUMS CPS frequently asked questions"
[10]: https://cps.ipums.org/cps/asec_sample_notes.shtml "IPUMS CPS ASEC sample notes"
[11]: https://cps.ipums.org/cps/compint_sample_notes.shtml "IPUMS CPS Computer and Internet Use supplement notes"
[12]: https://cps.ipums.org/cps-action/variables/CIHFORWK "IPUMS CPS CIHFORWK documentation"
[13]: https://cps.ipums.org/cps-action/variables/CINTJBSR "IPUMS CPS CINTJBSR documentation"
[14]: https://cps.ipums.org/cps/outgoing_rotation_notes.shtml "IPUMS CPS Outgoing Rotation Group and Earner Study notes"
[15]: https://cps.ipums.org/cps-action/variables/EARNWEEK2 "IPUMS CPS EARNWEEK2 documentation"
[16]: https://cps.ipums.org/cps/dw_sample_notes.shtml "IPUMS CPS Displaced Worker supplement notes"
[17]: https://cps.ipums.org/cps/jt_sample_notes.shtml "IPUMS CPS Job Tenure supplement notes"
[18]: https://cps.ipums.org/cps-action/variables/JTYEARS "IPUMS CPS JTYEARS documentation"
[19]: https://www.census.gov/library/stories/2026/08/ai-use-at-work.html "Census Bureau 2026 AI use at work article identifying HTOPS source"
[20]: https://www.bls.gov/opub/hom/cps/history.htm "BLS Current Population Survey history"
[21]: https://cps.ipums.org/cps/contingent_sample_notes.shtml "IPUMS CPS Contingent Worker supplement notes"
[22]: https://cps.ipums.org/cps-action/variables/CWDEFNARR "IPUMS CPS CWDEFNARR documentation and availability"
[23]: https://www.bls.gov/cps/notices/2024/contingent-release-date.htm "BLS 2023 Contingent Worker Supplement collection notice"
