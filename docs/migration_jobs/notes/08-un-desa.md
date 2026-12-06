# UN DESA International Migrant Stock: source map for labour-market research

As of December 2026, the UN DESA Population Division’s latest International Migrant Stock (IMS) revision listed on its official page is the 2024 revision. It supplies aggregate migrant-stock estimates by destination and origin, with sex disaggregation. It is not a labour-force dataset: it contains no employment, unemployment, occupation, wages or overqualification outcomes, and it contains no visa or work-permit series. Most importantly for this project, the 2024 revision deferred age-disaggregated estimates to a future edition; IMS 2020 is the latest identified source for destination stocks by age and sex. The available reference dates are a set of mid-year benchmarks, not annual observations throughout the 2021–2026 analysis window. [1] [3]

## Dataset inventory

### International Migrant Stock 2024 — total stock by destination and sex

**Description and measure.** Table 1 reports international migrant stock at mid-year by sex and destination (region, country or area), for 1990–2024. The official landing page describes coverage of 233 countries and areas. Stock means the count of people considered international migrants in the destination at a point in time, not entries during a year. In the workbook, counts are persons. The dataset does not identify migrants’ jobs or labour-force status. [1] [3] [4]

**Time and keys.** Observation years shown in the official 2024 origin workbook are 1990, 1995, 2000, 2005, 2010, 2015, 2020 and 2024; the destination workbook is the parallel destination series. Thus 2024 is the only observation in the 2021–2026 window; no 2021–2023, 2025 or 2026 values are provided. For linking to economic change, use destination-area code and reference year for destination GDP or other country-year measures. The workbook also contains regional and development-group aggregates, which should not be mistaken for countries. [4] [5]

**Definition and data provenance.** The 2024 report defines international migrants statistically by a change of country of usual residence, normally with a 12-month duration threshold; the definition does not refer to reason for migration or legal status. Country of birth is preferred; country of citizenship is used where birthplace data are unavailable. Refugees and people in refugee-like situations are included as appropriate to the underlying coverage and estimation process. The 2024 revision reassessed 60 countries/areas and extrapolated the estimates for the remainder from the 2020 edition. [3]

**Access and citation.** Public bulk-download Excel workbook: [Total, destination](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2024_ims_stock_by_sex_and_destination.xlsx). UN DESA’s suggested citation is United Nations Department of Economic and Social Affairs, Population Division (2024), *International Migrant Stock 2024*, database POP/DB/MIG/Stock/Rev.2024. [1] [4]

### International Migrant Stock 2024 — total stock by origin and sex

**Description and measure.** Table 1 reports the stock by sex and place of origin, 1990–2024. It is the count of people from each origin who are resident outside that origin, not an annual emigration flow and not the resident migrant population of the origin. The measure is a point-in-time stock in persons; there is no labour-market outcome or occupation field. [5]

**Time and keys.** Benchmarks are 1990, 1995, 2000, 2005, 2010, 2015, 2020 and 2024, with 2024 the only year in the analysis window. For GDP/economic-change joins, use origin-area code and year. The origin total is not a bilateral origin–destination matrix; use the separate destination-and-origin workbook when the receiving country is needed. [5] [6]

**Definition and access.** The foreign-born/foreign-citizen distinction follows the same 2024 IMS rule: birth is preferred, citizenship is substituted where birth data are unavailable. Public bulk download: [Total, origin](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2024_ims_stock_by_sex_and_origin.xlsx). Citation: United Nations Department of Economic and Social Affairs, Population Division (2024), *International Migrant Stock 2024*, POP/DB/MIG/Stock/Rev.2024. [3] [5]

### International Migrant Stock 2024 — destination × origin × sex

**Description and measure.** Table 1 provides migrant stocks at mid-year by sex, destination and origin for 1990–2024. The workbook also includes both-sex regional destination-by-origin matrices for 2024, 2020, 2015, 2010, 2005, 2000, 1995 and 1990. These are bilateral stocks at benchmark dates, not movement/visa transactions. No age, industry, occupation, employment or wage variable is available. [6]

**Time and keys.** 2024 is the only observed year from 2021 through 2026. Link with destination code + origin code + year; bilateral coverage enables origin–destination-level analysis alongside GDP or other destination- and origin-year measures. Region-level matrices in the workbook are aggregates, not necessarily a substitute for country-level pairs. [6]

**Access and citation.** Public bulk-download Excel workbook: [Destination and origin](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2024_ims_stock_by_sex_destination_and_origin.xlsx). Citation: United Nations Department of Economic and Social Affairs, Population Division (2024), *International Migrant Stock 2024*, POP/DB/MIG/Stock/Rev.2024. The workbook states a Creative Commons CC BY 3.0 IGO licence. [1] [6]

### International Migrant Stock 2020 — total stock by destination and sex

