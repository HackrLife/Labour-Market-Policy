# China: Ministry of Education statistics and NBS education data

**Source family:** China Ministry of Education (MOE) statistical publications and the National Bureau of Statistics of China (NBS) education series. **Review date:** 6 December 2026.

The strongest public series for education supply are annual counts of graduates, entrants and students enrolled, by education type and level. MOE also publishes selected field-of-study tables and tables that separate non-government/private institutions. NBS provides national and provincial annual education series, including long-run graduate counts. Neither agency's ordinary aggregate tables provide a joined graduate-by-field-by-occupation labour-market file. The MOE and NBS tables should therefore be treated as education-supply inputs, not as complete education-to-work outcomes data.

In the MOE statistics pages, *graduates* are a completed annual flow, *entrants* are a new annual flow, and *enrolment* is a student stock. Tables may additionally give *estimated graduates for next year*. That estimate is not a count of graduates already completed. The national MOE 2024 table makes the three main measures distinct, and the 2025 statistical bulletin reports the same basic distinction for broad levels. [1] [2]

## Dataset records

### 1. MOE, Number of Students of Formal Education by Type and Level

This annual national table reports graduates, entrants and enrolled students for postgraduate, ordinary undergraduate, vocational undergraduate and short-cycle tertiary, adult and web-based tertiary, secondary, compulsory, special, pre-school and other school categories. It is the broadest MOE table for annual education supply. It is not field-coded. The 2024 table is in persons and shows the different student types explicitly. [1] [2]

