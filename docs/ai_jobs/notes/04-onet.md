# O*NET database source map: AI and employment, 2021–2026

**Reference date:** December 2026. **Source:** O*NET Database, sponsored by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA) and developed by the National Center for O*NET Development.

## What O*NET can and cannot measure

O*NET is an occupation-information system, not a labor-market outcomes survey. Its useful material is occupation-level information about tasks and duties, technologies, work activities, knowledge, skills, abilities, and work context. The current production release is O*NET 31.0 (August 2026); the archive contains snapshots in every year from 2021 through 2026. O*NET publishes a full database snapshot at quarterly intervals, with primary occupational updates usually in the third quarter. The data are not an occupation-by-year panel: releases reissue and selectively update occupation profiles, and each record’s update date/source should be preserved when constructing a longitudinal dataset. [1] [2]

**There is no direct O*NET question series on AI use, workplace adoption, worker exposure, AI-driven employment, wages, vacancies, or separations.** The public data contain an AI-named software workplace example (“Artificial intelligence software”) associated with one occupation in the current OnLine listing. The Software Skills table’s occupation-to-example links and its “Hot Technology”/“In Demand” flags are based on employer job-posting requirements; those are useful technology-skill proxies, not a direct survey of whether a firm or worker uses AI. The current general technology category shown on the linked page is “Industrial control software,” not an AI classification. [3] [4]

O*NET’s “Emerging Tasks” are new or revised candidate task statements; their presence is not an AI-use indicator. O*NET documents a May 2025 pilot using ChatGPT to propose *drone-specific* emerging task candidates, which were then reviewed by analysts and validated by subject-matter experts. This is evidence of AI being used as a research input to O*NET task development, not a measure of AI in the workplace. A June 2026 O*NET report reviews external methods and recommends potentially developing a suite of AI impact indices; the report describes recommendations, not a released official O*NET AI-exposure series. [5] [6]

O*NET does not provide employment counts, wage rates, job openings/vacancy counts, hiring, or separation outcomes as database series. O*NET OnLine may display employment and wage trends sourced from the Bureau of Labor Statistics and links to job openings, but these are outside the O*NET occupational database and are not O*NET series. The O*NET tables can provide occupation classifications and explanatory task/skill covariates for joining to separately sourced labor-market outcomes. [7]

## Dataset register

“Earliest year” below means the earliest year established from the official O*NET file/release history. Where a file history establishes only when a table was added, that is identified as the first documented table year, not asserted to be the first-ever date an underlying concept was collected. O*NET states that its Data Collection Program received initial OMB clearance in 1999 and has collected continuously since June 2001; this program-wide start does not establish the first collection date for each individual domain. [8]

### 1. Occupation Data / O*NET-SOC taxonomy

**Description and unit:** Occupational code, title, and definition/description; one record per taxonomy entry, with 1,016 rows in release 31.0, including data-level and title-only entries. This is the join key for O*NET measures, not employment counts. **Frequency/geography:** Taxonomy maintenance through database releases; U.S. occupations. **Earliest year:** 1998 for the initial O*NET taxonomy; the current O*NET-SOC 2019 structure first appeared in release 25.1 in November 2020. **AI content:** None. **Variables:** O*NET-SOC code, title, description. **Access:** Public spreadsheet/CSV/JSON/bulk database download and Database Services API. **Classification:** O*NET-SOC 2019, aligned to 2018 SOC; use published taxonomy crosswalks for earlier taxonomies. The 2020 taxonomy transition is a material break for code-level longitudinal work. [9] [10]

### 2. Software Skills (formerly Technology Skills)

**Description and unit:** Occupation-linked software/tool workplace examples, currently including examples of “hot” technologies and technologies in demand for that occupation; one occupation × technology example. Release 31.0 has 31,821 rows. The current file history says the file was added in release 23.2 (February 2019), and renamed from “Technology Skills” to “Software Skills” in 30.3 (May 2026). Its hierarchy is based on UNSPSC version 260801. **Frequency/geography:** Frequently refreshed and reissued with database snapshots; U.S. occupation/job-posting market. Not a year-stamped job-posting microdata series. **Earliest year:** 2019 (first documented table release). **AI content:** Proxy only; a workplace-example string can explicitly name AI software, but there is no variable for worker/firms’ use, adoption, exposure, or AI intensity. **Variables:** O*NET-SOC Code, Title, Workplace Example, Element ID, Element Name, Hot Technology (Y/N), In Demand (Y/N). **Access:** Public individual files and full bulk downloads in Excel/CSV/JSON and other formats; searchable in O*NET OnLine; API available. The 2026 rename changed labels/field names (“Example,” “Commodity Code,” “Commodity Title” to “Workplace Example,” “Element ID,” “Element Name”), so harmonize carefully. Hot/in-demand flags reflect frequency in employer postings, not observed use. [3] [4]

