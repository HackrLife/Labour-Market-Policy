# P0 — A source register for AI, robots and energy

**Status:** idea

**Target:** *Scientific Data* (data descriptor), *Data & Policy*, or *Journal of Open Research Software*.

## Question

How should researchers measure AI adoption, robot adoption, robot production, robot trade and the energy footprint of AI, and what can legally be redistributed?

## Contribution

A reproducible source register of 529 datasets from 37 publishers, with four contributions:

1. A licence classification that separates open, attribution-only and restricted data.
2. A measurement taxonomy that separates robot production, trade, adoption and installed stock.
3. A model-alignment map from each dataset to topics T1–T12 and models M1–M8.
4. A gap map showing where no official open data exist, especially global robot installations and China/India firm-level AI adoption.

## Data

The repository itself: `registry/sources/*.yaml`, `docs/research_register/datasets.csv`, `docs/research_register/models.yaml`, `models/*/outputs/`, and the source maps in `docs/ai_jobs/`, `docs/migration_jobs/`, `docs/education_jobs/` and `docs/research_register/ENERGY_ROBOTICS_AUTOMATION_SOURCES.md`.

No restricted raw data are included. The paper describes the register, not the underlying restricted values.

## Method

1. Define the inclusion rule: official statistical body, international organisation, or peer-reviewed replication archive.
2. Classify each source's licence from the publisher's terms page.
3. Verify each dataset identifier against documentation or a live response.
4. Map each dataset to the topic and model it can serve.
5. Flag every gap where a required measurement does not exist in open official data.

## Outline

1. Introduction: the measurement problem in AI-and-work research.
2. Inclusion and licence rules.
3. The four robot concepts.
4. The register: 529 datasets, 37 publishers, 130 core.
5. Model alignment: M1–M8.
6. Gap map.
7. Reuse and reproducibility.
8. Limitations and maintenance.

## Blog map

| Post | Format | Data | Status |
|---|---|---|---|
| What 529 datasets can and cannot tell you | Data Debates | `docs/research_register/datasets.csv` | idea |
| Four things people call a robot | Data Debates | `census/robotics_2022`, `comtrade/industrial_robots`, `nbs_china/industrial_robot_output`, `estat_japan/industrial_robot_production` | idea |
| The data you cannot legally get | Data Debates | `iea/*`, `irena/*`, `comtrade/*` | idea |

## Next action

Write the one-page abstract and the inclusion-rule section before pulling any new data. The register is the data; the paper is the argument about measurement.
