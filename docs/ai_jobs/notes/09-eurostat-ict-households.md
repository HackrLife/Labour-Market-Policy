# Eurostat ICT use in households and by individuals: AI and employment source map

**Source checked:** 6 December 2026. This note covers Eurostat’s annual survey on ICT use in households and by individuals (`isoc_i`) and tables directly derived from it. It does not add other statistical sources.

## What this source can measure

Eurostat’s household ICT survey began in 2002 and is fielded annually. It collects person-level ICT-use information and background characteristics such as age, sex, education and employment situation. The standard individual population is ages 16–74; some countries voluntarily cover older ages. Employment/occupation groups are useful stratifiers for describing who reports ICT or AI use, but the survey is not a labour-force or employer survey. Its AI questions are about a person’s conscious use of generative AI, not employer adoption, occupational exposure, task automation, or the effects of AI on employment. [1] [2]

The key timing point is unambiguous in Eurostat’s own 2026 publication: AI questions in the **household** survey were first included in 2025. The 2025 questionnaire asked whether a respondent had used named generative-AI tools to create content in the previous three months, what the purposes were (private, professional/work, formal education), and—of non-users—the main reason for not using them. Thus 2021 and 2024 do not provide comparable household-survey AI observations. References elsewhere to an AI questionnaire introduced in 2021 concern Eurostat’s separate **enterprise** ICT survey, not this source. [3]

As of the check date, the public individual AI tables show 2025 as their sole observation year; the latest observed year for this source’s direct AI measures is therefore 2025, not 2026. The 2026 Eurostat publication says the household questions were moved into a dedicated module for the 2026 survey and may expand, but no 2026 household AI observations were present in the tables checked. [1] [2] [3]

## Dataset records

### 1. Individuals – use of generative AI tools (`isoc_ai_iaiu`)

This is the principal direct AI-use table. Its four published indicators are use of generative AI tools in the last three months, and use for private, professional/work, and formal-education purposes. The 2025 instrument’s use question names examples (ChatGPT, Copilot, Gemini, LLaMA, Midjourney and DALL-E) and frames use as creating content such as text, images, programming code or videos. The survey deliberately narrows AI measurement to conscious, respondent-recognisable generative-AI use; it can miss AI embedded invisibly in other products. [1] [3]

The statistical unit is an individual; published estimates are percentages by country, year, and selected individual type. The table offers age and sex groups, employment-status groupings (including employed/self-employed/family workers and unemployed), and occupational aggregates (ICT versus non-ICT professionals; manual versus non-manual). The ICT survey metadata describe occupation using ISCO-08 at two-digit level, but the public AI table’s available occupation categories are broad aggregates, not a detailed 2-digit occupation-by-AI cross-tabulation. [1] [4]

- **Frequency/geography:** annual; EU and euro-area aggregates plus participating European countries (the Data Browser table exposes reporting-country values).
- **Earliest/latest observation:** 2025 / 2025. **First AI-specific collection:** 2025.
- **Years 2021–2026 available:** 2025.
- **Classification:** individual-type breakdowns; ISCO-08 occupation information is compressed to broad occupation groups in the published table; employment status is not an occupation classification.
- **AI content:** explicit, self-reported generative-AI use and purpose; not AI exposure or employer adoption.
- **Access:** Eurostat Data Browser, downloadable table formats, and Eurostat dissemination API.
- **Short citation/direct table:** Eurostat, “Individuals – use of generative AI tools” (`isoc_ai_iaiu`), accessed 6 December 2026. [1]

### 2. Individuals – reasons for not using generative AI tools (`isoc_ai_iaiuxr`)

This companion table reports the main reason non-users did not use generative AI in the preceding three months: no need; did not know the tools existed; did not know how to use them; privacy/security/safety concerns; or other. Published measures are percentages of individuals, percentages of recent internet users, or percentages of people who did not use generative AI, depending on the selected unit. It complements uptake analysis but contains no work outcome or job-exposure measure. [2] [3]

- **Frequency/geography:** annual; EU and euro-area aggregates plus participating European countries.
- **Earliest/latest observation:** 2025 / 2025. **First AI-specific collection:** 2025.
- **Years 2021–2026 available:** 2025.
- **Classification:** broad individual-type groups; occupation information is aggregated in the table as for `isoc_ai_iaiu`.
- **AI content:** explicit reason for non-use of generative AI.
- **Access:** Eurostat Data Browser, downloadable table formats, and Eurostat dissemination API.
- **Short citation/direct table:** Eurostat, “Individuals – reasons for not using generative AI tools” (`isoc_ai_iaiuxr`), accessed 6 December 2026. [2]

### 3. ICT household survey scientific-use microdata (`isoc_i`)