**Description and measure.** The 2020-revision destination workbook reports stock at mid-year by sex and destination from 1990 through 2020. Its additional tables include total population, migrant stock as a percentage of total population, female migrants’ share, annual rate of change in the migrant stock, and estimated refugee stock (including asylum seekers). These are demographic estimates and derived demographic ratios; none is an employment or job-quality outcome. [2] [7]

**Time and keys.** The documented reference years are 1990, 1995, 2000, 2005, 2010, 2015 and 2020, all at 1 July. No observation falls in 2021–2026. Destination code + benchmark year is the country-year key for joining to destination GDP, employment totals from another source, or economic change. [2] [7]

**Population definition and access.** The 2020 documentation says migrant stock is equated with the foreign-born population when birthplace data exist; where they do not, foreign citizenship is used. This is not a uniform foreign-citizen series: naturalized foreign-born residents can be excluded from citizenship-based counts, while citizens born abroad and foreign citizens born in-country can cause differences in the opposite direction. The workbook is an aggregate public download: [Total, destination](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_sex_and_destination.xlsx). Citation: United Nations, Department of Economic and Social Affairs, Population Division (2020), *International Migrant Stock 2020*, POP/DB/MIG/Stock/Rev.2020. [2] [7]

### International Migrant Stock 2020 — total stock by origin and sex

**Description and measure.** Table 1 reports the international migrant stock by sex and origin; Table 2 reports female migrants as a percentage of the stock by origin. These are diaspora stocks, not annual emigrant flows, and do not include jobs content. The detailed documentation lists no age disaggregation in this origin workbook. [2] [8]

**Time and keys.** Mid-year benchmarks are 1990, 1995, 2000, 2005, 2010, 2015 and 2020. There are no analysis-window observations. Use origin code + year for origin-side economic covariates. This series has no destination identifier at the individual-pair level. [2] [8]

**Access.** Public bulk-download Excel workbook: [Total, origin](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_sex_and_origin.xlsx). Citation: United Nations, Department of Economic and Social Affairs, Population Division (2020), *International Migrant Stock 2020*, POP/DB/MIG/Stock/Rev.2020. [2] [8]

### International Migrant Stock 2020 — destination × origin × sex

**Description and measure.** Table 1 contains stock at mid-year by sex, destination and origin for 1990–2020. Tables 2–8 provide both-sex matrices by region of destination and origin for each benchmark year from 2020 back to 1990. These are stocks, not flows. They contain no age or labour-market outcome dimensions. [2] [9]

**Time and keys.** Benchmarks are 1990, 1995, 2000, 2005, 2010, 2015 and 2020; none is in 2021–2026. Join with origin code + destination code + year. This is the closest IMS series for a country-pair migration-stock exposure; it does not describe the year in which people moved. [2] [9]

**Access.** Public bulk-download Excel workbook: [Destination and origin](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_sex_destination_and_origin.xlsx). Citation: United Nations, Department of Economic and Social Affairs, Population Division (2020), *International Migrant Stock 2020*, POP/DB/MIG/Stock/Rev.2020. [2] [9]

### International Migrant Stock 2020 — age, sex and destination

**Description and measure.** This is the latest identified IMS file with age-disaggregated migrant stock. Table 1 provides stock by age and sex at destination. Additional tables report total population by age/sex, migrant stock as a share of population, percentage distributions, female share, broad-age-group counts and shares, and median age. Counts are demographic stocks in persons (the companion population table is reported in thousands); percentages and median age are derived indicators. Age categories are not occupational classifications. Age groups can support a working-age-population proxy, but the file does not establish employment, unemployment, hours, occupation, wages or overqualification. It supplies no origin-by-age table, so age-specific bilateral origin–destination stocks cannot be built from this workbook. [2] [10]

**Time and keys.** The documentation explicitly gives reference dates of 1 July for 1990, 1995, 2000, 2005, 2010, 2015 and 2020. No observations are available for 2021–2026. Use destination code + year + age group + sex for demographic linkage; join age-specific labour-market measures only from a separate source with compatible ages and sex definitions. [2] [10]

**Access.** Public bulk-download Excel workbook: [Age, sex and destination](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_age_sex_and_destination.xlsx). Citation: United Nations, Department of Economic and Social Affairs, Population Division (2020), *International Migrant Stock 2020*, POP/DB/MIG/Stock/Rev.2020. [2] [10]

## Related flow data, visas and work permits

The IMS revisions above do **not** contain annual migration flows, visas or work-permit counts. The official IMS landing page links to a separate product, *International Migration Flows to and from Selected Countries: The 2015 Revision*. This adjacent series is documented here because it is relevant to the flow part of the source map, but it is not part of the IMS 2020 or IMS 2024 revision. The flows page describes annual inflows and outflows recorded by destination countries for 45 countries and allows classification by place of birth, citizenship or previous/next residence, for foreigners, citizens or both. [1] [11]