### 3. Task Statements

**Description and unit:** Occupation-specific task/duty text, one occupation × task statement. The release 31.0 table has 18,838 rows; tasks link to exactly one occupation. **Frequency/geography:** Occupational profiles updated on a rolling basis and published in quarterly database snapshots; United States. Not annual repeated observations. **Earliest year:** 2008 (first documented as a separate database file in release 13.0); exact first-ever collection year for task text is not identified in the current table documentation. **AI content:** No AI-coded field; text can contain AI/technology-related tasks as unstructured content and is therefore a qualitative proxy only. **Variables:** O*NET-SOC Code, Title, Task ID, Task, Task Type (Core/Supplemental), Incumbents Responding, Date, Domain Source. **Access:** Public files/bulk releases and Database Services API; no public respondent-level file is documented. Each record has an update date and domain source that should be retained. [11]

### 4. Task Ratings

**Description and unit:** Ratings of task importance, relevance, and frequency, tied to occupational task statements; one occupation × task × rating scale. Release 31.0 contains 165,780 rating rows, covering 911 occupations. **Frequency/geography:** Irregular occupational updates, reissued in quarterly database snapshots; United States; not an annual panel. **Earliest year:** 2008 (table first documented in release 13.0); the first-ever date of rating collection is not stated in the table history. **AI content:** None directly; task importance/relevance/frequency may be used in researcher-constructed exposure indices but are not an O*NET AI-exposure score. **Variables:** O*NET-SOC Code, Task ID, Scale ID/Name, Category, Data Value, N, standard error, confidence-interval bounds, suppression flag, Date, Domain Source. **Access:** Public files/bulk release and API; aggregate ratings and sample/precision metadata, not respondent records. The 28.2 update expanded standard-error and confidence-interval precision from two to four decimals; preserve this schema change when combining versions. [12]

### 5. Emerging Tasks

**Description and unit:** New or revised task statements proposed for future data collection; one occupation × candidate task. Release 31.0 contains 338 rows. The official documentation says candidates may draw on incumbent feedback, emerging-technology research, and professional-association input. **Frequency/geography:** Updated irregularly with releases; U.S. occupation set; not a continuous time series. **Earliest year:** 2015 (table added in release 20.1, October 2015). **AI content:** Proxy only, with no standardized AI-use/exposure field. The 2025 ChatGPT pilot generated candidate drone tasks, not AI-at-work measures. **Variables:** O*NET-SOC Code, Title, Task, Category (New/Revision), Original Task ID, Original Task, Date, Domain Source. **Access:** Public bulk files and Database Services API. The 29.0 release removed the “Write-in Total” column. “Emerging” means candidate/new/revised task, not AI-related by definition. [5] [13]

### 6. Work Activities

**Description and unit:** Occupation-specific ratings of generalized work activities, which are broad types of work behavior shared across jobs; one occupation × activity × scale. The 31.0 file contains 74,702 rows and covers 911 occupations, with 41 rated elements and two scales. **Frequency/geography:** Irregular profile updates and quarterly snapshot releases; U.S. occupations. **Earliest year:** 2003, the first release from O*NET’s Data Collection Program (release 5.0) in which data-collection updates began; the exact first collection date for each activity is not separately specified. **AI content:** None directly; activity ratings may support derived exposure analysis. **Variables:** O*NET-SOC Code, Element ID/Name, Scale ID/Name, Data Value, N, standard error, confidence-interval bounds, suppression and not-relevant flags, Date, Domain Source. **Access:** Public bulk files and API. In release 28.2, standard errors and confidence intervals expanded from two to four decimals. [2] [14]

### 7. Tasks to DWAs

**Description and unit:** Linkage from task statements to Detailed Work Activities (DWAs), and thus to occupations; one task–DWA mapping. Release 31.0 contains 24,087 rows. A DWA can link to multiple task statements, and each task can link to one or more DWAs. **Frequency/geography:** Revisions accompany occupation/task updates; U.S. occupation/task system. **Earliest year:** 2014 (introduced with the newly developed DWA system in release 18.1, March 2014). **AI content:** None; a task-to-activity crosswalk supporting analyst-derived exposure measures. **Variables:** O*NET-SOC Code, Title, Task ID, Task, DWA Element ID/Name, Date, Domain Source. **Access:** Public bulk files and API. In release 30.3, DWA ID/Title field names were renamed to DWA Element ID/Name; harmonize across release formats. [15]

### 8. Work-activity hierarchy (GWA–IWA–DWA reference tables)