Eurostat makes scientific-use files for reference years 2008–2025 available for approved research. The underlying survey is annual (conducted since 2002) and combines ICT-use answers with person and household background data. This is the route most relevant to linking the 2025 AI responses to richer person-level employment and occupation characteristics, subject to variable availability, country coverage, and anonymisation in each year’s file. The survey metadata identify employment situation as a background variable and ISCO-08 at 2-digit level for occupation. The 2025 AI items are available only from that wave onward; earlier waves can supply background covariates and non-AI survey measures but no Eurostat household AI variable. [4] [5]

- **Unit:** person and household records; not job, vacancy, establishment, or firm records.
- **Frequency/geography:** annual survey; EU Member States, EFTA and candidate countries, with country-year file availability varying.
- **Earliest/latest available microdata year:** 2008 / 2025. The overall survey began in 2002, but Eurostat’s listed scientific-use files start in 2008.
- **Years 2021–2026 available:** 2021, 2022, 2023, 2024, 2025.
- **First AI-specific collection:** 2025.
- **Classification:** ISCO-08 occupation (2-digit in survey metadata), ISCED 2011 education, plus employment situation and other individual/household attributes; microdata anonymisation may reduce detail.
- **Access:** restricted to scientific purposes. Eurostat requires the research organisation to be recognised and a research proposal approved; files are partially anonymised scientific-use files, and country-year availability should be checked before applying. Eurostat states that research-entity recognition takes about four weeks and project-access processing about 8–10 weeks. [5] [6]
- **Short citation/direct access:** Eurostat, “Survey on the use of ICT in households and by individuals – Microdata,” accessed 6 December 2026. [5]

### 4. Individuals’ level of digital skills, from 2021 onwards (`isoc_sk_dskl_i21`)

This is a relevant skills covariate, not an AI measure or a labour-market outcome. It is a derived Digital Skills Indicator 2.0 (DSI 2.0), based on selected internet/software activities assumed to demonstrate skills across information and data literacy; communication and collaboration; digital content creation; safety; and problem solving. It provides basic, above-basic and combined levels for components and overall skills. Eurostat explicitly describes these indicators as proxies for people’s digital skills. [7] [8]

The table is annual-frequency metadata but currently has data only for 2021, 2023 and 2025. It publishes percentages by country and individual type; the indicator is not limited to employed persons and does not measure job-specific skills. [7] [8]

- **Unit:** individual-level population estimates (percentages), country × year × individual subgroup.
- **Frequency/geography:** annual collection framework; Eurostat dissemination every two years in the available series; EU and participating European countries.
- **Earliest/latest observation:** 2021 / 2025. **First AI-specific collection:** none.
- **Years 2021–2026 available:** 2021, 2023, 2025.
- **Classification:** derived DSI 2.0 activity-based categories; not an occupation classification.
- **AI content:** none. This is a digital-skills proxy, not an AI-use or AI-exposure proxy.
- **Access:** Eurostat Data Browser, table download, and dissemination API.
- **Break:** Eurostat says the DSI methodology changed substantially in 2021 to align with Digital Competence Framework 2.0; 2021 begins a new series. Do not splice it unadjusted to the earlier DSI table. [8]
- **Short citation/direct table:** Eurostat, “Individuals’ level of digital skills (from 2021 onwards)” (`isoc_sk_dskl_i21`), accessed 6 December 2026. [7]

### 5. Use of ICT at work and activities performed (2018) (`isoc_iw_ap`)

This one-off 2018 table is historical work-task context. Its indicators include use of computers/portable devices or computerized machinery at work, and activities such as exchanging email or entering data in databases, creating/editing electronic documents, using work social media, receiving tasks/instructions through apps, occupational-specific software, and developing or maintaining IT systems/software. These are self-reported ICT use/task measures; none asks about AI. They can document a pre-AI digital-work baseline but cannot provide a 2021–2026 task trend or AI-exposure measure. [9]

- **Unit:** person-based percentages (including relevant worker denominators), country × 2018 × individual subgroup.
- **Frequency/geography:** annual-frequency table with a single observation year, 2018; EU-country reporting and aggregate.
- **Earliest/latest observation:** 2018 / 2018. **First AI-specific collection:** none.
- **Years 2021–2026 available:** none.
- **Classification:** ICT survey individual-type groups; the survey’s occupation background uses ISCO-08, but the table is not an occupation-level job count.
- **AI content:** none.
- **Access:** Eurostat Data Browser and downloadable table formats / API.
- **Short citation/direct table:** Eurostat, “Use of ICT at work and activities performed (2018)” (`isoc_iw_ap`), accessed 6 December 2026. [9]

### 6. Impact of ICT on tasks and skills (2018) (`isoc_iw_imp`)

This one-off 2018 table asks workers about how computerised equipment and software relate to their tasks and skills. Indicators cover whether main job tasks changed; learning new software/equipment; further training or perceived skill fit; involvement in choosing/modifying/testing work technology; changes in repetitive task time; autonomy in organising tasks; performance monitoring; time spent acquiring skills; collaboration; and irregular hours. These are respondent-reported perceived effects of ICT generally, not AI effects. They are a historical benchmark only. [10]