The 2015 flow workbook has year columns 1980–2013; that is the overall span of the file, not a complete period for each country-series. The documentation says coverage periods differ across countries and definitions vary. Flow statistics are collected from population registers, residence-permit issuance, statistical forms, border statistics and, in one case, a household survey. Some permit-derived flows refer only to foreigners. This is not a dedicated work-permit or visa-grant database: residence-permit issuance is one national source method within the compilation, and the flow definition/coverage differs across reporting countries. Its unit is reported annual migrant-flow counts, not point-in-time stock. [12] [13]

The flow dataset has no 2021–2026 observations on its official file/page. Earliest year in its annual workbook is 1980 and the last listed year is 2013; individual countries’ first and last nonmissing observations vary. It has no labour-market outcome or occupation classification. Keys for linkage are reporting country + year + flow direction + criterion/type + coverage, and, where country-level origins/destinations are tabulated, origin/destination code. Flow series are not fully comparable across countries or over time because residence-duration rules, definitions, coverage and national methods differ; an “Other” origin/destination grouping can hide smaller country pairs. [11] [12] [13]

Official access: [UN DESA flow-series landing page](https://www.un.org/development/desa/pd/data/international-migration-flows), [2015 workbook](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2015_migration_flow_totals.xlsx), and [definitions and data-sources documentation](https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2015_migration_flow_documentation.pdf). The downloadable flow workbook identifies its 2015 copyright as “All rights reserved”; do not assume it has the same open licence as the IMS files. [11] [12] [13]

## Labour-market use, codes and comparability

None of the scoped IMS products has ISCO, SOC, industry, visa category, employment status, unemployment, wages or overqualification variables. The 2020 age/sex/destination series is useful as a demographic composition or potential working-age stock measure, not as an observed labour supply or labour-market outcome. The 2024 stock series can support exposure measures and country-year / origin-destination joins, but its latest age composition remains 2020. Treat a 2020 age stock carried forward to 2024 as a stale proxy, not as observed 2024 age-specific migration data. [2] [3]

For country-year joins, use destination plus reference year for destination totals and origin plus reference year for origin totals. For bilateral joins, retain both origin and destination and the year. The 2020 documentation specifies three-digit ISO codes for country/area entries and Population Division codes for regional aggregates; the 2024 workbook labels its identifier “Location code” and likewise includes special aggregate codes. Preserve both the source code and country/area name, and crosswalk to the GDP provider’s geography codes rather than assuming every location code is ISO. Country/area counts differ between revisions: the 2020 documentation covers 232 countries/areas, while the 2024 page/report covers 233. [1] [2] [3] [5]

There is a substantive series break/revision risk. The 2024 revision fully reassessed 60 countries/areas using newer censuses, registers or refugee information, while other countries were extrapolated from 2020 estimates. It is a revised historical series, so do not interpret a difference between the published 2020 and 2024 vintages as a pure change in migrant stock without comparing like-for-like revision vintages. Definitions also vary by country: foreign-born takes precedence when available, but foreign citizenship is substituted in its absence. The 2020 methodology further explains refugee adjustments and imputation; those choices mean the global total is not uniformly an observed foreign-born count. [2] [3]

The public deliverables are aggregate Excel tables. UN DESA’s official IMS page and documentation do not document researcher access to respondent-level census, register or survey microdata; access to those underlying national microdata is separate and governed by the relevant national provider. The 2024 and 2020 stock materials cite CC BY 3.0 IGO. [1] [2] [3]

## References

[1]: https://www.un.org/development/desa/pd/content/international-migrant-stock "International Migrant Stock data landing page"
[2]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/files/documents/2021/Jan/undesa_pd_2020_international_migrant_stock_documentation.pdf "International Migrant Stock 2020 documentation"
[3]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2025_intlmigstock_2024_key_facts_and_figures_advance-unedited.pdf "International Migrant Stock 2024 key facts and figures"
[4]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2024_ims_stock_by_sex_and_destination.xlsx "International Migrant Stock 2024 total by destination"
[5]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2024_ims_stock_by_sex_and_origin.xlsx "International Migrant Stock 2024 total by origin"
[6]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2024_ims_stock_by_sex_destination_and_origin.xlsx "International Migrant Stock 2024 destination and origin"
[7]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_sex_and_destination.xlsx "International Migrant Stock 2020 total by destination"
[8]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_sex_and_origin.xlsx "International Migrant Stock 2020 total by origin"
[9]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_sex_destination_and_origin.xlsx "International Migrant Stock 2020 destination and origin"
[10]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2020_ims_stock_by_age_sex_and_destination.xlsx "International Migrant Stock 2020 age, sex and destination"
[11]: https://www.un.org/development/desa/pd/data/international-migration-flows "International Migration Flows data page"
[12]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2015_migration_flow_totals.xlsx "International Migration Flows 2015 Revision workbook"
[13]: https://www.un.org/development/desa/pd/sites/www.un.org.development.desa.pd/files/undesa_pd_2015_migration_flow_documentation.pdf "International Migration Flows 2015 Revision documentation"
