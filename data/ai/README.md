# ai — AI and the labour market

First-party evidence on how AI is used and how it shows up in labour markets: adoption by firms, use by workers, the task content of occupations, and the employment, wage and vacancy outcomes that follow.

This domain is separate from `micro`. `micro` holds occupation-level structure and exposure measures (O*NET, Eloundou et al.); `ai` holds the adoption and use series that say whether AI is actually being deployed, by whom, and where.

## Sources in scope

| Source | Instrument | AI content from | Frequency |
|---|---|---|---|
| US Census Bureau | Business Trends and Outlook Survey (BTOS) | 2023 | biweekly/monthly |
| Federal Reserve Board | Survey of Household Economics and Decisionmaking (SHED) | 2023 | annual |
| Eurostat | ICT usage in enterprises (`isoc_e_ai`) | 2021 | annual, AI module in selected years |
| Eurostat | ICT usage in households and by individuals (`isoc_ci_ai_i`) | 2021 | annual, AI module in selected years |
| Eurostat | EU Labour Force Survey | none (outcome baseline) | quarterly/annual |
| Cedefop | European Skills and Jobs Survey (ESJS) | 2021 | ad hoc |
| Eurofound | European Working Conditions Survey (EWCS) | 2021 | ad hoc |

The source-by-source detail, including first year of collection and the years actually available in 2021–2026, is in `docs/ai_jobs/SOURCE_MAP.md`.

## Layout

Follows the repository convention in `src/labobs/storage.py`:

```
data/ai/<source>/<dataset>/vintages/<YYYY-MM-DD>/payload.<ext>   untouched download
data/ai/<source>/<dataset>/vintages/<YYYY-MM-DD>/meta.json      url, sha256, size, fetched_at
data/ai/<source>/<dataset>/latest.csv                           tidy table from the latest vintage
data/ai/curated/<series>.csv                                    hand-curated series
```

## Rules

- Raw vintages are never edited. A correction is a new vintage.
- Curated CSVs use the repository schema `series, region, period, value, unit, source, url`.
- Every dataset carries its publisher's licence in `registry/sources/*.yaml`; restricted sources store hashes and derived aggregates only.
- AI definitions differ across instruments (Eurostat asks which AI technologies an enterprise uses; BTOS asks whether AI was used in producing goods or services). Comparability notes live with the dataset, not in the connector.
