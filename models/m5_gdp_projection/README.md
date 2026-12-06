# M5 — GDP and GDP per capita for the top 40 economies, 2025–2055

M5 turns the demographic scenarios in M1 into GDP and GDP-per-capita paths for
the 40 economies that account for most of world output, and derives the
age-related spending pressure that sits behind each path. It is the
macroeconomic layer of the model system: M1 supplies the working-age
population, M5 converts it into output, and M7 and M8 will use the output paths
to size the MSME and manufacturing blocks.

## Data

Two first-party sources are used. The IMF World Economic Outlook (October 2026
vintage) supplies real GDP growth for 2025 and the 2026–2031 forecast, plus the
fiscal balance and public debt ratios used in the fiscal block. The World Bank
World Development Indicators supply real GDP in constant 2015 US dollars for
1990–2024 and the 2024 population level. Population paths from 2025 onward come
from the WPP 2024 medium variant already curated for M1; the working-age and
old-age dependency paths come from the M1 panel.

| Source | Series | Coverage | Rows |
|---|---|---|---|
| IMF WEO October 2026 | Real GDP growth, GDP per capita, GDP, population, inflation, unemployment, fiscal balance, public debt | 1980–2031 | 15,365 |
| World Bank WDI | GDP (constant 2015 US$), GDP per capita, population, investment share, labour force | 1990–2024 | 6,948 |

The raw API responses are stored under `data/imf/weo_2026/raw/` and the tidy
extracts as `imf_weo_2026_40.csv` and `wdi_gdp_40.csv`, with a `SOURCE.json`
recording the endpoints, vintage and retrieval date. SHA-256 checksums of the
tidy extracts are in the registry entry.

## Method

**Levels and the near term.** Real GDP in 2025 is WDI real GDP in 2024 advanced
by the WEO growth rate for 2025. The WEO forecast then carries each economy
through 2031. This anchors the model to the official outlook rather than to a
mechanical trend.

**Growth accounting after 2031.** Output follows a Cobb-Douglas production
function with a capital share of 0.35:

```
g_Y = g_A + alpha * g_K + (1 - alpha) * g_L
g_K = lambda * g_L + d
```

so that

```
g_Y = g_A + alpha * d + (1 - alpha + alpha * lambda) * g_L
```

where `g_L` is the growth of the working-age population from M1, `d` is capital
deepening (0.6% a year to 2030, falling linearly to 0.2% by 2055), and `lambda`
is 0.5: half of any change in labour supply is matched by capital within the
projection horizon. The partial adjustment avoids the implausible capital
shallowing that a fixed capital stock would impose on high-migration
scenarios, while still letting labour supply affect output per head.

**TFP.** Each country's TFP growth starts at 65% of its 2015–2024 growth in
GDP per working-age person (the complement of the capital share), bounded
between 0.2% and 2.5% a year, and converges linearly to 1.0% by 2040. The
convergence assumption is the standard long-run anchor: catch-up growth fades
as incomes approach the frontier.

**Scenarios.** Four labour-supply paths are carried through: the WPP medium
projection (baseline), zero net migration, low fertility, and the constructed
high-migration path from M1. For the non-baseline scenarios, total population
is scaled by the ratio of the scenario's working-age path to the baseline, so
that migrants and their dependants carry the baseline working-age share. The
high-migration path ramps linearly to M1's 2055 high-migration working-age
population.

**Fiscal block.** Age-related spending pressure is the change in the old-age
dependency ratio between 2025 and 2055 multiplied by an elasticity of 0.08
percentage points of GDP per point of dependency, with bounds of 0.05 and 0.12.
The central value implies that a 10-point rise in the old-age dependency ratio
adds about 0.8% of GDP to age-related spending, in line with OECD long-run
pension and health projections. The fiscal balance and debt ratio for 2025 are
reported alongside so that the pressure can be read against each country's
starting position.

## Results

The 40 economies produced about US$89.1 trillion of output in 2025 (constant
2015 dollars) and reach US$127.5 trillion in 2055 under the baseline, a real
growth rate of 1.20% a year. The ranking at the top is stable but the
composition shifts.

| Rank | Country | GDP 2025 (US$ bn) | GDP 2055 (US$ bn) | Growth 2025–55 | GDP per capita 2055 (US$) | Share of 40, 2025 | Share of 40, 2055 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | United States | 23,254 | 35,746 | 1.44% | 92,873 | 26.1% | 28.0% |
| 2 | China | 19,409 | 24,862 | 0.83% | 20,678 | 21.8% | 19.5% |
| 3 | India | 3,702 | 7,990 | 2.60% | 4,716 | 4.2% | 6.3% |
| 4 | Japan | 4,765 | 5,066 | 0.20% | 49,799 | 5.3% | 4.0% |
| 5 | United Kingdom | 3,358 | 4,722 | 1.14% | 62,196 | 3.8% | 3.7% |
| 6 | Germany | 3,684 | 4,510 | 0.68% | 58,598 | 4.1% | 3.5% |
| 7 | France | 2,745 | 3,650 | 0.95% | 53,620 | 3.1% | 2.9% |
| 8 | Canada | 1,895 | 2,848 | 1.37% | 61,427 | 2.1% | 2.2% |
| 9 | Brazil | 2,075 | 2,791 | 0.99% | 12,994 | 2.3% | 2.2% |
| 10 | Australia | 1,706 | 2,726 | 1.58% | 81,288 | 1.9% | 2.1% |