- **Unit / frequency / geography:** Person; annual; China national. MOE also publishes regional statistical tables, but the linked page is the national aggregate.
- **Earliest year:** **Unverified for this particular table series.** The MOE landing page identifies annual editions but does not state when this exact table began. Do not infer a start date from the wider history of Chinese education statistics.
- **Latest year and period coverage:** Detailed yearbook table verified through 2024. MOE's 2025 statistical bulletin, published 6 July 2026, provides updated national counts by broad education level, so 2025 is available in summary form. The 2025 detailed annual table was not verified as published by 6 December 2026. Available for analysis: 2021–2024 at detailed table level and 2025 in the bulletin's broader categories; no 2026 annual outcome.
- **Classification:** Native MOE education types and levels. No ISCED 2011 level crosswalk is included in the table; it does not use ISCED-F 2013, CIP or SOC.
- **Jobs content:** None. This is education supply only.
- **Key variables:** `reference_year`, `education_type`, `education_level`, `graduates`, `entrants`, `enrolment`.
- **Linkage keys:** `country-year` (China and reference year), `education level`; no field-of-study or occupation key. Provincial education pages can support a province-year version where corresponding regional table exists.
- **Access:** Public web tables, no API or microdata file documented on the table. The page is an aggregate table, not a school- or person-level extract.
- **Direct URL:** [MOE 2024 formal-education table](http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/202603/t20260319_1431433.html); [MOE 2024 national-statistics index](http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/); [MOE 2025 statistical bulletin](http://www.moe.gov.cn/jyb_sjzl/sjzl_fztjgb/202607/t20260706_1442870.html). [1] [2] [3]

### 2. MOE, Number of Students of Non-government Education by Type and Level

This separate table is important for distinguishing private/non-government supply from the all-institution total. It reports graduates, entrants and enrolled students by level/type, including postgraduate, academic undergraduate, vocational higher education, adult higher education, senior secondary, secondary vocational, compulsory, special and pre-school education. Its 2024 version gives graduate and enrolment counts, not just institution counts. [4]

- **Unit / frequency / geography:** Person; annual; China national.
- **Earliest year:** **Unverified for this exact series.** The official table page does not identify its first collection year.
- **Latest year and period coverage:** Detailed table verified for 2024. Detailed 2021–2024 coverage should be taken from each year's annual edition; the current 2024 table is directly verified here. MOE's 2025 bulletin gives non-government school counts and enrolled-student totals and selected levels, but not a comparable private graduate flow by every level. Thus, the detailed flow table is latest 2024; 2025 public/private stock summaries are available separately. No 2026 annual outcome.
- **Classification:** Native Chinese school type and education-level categories; not ISCED 2011, ISCED-F 2013, CIP or SOC.
- **Jobs content:** None.
- **Key variables:** `reference_year`, `institution_ownership` (non-government), `education_type`, `education_level`, `graduates`, `entrants`, `enrolment`.
- **Linkage keys:** `country-year`, `education level`; no field-of-study or occupation. This table can be compared with the total formal-education table to study private/public shares, while avoiding a denominator mismatch.
- **Access:** Public aggregate table on MOE website; no microdata or API described.
- **Direct URL:** [MOE 2024 non-government student table](http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/202603/t20260319_1431431.html); [MOE 2024 annual table index](http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/); [2025 MOE bulletin](http://www.moe.gov.cn/jyb_sjzl/sjzl_fztjgb/202607/t20260706_1442870.html). [1] [4] [3]

### 3. MOE, regular undergraduate students by academic discipline

MOE's *Number of Regular Students for Normal Courses in HEIs by Discipline* table provides actual graduates, entrants, current enrolment and estimated graduates for the next year by undergraduate academic discipline. The table distinguishes broad discipline groups such as philosophy, economics, law, education, literature, history, science, engineering, agriculture, medicine, management and arts. It is more useful for field-of-study supply than the broad all-level table. A directly verified 2022 table covers regular undergraduate programmes; the 2021 national statistics archive also lists the same subject-level table. [5] [6]

- **Unit / frequency / geography:** Person; annual; national aggregate.
- **Earliest year:** **Unverified.** The MOE pages confirm archived field tables for 2021 and 2022, but do not give the first year of collection.
- **Latest year and period coverage:** 2021 and 2022 directly verified for this field-by-discipline table. No 2023–2026 regular-undergraduate-by-discipline table was verified in the current MOE national index. General 2024 and 2025 undergraduate counts exist, but are not a replacement for field-specific observations.
- **Classification:** MOE's native undergraduate discipline categories, not ISCED-F 2013, CIP or SOC. The classification is broad field/discipline, not occupation. The 2024 undergraduate-major directory contains major codes, but the aggregate table is not itself a major-level dataset and the pages do not provide a direct crosswalk from its aggregated fields to ISCED-F or CIP. [7]
- **Jobs content:** None.
- **Key variables:** `reference_year`, `discipline`, `graduates`, `entrants`, `enrolment`, `estimated_graduates_next_year`; selected tables also give sex and normal-teacher-student subgroups.
- **Linkage keys:** `country-year`, `field of study` (MOE discipline group), `education level` (regular undergraduate); no occupation. Use actual `graduates` for completed annual supply; keep `estimated_graduates_next_year` separate.
- **Access:** Public MOE tables; no open microdata/API documented.
- **Direct URL:** [MOE 2022 regular-undergraduate discipline table](http://www.moe.gov.cn/jyb_sjzl/moe_560/2022/quanguo/202401/t20240110_1099511.html); [MOE 2021 national index](http://www.moe.gov.cn/jyb_sjzl/moe_560/2021/quanguo/index_1.html). [5] [6]

### 4. MOE, postgraduate students by academic field

The MOE postgraduate field table reports actual graduates, entrants, enrolled students and estimates of graduates for the next year, disaggregated by doctoral and master's degree and academic field. A total table and provider-specific versions distinguish academic higher-education institutions from research institutes. The 2021 table also distinguishes academic versus professional degrees and includes a cross-disciplinary row. A 2022 total table is directly verified. [8] [9]

- **Unit / frequency / geography:** Person; annual; China national. Separate tables distinguish provider type rather than province.
- **Earliest year:** **Unverified for the field series.** Directly verified annual field tables cover 2021 and 2022.
- **Latest year and period coverage:** 2021 and 2022 directly verified for field-level postgraduate data. Later general postgraduate totals are reported, but no later field-by-discipline postgraduate table was verified in the MOE index. Latest confirmed field table year: 2022.
- **Classification:** MOE academic-field categories, not ISCED-F 2013, CIP or SOC. A material comparability break is possible from 2023: the 2022 Graduate Education Discipline and Specialty Catalogue became effective in 2023; new recruitment/training was to follow the new catalogue, while existing students and students entering in September 2023 under earlier recruitment continued under the old fields. The public aggregate table does not supply a historical crosswalk. [10]
- **Jobs content:** None.
- **Key variables:** `reference_year`, `academic_field`, `degree_level` (doctoral/master's), `degree_type` (academic/professional, where shown), `provider_type`, `graduates`, `entrants`, `enrolment`, `estimated_graduates_next_year`, `sex`.
- **Linkage keys:** `country-year`, `field of study`, `education level`; provider type on separate pages. No occupation key.
- **Access:** Public aggregate tables, including separate total/provider tables; no microdata/API documented.
- **Direct URLs:** [MOE 2021 postgraduate students by field, academic HEIs](http://www.moe.gov.cn/jyb_sjzl/moe_560/2021/quanguo/202301/t20230103_1037979.html); [MOE 2021 postgraduate students by field, total](http://www.moe.gov.cn/jyb_sjzl/moe_560/2021/quanguo/202301/t20230103_1037980.html); [MOE 2022 postgraduate students by field, total](http://www.moe.gov.cn/jyb_sjzl/moe_560/2022/quanguo/202401/t20240110_1099524.html); [2022 graduate-field catalogue notice](http://www.moe.gov.cn/srcsite/A22/moe_833/202209/t20220914_660828.html). [8] [9] [10]

### 5. MOE, secondary vocational students by field of education

This field table is a direct vocational-supply series. The 2024 version reports graduates, entrants, enrolment and estimated graduates next year by vocational education field. It includes agriculture, resources/environment/security, energy/materials, civil construction, equipment manufacturing, biological/chemical, transport, electronics/information, health, finance/trade, tourism, culture/arts, education/sport, public security/justice, public administration and other categories. The 2021 archive also lists the subject table. The 2024 page separates certificates among graduates in addition to the headcount columns, so avoid treating certificate counts as graduate counts. [11] [12]

- **Unit / frequency / geography:** Person; annual; China national.
- **Earliest year:** **Unverified.** MOE confirms a 2021 archive and 2024 table, but neither page establishes the first collection year.
- **Latest year and period coverage:** Directly verified field-specific tables for 2021 and 2024. 2022–2023 field tables were not individually verified here; do not fill these years by interpolation. The table series' latest directly verified year is 2024. The 2025 MOE bulletin provides secondary-vocational totals but not the same field distribution. [3]
- **Classification:** MOE vocational education field groups (major fields); not ISCED-F 2013, CIP or SOC. Names and grouping should be checked year by year before constructing a panel; the 2024 page does not provide a crosswalk to the 2021 taxonomy.
- **Jobs content:** None. Field supply is not a skills-shortage or training-needs measure.
- **Key variables:** `reference_year`, `vocational_field`, `graduates`, `entrants`, `enrolment`, `estimated_graduates_next_year`, `vocational_certificates`, `vocational_skill_level_certificates`.
- **Linkage keys:** `country-year`, `field of study` (MOE vocational field), `education level` (secondary vocational); no occupation key.
- **Access:** Public MOE aggregate table; no public unit-record or API access documented.
- **Direct URLs:** [MOE 2024 secondary vocational field table](http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/202603/t20260318_1431294.html); [MOE 2021 table](http://www.moe.gov.cn/jyb_sjzl/moe_560/2021/quanguo/202301/t20230103_1037922.html); [MOE 2024 index](http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/index_2.html). [11] [12] [1]

### 6. MOE, gross enrolment ratios by education level

The MOE historical *Gross Enrolment Rate of Education by Level* table reports percentages for primary, junior secondary, senior secondary and higher education, with the associated age ranges in the table headings. The MOE page directly shows a historical series from 1991 through 2013. Later annual statistical bulletins continue reporting relevant gross rates; the 2025 report published in July 2026 states pre-school gross enrolment at 92.9%, senior-secondary gross enrolment at 92.0% and higher-education gross enrolment at 61.3%. [13] [3]

- **Unit / frequency / geography:** Percent; annual; China national.
- **Earliest year:** 1991, the first year shown in the official historical table. The current report series may extend further back for other education measures, but 1991 is the verified start of this particular linked table.
- **Latest year and period coverage:** 2025 latest in the MOE annual bulletin; 2026 not yet an annual outcome. Years 2021–2025 are reported in annual releases; the static linked historical table itself ends at 2013 and must be paired with later annual bulletins. 2021–2025 are all within the analysis window.
- **Classification:** MOE level/age-group indicator; no ISCED 2011 harmonized series or field classification. Not applicable to ISCED-F, CIP or SOC.
- **Jobs content:** None.
- **Key variables:** `reference_year`, `education_level`, `gross_enrolment_rate_percent`, `reference_age_group`.
- **Linkage keys:** `country-year`, `education level`; no field or occupation.
- **Access:** Public MOE historical table and bulletins; no microdata/API.
- **Direct URLs:** [MOE historical gross-enrolment table](http://www.moe.gov.cn/jyb_sjzl/moe_560/s8492/s8493/201412/t20141216_181724.html); [MOE 2025 statistical bulletin](http://www.moe.gov.cn/jyb_sjzl/sjzl_fztjgb/202607/t20260706_1442870.html). [13] [3]

### 7. NBS, annual education series in National Data and the China Statistical Yearbook

NBS directs users to its National Data annual education series for *number of graduates by level and type of school* and related school/student measures. NBS confirms that its national graduate-count series had selectable observations back to 1949 in a 2020 official response. The NBS portal also has province-level annual education data. The NBS 2025 Statistical Communiqué gives the latest national education totals for 2025, including annual graduates, entrants and enrolled stocks across broad school levels. [14] [15] [16]

- **Unit / frequency / geography:** Persons and schools/institutions; annual; national and provincial series where the portal provides them.
- **Earliest year:** 1949 for the NBS annual school-graduate series, according to the official NBS response that identified the 1949–2019 selectable time range. Exact start dates can vary by indicator; do not assume every school-level subseries begins in 1949. [14]
- **Latest year and period coverage:** 2025 is available in the NBS Statistical Communiqué released in February 2026. The dynamic National Data portal may have a different refresh date for each indicator; the portal's current extract did not expose a static metadata range. For the analysis window, the annual series have 2021–2025 national observations; 2026 is not available as a completed annual year. The 2025 bulletin is a broad-level summary, not a complete discipline table.
- **Classification:** NBS school types and Chinese education levels. The NBS series does not provide ISCED-F 2013, CIP or SOC fields, nor a published ISCED 2011 crosswalk in the cited pages.
- **Jobs content:** None in the education series. NBS employment/wage tables are not joined to graduate field and level in this source family.
- **Key variables:** `reference_year`, `region` (where regional version exists), `school_type`, `education_level`, `number_of_schools`, `entrants`, `enrolment`, `graduates` (indicator availability varies by table).
- **Linkage keys:** `country-year`; province-year in regional series; education level and school type. No field-of-study or occupation key.
- **Access:** Public interactive National Data website and public yearbook tables; data are queried/exported from portal or read in yearbook tables. No public API contract was verified. NBS's answer directs users to the portal and explicitly points to national annual and provincial annual education data. [15] Microdata is separate and restricted; see access caveat below.
- **Direct URLs:** [NBS National Data portal](https://data.stats.gov.cn/); [NBS response on annual national graduates 1949–2019](https://www.stats.gov.cn/hd/lyzx/zxgk/202405/t20240524_1953630.html); [NBS response on provincial annual education data](https://www.stats.gov.cn/hd/lyzx/zxgk/202405/t20240524_1953620.html); [NBS 2025 Statistical Communiqué](https://www.stats.gov.cn/zwfwck/sjfb/202602/t20260228_1962662.html). [14] [15] [16]

### 8. NBS, population aged 6 and over by educational attainment, sex and region

The NBS China Statistical Yearbook 2024 contents list a table on population aged six and over by sex, educational attainment and region, for 2023. This is a human-capital stock indicator, not an annual graduate cohort series. It can help describe the qualified resident population, but it has no field-of-study dimension and is not a graduate labour-market outcome. [17]

- **Unit / frequency / geography:** Persons (published table's unit should be checked in the individual table); periodic population observation rather than an annual graduate flow; China by region.
- **Earliest year:** **Unverified for the comparable attainment table.** The direct yearbook index establishes a 2023 observation. Do not infer its first comparable year from the date of the first population census.
- **Latest year and period coverage:** 2023 observation in the NBS 2024 Statistical Yearbook; no 2024–2026 comparable attainment table was verified in this edition. It falls within the 2021–2026 window only for 2023. The seventh population census (2020) is a separate, older benchmark and is not the same annual 2023 table.
- **Classification:** NBS educational-attainment categories, not an ISCED 2011 or ISCED-F 2013 crosswalk; no CIP or SOC.
- **Jobs content:** None. The described table does not include employment, earnings, occupation, mismatch or training need.
- **Key variables:** `reference_year`, `region`, `sex`, `educational_attainment`, `population_age_6_plus`.
- **Linkage keys:** `country-year`, region and education attainment level; no field of study or occupation.
- **Access:** Public yearbook contents/data tables; aggregate only. No microdata access through this table.
- **Direct URL:** [NBS 2024 Statistical Yearbook contents](https://www.stats.gov.cn/sj/ndsj/2024/left_.htm) (Population table 2-13). [17]

### 9. MOE, university graduate employment-quality annual reports

MOE instructed universities to compile and publish annual graduate employment-quality reports from the 2013 graduating cohort onward. Required basic content includes graduate size and structure, employment rate and destination/flow. The rules say reports should include analysis and education feedback on recruitment, majors and training. Individual universities publish their own reports through their websites, employment portals or the national student employment service platform. This creates useful institution-specific evidence, but it is not a single, standardized national data table. [18]

- **Unit / frequency / geography:** Graduate cohort, usually reported by institution; annual; institution-level coverage varies. National coverage is not a consistent province/country-year file.
- **Earliest year:** 2013, when MOE directed institutions to start publishing reports.
- **Latest year and period coverage:** The reporting rule is annual, with reports to be published by year-end. It does not establish which institution reports for each cohort are currently available. For 2021–2025, report coverage must be checked institution by institution; 2026 cohort outcome is not yet a year-end report. A comprehensive actual-publication year range is **unverified**.
- **Classification:** Institution-specific, often majors/programmes and destinations where the report supplies those details. No standardized ISCED 2011/ISCED-F/CIP/SOC coding requirement appears in the MOE notice.
- **Jobs content:** Employment rate and job destination/flow at a basic level; earnings, unemployment definition, occupational coding, overqualification and skills mismatch are not requirements in the cited national report rule. Some reports may contain additional detail, but cross-institution comparability must not be assumed.
- **Key variables:** `graduation_year`, `institution`, `graduate_size`, `graduate_structure`, `employment_rate`, `employment_destination_or_flow`, `education_feedback`; additional variables vary by report.
- **Linkage keys:** `year`, sometimes institution and major/field; occupation/standard industry code not guaranteed. For visa selection, neither a person-level migration key nor foreign-student country of origin is established by the reporting rule.
- **Access:** Public institution-by-institution web publications when released; no national microdata release or common machine-readable data product documented in the notice.
- **Direct URL:** [MOE notice on annual university graduate employment-quality reports](http://www.moe.gov.cn/srcsite/A15/s3265/201311/t20131105_159491.html). [18]

### 10. National College Graduate Employment Status Statistical Survey

The NBS-published survey system is an official graduate-employment data collection designed to measure graduate destinations, non-employment and hiring employers. Its target population is graduates of ordinary colleges' regular undergraduate, short-cycle tertiary and postgraduate programmes, plus employers who hired them. The published methodology says it is a sample survey, uses administrative records and computer-assisted telephone interviews, and sends results by letter to provincial education departments and the Xinjiang Production and Construction Corps. [19]

- **Unit / frequency / geography:** Sampled graduate and employing unit; intended national survey with provincial education departments receiving results. The public methodology does not specify a published annual data series or sample size.
- **Earliest year:** The NBS methodology page is dated 2020-12-16 and identifies the 2020-approved survey system; the actual first fieldwork year is **unverified**.
- **Latest year and period coverage:** No public results for 2021–2026 were verified. The method page does not give a current data-release schedule or confirm that the same approval remains in force through 2026. Treat all actual collection years in the analysis window as **unverified**, not as observed public data.
- **Classification:** The method page does not specify ISCED, ISCED-F, CIP or SOC field/occupation codes.
- **Jobs content:** Graduate destinations, not-employed status and employing-unit characteristics are explicitly within scope. The cited methodology does not specify earnings, overqualification or skills mismatch variables.
- **Key variables:** `graduate_cohort`, `graduate_destination`, `not_employed_status`, `employing_unit_characteristics`, `survey_sample_status`.
- **Linkage keys:** `country-year` and respondent cohort are conceptually relevant; the document does not confirm public education-field or occupation variables. Do not assume that administrative micro-records can be matched to MOE field tables.
- **Access:** Public methodology only. Results are returned to education administrations by letter; no public results database or research microdata access route is described in the method. NBS microdata service has separate restricted access rules and its published available-data list does not identify this graduate survey as an open microdata file. [20]
- **Direct URL:** [NBS survey methodology](https://www.stats.gov.cn/fw/bmdcxmsp/bmzd/202302/t20230215_1907044.html); [NBS microdata access rules](https://www.stats.gov.cn/zt_18555/zthd/sjtjr/d12kfr/tjzsqzs/202302/t20230216_1908893.html). [19] [20]

## What can and cannot be linked

**Education supply:** MOE's broad annual tables can be linked by China-year and native education type/level. Field supply is possible for the directly verified undergraduate and postgraduate field tables through 2022 and the secondary-vocational field table through 2024. The detailed MOE private-student table is a separate ownership view. Keep school enrolment (stock), entrants (inflow), actual graduates (completion flow) and estimated next-year graduates in separate measures. [2] [4] [5] [9] [11]

**Occupation and labour demand:** None of the aggregate MOE education tables reports an occupation code. The NBS annual education series likewise supplies educational level/type and region, not graduate-level occupation. The MOE graduate employment reports and sample survey can describe destinations, but their public scope does not guarantee an occupation taxonomy or field-to-occupation crosswalk. An external labour-demand source with occupation and industry keys is needed to build a demand-side link; the China education datasets alone do not support SOC matching.

**Visa selection:** The public tables can support country-year and sometimes province-year profiles, and some offer Chinese field categories. They do not contain visa class, nationality/origin of international graduates, person-level application, or a standardized mapping to a receiving country's skilled-occupation lists. These keys require separate migration/visa sources and a documented crosswalk.

**Classification and breaks:** MOE categories are Chinese administrative school levels, disciplines and vocational fields. The 2022 postgraduate catalogue took effect in 2023 and changes discipline coding; the MOE notice describes transition arrangements, so a 2021–2022 versus 2023+ postgraduate-field panel needs an explicit reconciliation. Undergraduate majors have a national MOE directory, but the field totals in the annual table are much broader than named majors. No cited table provides direct ISCED 2011, ISCED-F 2013, CIP or SOC mappings. [7] [10]

## Researcher microdata, access and licensing

Public aggregate MOE/NBS tables are not microdata. NBS describes a separate controlled microdata facility. Its published guidance limits initial eligible institutions to specified central agencies and their research bodies, Double First-Class universities and specified national research institutions. An eligible institution must register to enter the institutional whitelist; an affiliated researcher then applies for a particular dataset, and approval is followed by scheduled laboratory access. Interim and final outputs are reviewed before removal or publication. The cited list of available microdata includes historical population, household, enterprise and time-use datasets, but does not list the National College Graduate Employment Status Survey or a 2021–2026 graduate-by-field work-history panel. Eligibility does not itself guarantee access to a particular dataset. [20]

No explicit open-data licence or reuse terms were found on the cited MOE table pages, NBS yearbook pages or survey-methodology page. Treat the tables as publicly viewable official statistics, but do not represent them as openly licensed or as freely reusable microdata without checking the relevant site's legal terms.

## Caveats for the 2021–2026 research window

1. The latest broad official outcome is 2025, published by MOE in July 2026 and by NBS in February 2026. The MOE detailed national table index examined here is for 2024, released in December 2025. These vintages do not mean the underlying statistical collection happened in the publication year.
2. Field detail is thinner and older than level totals. Direct field tables verified here include regular undergraduate and postgraduate observations for 2021–2022, and secondary vocational observations for 2021 and 2024. Later headline totals do not restore missing field distributions.
3. Several MOE field tables give `estimated graduates next year`. These are forecasts/estimates and must not be added to completed graduate counts.
4. Employment data are fragmented. The MOE school-report rule specifies employment rates and destinations, but individual reports vary. The NBS-approved survey method is not a public record-level dataset. No official education-family source verified here measures earnings, overqualification or skill mismatch on a harmonized national graduate basis.
5. Earliest collection year is explicitly marked **unverified** where the actual table page does not say it. NBS's 1949 start is supported for its historic national graduate-count series only; do not transfer that start date to every NBS education indicator or MOE field series.
6. The MOE and NBS administrative taxonomies are not standardized to ISCED or occupation codes in the cited data. Field/level crosswalks and any mapping to occupation or visa selection must be constructed and documented externally.

## References

[1]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/ "MOE 2024 national education statistics index"
[2]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/202603/t20260319_1431433.html "MOE formal education students by type and level 2024"
[3]: http://www.moe.gov.cn/jyb_sjzl/sjzl_fztjgb/202607/t20260706_1442870.html "MOE 2025 Statistical Bulletin on Education"
[4]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/202603/t20260319_1431431.html "MOE non-government education students by type and level 2024"
[5]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2022/quanguo/202401/t20240110_1099511.html "MOE regular undergraduate students by discipline 2022"
[6]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2021/quanguo/index_1.html "MOE 2021 education statistics table index page 2"
[7]: http://www.moe.gov.cn/srcsite/A08/moe_1034/s4930/202403/W020240319305498791768.pdf "MOE 2024 undergraduate programme directory"
[8]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2021/quanguo/202301/t20230103_1037979.html "MOE postgraduate students by academic field, academic HEIs 2021"
[9]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2022/quanguo/202401/t20240110_1099524.html "MOE postgraduate students by academic field, total 2022"
[10]: http://www.moe.gov.cn/srcsite/A22/moe_833/202209/t20220914_660828.html "MOE 2022 Graduate Education Discipline and Specialty Catalogue notice"
[11]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2024/quanguo/202603/t20260318_1431294.html "MOE secondary vocational students by field 2024"
[12]: http://www.moe.gov.cn/jyb_sjzl/moe_560/2021/quanguo/202301/t20230103_1037922.html "MOE secondary vocational students by field 2021"
[13]: http://www.moe.gov.cn/jyb_sjzl/moe_560/s8492/s8493/201412/t20141216_181724.html "MOE gross enrolment rate by education level historical table"
[14]: https://www.stats.gov.cn/hd/lyzx/zxgk/202405/t20240524_1953630.html "NBS answer on national graduate series coverage"
[15]: https://data.stats.gov.cn/ "NBS National Data portal"
[16]: https://www.stats.gov.cn/zwfwck/sjfb/202602/t20260228_1962662.html "NBS 2025 Statistical Communiqué"
[17]: https://www.stats.gov.cn/sj/ndsj/2024/left_.htm "NBS China Statistical Yearbook 2024 contents"
[18]: http://www.moe.gov.cn/srcsite/A15/s3265/201311/t20131105_159491.html "MOE notice on annual graduate employment-quality reports"
[19]: https://www.stats.gov.cn/fw/bmdcxmsp/bmzd/202302/t20230215_1907044.html "NBS National College Graduate Employment Status Statistical Survey methodology"
[20]: https://www.stats.gov.cn/zt_18555/zthd/sjtjr/d12kfr/tjzsqzs/202302/t20230216_1908893.html "NBS microdata access eligibility and process"