- **Unit:** person-based percentages, usually among workers who use computers, portable devices or computerized equipment, country × 2018 × individual subgroup.
- **Frequency/geography:** annual-frequency table with a single observation year, 2018; EU-country reporting and aggregate.
- **Earliest/latest observation:** 2018 / 2018. **First AI-specific collection:** none.
- **Years 2021–2026 available:** none.
- **Classification:** ICT survey individual-type groups; ISCO-08 is the underlying occupational classification in the survey metadata, but detailed occupation is not the table’s unit.
- **AI content:** none.
- **Access:** Eurostat Data Browser and downloadable table formats / API.
- **Short citation/direct table:** Eurostat, “Impact of ICT on tasks and skills (2018)” (`isoc_iw_imp`), accessed 6 December 2026. [10]

## What is missing for labour-market outcomes

Within this source there is no annual employment count/rate series designed as a labour-market outcome; no wages or earnings series; no vacancies, hires, separations, job transitions, or employer-level adoption series; and no AI exposure index or task-level measure of AI substitution. Employment situation and occupation are individual background variables and subgroup dimensions, not longitudinal employment outcomes. The “professional (work) purposes” AI indicator is an individual’s reported purpose for using generative AI, not the share of firms or jobs adopting AI. The 2018 ICT task/impact tables are not AI-specific and are outside the 2021–2026 analysis window. These limits mean the source is useful for estimating subgroup differences in reported AI use from 2025 and for contextual digital-skills/work-task measures, but not for estimating AI’s employment or wage effects by itself. [1] [3] [4] [9] [10]

## Breaks, question changes, and comparability

The household AI questionnaire has no 2021 or 2024 baseline. The first Eurostat household AI collection is a 2025 generative-AI-only baseline, so no wording trend or change in AI adoption can be calculated across 2021, 2024 and 2025. The survey design prioritises conscious use of recognisable generative AI and may miss AI features used without respondents’ awareness. Eurostat reports that for the 2026 survey the AI questions were moved to a dedicated module expected to expand; since the public AI tables checked still contain 2025 only, any 2026 question changes and 2026 estimates remain unverified/unavailable in this snapshot. [1] [3]

The survey itself is annual, but modules vary by year: the official microdata page lists e-skills in 2021, 2023 and 2025; ICT at work and digital skills topics in 2018; and other rotating subjects. Its survey background uses ISCO-08 (2-digit) occupation, while released AI tables expose coarser occupation aggregates. Country participation and optional age coverage vary. The DSI table begins a different methodology in 2021, and the 2018 work tables do not repeat later. [4] [5] [8]

## References

[1]: https://ec.europa.eu/eurostat/databrowser/view/isoc_ai_iaiu/default/table?lang=en "Eurostat table isoc_ai_iaiu"
[2]: https://ec.europa.eu/eurostat/databrowser/view/isoc_ai_iaiuxr/default/table?lang=en "Eurostat table isoc_ai_iaiuxr"
[3]: https://ec.europa.eu/eurostat/documents/7870049/23260410/KS-01-26-009-EN-N.pdf "Eurostat publication on AI technologies and ICT surveys"
[4]: https://ec.europa.eu/eurostat/cache/metadata/EN/isoc_i_simsih2_se.htm "Eurostat ICT household survey metadata"
[5]: https://ec.europa.eu/eurostat/web/microdata/collections-research/survey-ict-use-households-individuals "Eurostat ICT survey microdata"
[6]: https://ec.europa.eu/eurostat/web/microdata/overview "Eurostat microdata access overview"
[7]: https://ec.europa.eu/eurostat/databrowser/view/isoc_sk_dskl_i21/default/table?lang=en "Eurostat table isoc_sk_dskl_i21"
[8]: https://ec.europa.eu/eurostat/cache/metadata/en/isoc_sk_dskl_i21_esmsip2.htm "Eurostat digital-skills metadata"
[9]: https://ec.europa.eu/eurostat/databrowser/view/isoc_iw_ap/default/table?lang=en "Eurostat table isoc_iw_ap"
[10]: https://ec.europa.eu/eurostat/databrowser/view/isoc_iw_imp/default/table?lang=en "Eurostat table isoc_iw_imp"
[11]: https://ec.europa.eu/eurostat/help/copyright-notice "Eurostat copyright and reuse policy"

## Reuse

Eurostat authorises reuse of its statistical data, metadata, publications and dissemination tools for commercial and non-commercial purposes, subject to acknowledging the source and checking any dataset-specific notice or exception. Cite datasets using the dataset DOI and access date; Eurostat’s general product-reuse guidance does not itself establish a separate Creative Commons licence for each dataset. [11]
