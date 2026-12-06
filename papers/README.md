# Papers

One folder per paper. The folder is the single source of truth for the question, data, code, outputs and submission history.

## Folder template

```
papers/P01_short_name/
  README.md              question, data, identification, status, target journal
  paper.qmd              manuscript
  refs.bib               bibliography
  data/                  data keys and extracts; never raw restricted data
  code/                  analysis code
  outputs/               figures and tables
  reviews/               submission history, referee reports, response letters
  blog_map.md            Substack posts derived from the paper
```

## Status values

`idea` → `data` → `analysis` → `draft` → `internal review` → `submitted` → `R&R` → `accepted` → `published`; `rejected` is a terminal state that returns to `idea` or `draft`.

## Initial pipeline

| ID | Working title | Data | Target | Status |
|---|---|---|---|---|
| P0 | A source register for AI, robots and energy: 529 datasets, 37 sources and the measurement gaps | This repository | *Scientific Data* / *Data & Policy* | idea |
| P1 | Robots and the missing middle: plant-level adoption in US manufacturing | `census/robotics_2022`, `census/asm_robotics_2018_2021`, `us_census/susb` | *Small Business Economics* / *Research Policy* | idea |
| P2 | Robot imports and manufacturing employment in emerging economies | `comtrade/industrial_robots`, `ilostat/manufacturing_employment`, WDI, LPI | *World Development* / *Journal of Development Economics* | idea |
| P3 | AI adoption and the training divide | `census/btos_national`, `ons/bics_ai`, `statcan/ai_use_businesses`, M3 | *Labour Economics* / *Oxford Economic Papers* | idea |
| P4 | The electricity cost of AI adoption | `eia/*`, `eurostat/nrg_bal_c`, `lbnl/us_data_center_energy`, `census/btos_national` | *Energy Economics* / *Energy Policy* | idea |

## Submission tracker

Keep `papers/submissions.csv` current. One row per submission, not one row per paper.

## Citation format

> Das, D. (2026). *Labour-Market-Policy research register*, version 2026-12-06. GitHub. https://github.com/HackrLife/Labour-Market-Policy

Add a `CITATION.cff` before the first public release so GitHub displays the citation button.