India gains 2.1 points of the 40-economy total and the United States gains 1.9,
while China loses 2.3 points and Japan 1.4. Germany and Italy each lose 0.6.
The shift is slower than headline catch-up stories imply because China's
working-age population falls sharply after 2030 and its TFP growth converges to
the global anchor; India's demographic tailwind is stronger but starts from a
much smaller capital stock and income level.

**Scenarios.** The four labour-supply paths produce a 20.8 trillion dollar range
in 2055 output:

| Scenario | GDP 2055 (US$ tn) | Growth 2025–55 | GDP per capita 2055 (US$) |
|---|---:|---:|---:|
| Baseline (WPP medium) | 127.5 | 1.20% | 22,063 |
| Zero net migration | 119.9 | 0.99% | 21,211 |
| Low fertility | 120.4 | 1.01% | 22,342 |
| High migration | 140.7 | 1.53% | 21,183 |

The zero-migration scenario removes 7.7 trillion dollars of 2055 output and
cuts the growth rate by a fifth of a percentage point. The high-migration path
adds 13.2 trillion but lowers output per head slightly, because migrants are
concentrated in working ages and capital adjusts only partially. These are
long-run supply effects; they do not include the demand, entrepreneurship and
innovation channels that migration may also affect, so they should be read as a
lower bound on the high-migration case and an upper bound on the zero case.

**Fiscal pressure.** Korea faces the largest rise in age-related spending,
4.1% of GDP by 2055 (bounds 2.6–6.2), followed by China at 3.3% (2.1–5.0),
Spain at 3.0% (1.9–4.5), Poland at 2.6% and Italy at 2.5%. Eight of the 40
economies face pressure above 2% of GDP. Korea and China combine fast ageing
with relatively low starting debt; Italy and Greece start with debt above 130%
of GDP, so the same pressure is harder to finance. The table reports the 2025
fiscal balance and debt ratio next to the pressure so that the two dimensions
can be read together.

## Files

| File | Contents |
|---|---|
| `config.yaml` | Countries, horizon, production and fiscal parameters |
| `download_m5_data.py` | Rebuilds the IMF and WDI extracts from the official APIs |
| `build_m5.py` | Builds all outputs and figures from the extracts |
| `outputs/country_year_panel.csv` | 40 countries × 31 years × 4 scenarios |
| `outputs/country_summary_2055.csv` | 2025 and 2055 levels, growth, dependency, fiscal pressure |
| `outputs/scenario_summary.csv` | Scenario totals by country group |
| `outputs/fiscal_pressure.csv` | Dependency change, spending pressure, 2025 balance and debt |
| `figures/fig1_gdp_pc_paths.png` | GDP per capita paths, top 10 by 2055 output |
| `figures/fig2_share_shift.png` | Change in share of the 40-economy total |
| `figures/fig3_ageing_growth.png` | Ageing against per-capita growth |
| `figures/fig4_fiscal_pressure.png` | Age-related spending pressure with bounds |
| `figures/fig5_scenario_bands.png` | Scenario paths for the US, China and India |

## Caveats

The model is a supply-side accounting frame, not a behavioural general
equilibrium model. It does not endogenise savings, investment, participation or
productivity responses to ageing, and it holds employment rates constant. The
TFP convergence anchor is a judgement, not an estimate; the `tfp_band` parameter
allows a sensitivity run. Migration affects output only through labour supply
and the population denominator. The fiscal elasticity is a reduced-form
calibration from OECD long-run projections, not a country-by-country estimate.
The WEO forecast is a point forecast; no forecast error distribution is carried
into the 2026–2031 segment.

These caveats bound what the numbers can be used for. They are appropriate for
ranking the scale of demographic pressure across economies and for showing the
direction of migration effects. They are not a substitute for country-specific
pension or health costing.

## Rebuild

```bash
cd models/m5_gdp_projection
python3 download_m5_data.py   # needs internet; rewrites data/imf/weo_2026
python3 build_m5.py
python3 -m unittest tests.test_m5 -v
```

The build is deterministic: the same extracts produce the same outputs. The
only network step is the downloader; `build_m5.py` reads local files.