**Description and unit:** Reference mappings connecting Detailed Work Activities (DWAs), Intermediate Work Activities (IWAs), and Generalized Work Activities (GWAs); one activity-to-parent mapping. The latest database exposes “GWAs to IWAs” and “GWAs to IWAs to DWAs” tables. These are a stable semantic hierarchy, not ratings or labor outcomes. **Frequency/geography:** Updated when the ontology changes; U.S. O*NET occupational framework. **Earliest year:** 2014 for DWA framework introduction (release 18.1); earlier generalized activity concepts predate DWAs, but this combined DWA hierarchy is not older than its introduction. **AI content:** None. **Variables:** GWA/IWA/DWA element IDs and names/parent links. **Access:** Public bulk database downloads and API. [15] [16]

### 9. Knowledge

**Description and unit:** Occupation-specific ratings for knowledge elements; one occupation × knowledge element × scale. Release 31.0 has 60,060 rows, 33 elements and ratings for 910 occupations. **Frequency/geography:** Irregular occupation-level refreshes; U.S. occupations. **Earliest year:** 2003, first data-collection-program release; exact first collection date by knowledge element is not documented. **AI content:** None directly; knowledge requirements can be covariates for derived AI exposure/skill analyses. **Variables:** O*NET-SOC Code, Element ID/Name, Scale ID/Name, Data Value, N, standard error, confidence intervals, suppression/not-relevant flags, Date, Domain Source. **Access:** Public bulk files/API; aggregate ratings and precision/sample metadata. [2] [17]

### 10. Abilities

**Description and unit:** Occupation-specific ratings for ability elements; one occupation × ability × scale. **Frequency/geography:** Irregular occupation updates and release snapshots; U.S. occupations. **Earliest year:** 2003, first data-collection-program release; the first collection year for each ability element is not separately published. **AI content:** None directly; can be used as a covariate in researcher-derived task/occupation exposure measures. **Variables:** O*NET-SOC Code, Element ID/Name, Scale ID/Name, Data Value, N, standard error, confidence intervals, suppression/not-relevant flags, Date, Domain Source. **Access:** Public database downloads/API; occupation-level aggregates rather than respondent-level records. [2] [18]

### 11. Work Context

**Description and unit:** Ratings of physical and social conditions affecting work, one occupation × context element × scale/category. Release 31.0 has 305,389 rows, 57 rated elements, four scales, and ratings for 911 occupations. **Frequency/geography:** Irregular updates; U.S. occupations. **Earliest year:** 2003, first collection-program release; exact first collection date for each context item is not separately documented. **AI content:** None directly; can characterize the setting in which work tasks occur but is not an AI-use measure. **Variables:** O*NET-SOC Code, Element ID/Name, Scale ID/Name, Category, Data Value, N, standard error, confidence intervals, suppression/not-relevant flags, Date, Domain Source. **Access:** Public bulk files/API. Standard errors and confidence intervals were expanded from two to four decimals in release 28.2. [2] [19]

### 12. Essential Skills

**Description and unit:** Occupation-specific ratings of ten general skills described as essential across jobs (e.g., reading, writing, math, learning); one occupation × skill × scale. In release 31.0, 18,200 rows and ratings for 910 occupations. **Frequency/geography:** New database file in 30.3 (May 2026), with latest 31.0 snapshot; U.S. occupations. **Earliest year:** 2026 as a named file; the first underlying collection date for equivalent concepts is not established by its current file history. **AI content:** None, but useful skill covariates. **Variables:** O*NET-SOC Code, Title, Element ID/Name, Scale ID/Name, Data Value, N, standard error, confidence intervals, suppression/not-relevant flags, Date, Domain Source. **Access:** Public bulk files/API. **Comparability caveat:** Do not treat the new “Essential Skills” file as an uninterrupted 2021–25 series without a documented bridge to prior skills tables. [20]

### 13. Transferable Skills

**Description and unit:** Occupation-specific transferable-skill ratings; one occupation × transferable skill × scale. Release 31.0 contains 45,500 rows. **Frequency/geography:** First file released in 30.3 (May 2026); U.S. occupations. **Earliest year:** 2026 as a named file; underlying collection/derivation inception is not identified in the file history. **AI content:** None; useful as an outcome-adaptation or skill-transfer covariate, not an AI measure. **Variables:** O*NET-SOC Code, Title, skill Element ID/Name, Scale ID/Name, Data Value, sample/precision metadata, Date, Domain Source. **Access:** Public bulk downloads/API. Treat as 2026-onward named series unless an official historical bridge is established. [20] [21]

## Breaks, access, and interpretation caveats

The largest classification break in this window is the transition to O*NET-SOC 2019, based on 2018 SOC. Release 25.1 (November 2020) moved the database and web services to that taxonomy; the pre-transition O*NET-SOC 2010 structure remains available in archived releases and official crosswalks. Use the 2019-to-2018 SOC and 2010-to-2019 crosswalks rather than joining occupation codes as if unchanged. Some occupations are title-only/non-data-level, so occupational measures are not present for all 1,016 taxonomy entries. [9] [10]

