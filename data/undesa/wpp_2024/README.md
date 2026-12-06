# WPP 2024 extracts

This folder holds the 40-economy extracts of the UN World Population Prospects 2024 used by model M1. The full WPP files are large (the other-variants age table is 231 MB compressed), so they are not committed; the extracts are committed with the full-file SHA-256 hashes, byte sizes and official URLs in `curated/SOURCE.json`.

## Files

| File | Rows | Content |
|---|---:|---|
| `curated/wpp2024_pop_age5_medium_40.csv` | 47,040 | Medium-variant population by five-year age group and sex, 2000–2055 |
| `curated/wpp2024_indicators_medium_40.csv` | 2,240 | Medium-variant demographic indicators, 2000–2055 |
| `curated/wpp2024_pop_age5_variants_40.csv` | 80,640 | High (VarID 3), Low (VarID 4) and Zero migration (VarID 7) age structures, 2024–2055 |
| `curated/SOURCE.json` | — | Publisher, licence, retrieval date, URLs, byte sizes, SHA-256 hashes, variant codes, extract definitions |

## Units and definitions

- Population and net migration are in **thousands of persons**.
- `Time` is the calendar year at 1 July.
- `AgeGrpStart` is the lower bound of the five-year age group. The working-age aggregate is the sum of `AgeGrpStart` 15, 20, 25, 30, 35, 40, 45, 50, 55 and 60 (15–64). The old-age aggregate is `AgeGrpStart` 65 and above.
- `NetMigrations` is the modelled net migration flow in thousands; negative values are net emigration.
- The variant age table begins in 2024 because 2024 is the projection branch year. Historical age structures before 2024 are in the medium file only.

## Variant codes

| Variant | VarID |
|---|---:|
| Medium | 2 |
| High | 3 |
| Low | 4 |
| Constant fertility | 5 |
| Instant replacement | 6 |
| Zero migration | 7 |
| Constant mortality | 8 |
| No change | 9 |
| Momentum | 10 |

The WPP has no high-migration variant. M1 constructs its high-migration scenario from 1.5× the 2020–2024 average gross inflow, floored at the constant-working-age requirement.

## The 40 economies

United States, China, India, Japan, Germany, United Kingdom, France, Italy, Canada, Brazil, Russia, Korea, Australia, Spain, Mexico, Indonesia, Türkiye, Saudi Arabia, Netherlands, Switzerland, Poland, Sweden, Belgium, Argentina, Norway, Austria, United Arab Emirates, Israel, Ireland, Denmark, Singapore, Czechia, Portugal, Greece, Finland, New Zealand, Nigeria, Egypt, South Africa, Philippines.

## Regenerating the extracts

The extraction script used to build the files is kept outside the repository in the working environment; the reproducible logic is documented in `curated/SOURCE.json` and in `models/m1_migration_gap/build_m1.py`. To rebuild from the official files:

1. Download the four URLs in `SOURCE.json` and check the SHA-256 hashes.
2. Filter `LocID` to the 40 WPP location IDs (listed in `models/m1_migration_gap/config.yaml` and in the M1 source notes).
3. Keep `Time` 2000–2055 for the medium files and 2024–2055 for the variant files; keep `VarID` 3, 4 and 7 in the variant age file.
4. Write the columns listed in `SOURCE.json`; do not edit values.

## Licence

CC BY 3.0 IGO. Attribution: United Nations, Department of Economic and Social Affairs, Population Division (2024), *World Population Prospects 2024*.