O*NET release values are snapshots, not independent annual observations: many profile elements are updated only for selected occupations, while the release file republishes other entries. Use each row’s Date and Domain Source fields, and consult O*NET’s update lists/longitudinal update workbook. Skill/task descriptions may change, taxonomy codes may change, and scale/precision/schema fields also change; version-control both code and content. The software-skills dataset’s flags are posting-derived frequency classifications, so they are not direct evidence of deployment, uptake, intensity, or causal exposure. [2] [4]

**Access and microdata:** O*NET provides public, free downloads (Excel, CSV, JSON, text, SQL and RDF) and a Database Services API. The API provides current database access and requires service registration/account credentials under O*NET Web Services terms. Public tables contain occupation-level ratings, sample-size/precision metadata, and at times the count of incumbents responding; they do not expose respondent-level records. I found no official public-use microdata file or researcher application procedure for confidential respondent-level survey data in the cited O*NET release, API, questionnaire, and OMB documentation. Therefore respondent-microdata access should be treated as **not documented/unverified**, not assumed available or impossible; contact O*NET for a definitive determination. [1] [7] [8]

**License:** Downloadable O*NET Database releases are available under Creative Commons Attribution 4.0 (CC BY 4.0), subject to attribution to the specific database version and USDOL/ETA, linking to the license, and indicating modifications. O*NET is a USDOL/ETA trademark. [22]

## References

[1]: https://www.onetcenter.org/db_releases.html "O*NET Database Releases Archive"
[2]: https://www.onetcenter.org/ombclearance.html "O*NET Data Collection Publication Schedule"
[3]: https://www.onetcenter.org/dictionary/31.0/excel/software_skills.html "Software Skills - O*NET 31.0 Data Dictionary"
[4]: https://www.onetonline.org/find/descriptor/result/2.E.9.g "O*NET OnLine Software Skills Category: Industrial Control Software"
[5]: https://www.onetcenter.org/reports/Drone_Tasks.html "Adding Drone-Specific Tasks to the O*NET Database using ChatGPT"
[6]: https://www.onetcenter.org/reports/AI_Impact_Review.html "Indexing the Impact of AI within the O*NET System"
[7]: https://www.onetcenter.org/dl_files/omb2024/Supporting_StatementA.pdf "Supporting Statement for O*NET Data Collection Program"
[8]: https://www.onetcenter.org/dl_files/omb2024/Supporting_StatementA.pdf "O*NET Data Collection Program start and collection scope"
[9]: https://www.onetcenter.org/dictionary/31.0/excel/occupation_data.html "Occupation Data - O*NET 31.0 Data Dictionary"
[10]: https://www.onetcenter.org/taxonomy.html "O*NET-SOC Taxonomy"
[11]: https://www.onetcenter.org/dictionary/31.0/excel/task_statements.html "Task Statements - O*NET 31.0 Data Dictionary"
[12]: https://www.onetcenter.org/dictionary/31.0/excel/task_ratings.html "Task Ratings - O*NET 31.0 Data Dictionary"
[13]: https://www.onetcenter.org/dictionary/31.0/excel/emerging_tasks.html "Emerging Tasks - O*NET 31.0 Data Dictionary"
[14]: https://www.onetcenter.org/dictionary/31.0/excel/work_activities.html "Work Activities - O*NET 31.0 Data Dictionary"
[15]: https://www.onetcenter.org/dictionary/31.0/excel/tasks_to_dwas.html "Tasks to DWAs - O*NET 31.0 Data Dictionary"
[16]: https://www.onetcenter.org/dictionary/31.0/excel/gwas_to_iwas_to_dwas.html "GWAs to IWAs to DWAs - O*NET 31.0 Data Dictionary"
[17]: https://www.onetcenter.org/dictionary/31.0/excel/knowledge.html "Knowledge - O*NET 31.0 Data Dictionary"
[18]: https://www.onetcenter.org/dictionary/31.0/excel/abilities.html "Abilities - O*NET 31.0 Data Dictionary"
[19]: https://www.onetcenter.org/dictionary/31.0/excel/work_context.html "Work Context - O*NET 31.0 Data Dictionary"
[20]: https://www.onetcenter.org/dictionary/31.0/excel/essential_skills.html "Essential Skills - O*NET 31.0 Data Dictionary"
[21]: https://www.onetcenter.org/dictionary/31.0/excel/transferable_skills.html "Transferable Skills - O*NET 31.0 Data Dictionary"
[22]: https://www.onetcenter.org/license_db.html "O*NET 31.0 Database Content License"
