# M7 — MSME employment share and the middle class

M7 is the small-firm block of the model system. It measures how much of
employment and value added sits in small and medium-sized enterprises, projects
the SME share to 2035 under baseline, credit-stress and concentration
scenarios, and translates those scenarios into the share of the population in
the middle of the national income distribution. It is the block that tests the
claim that capital concentration and tighter credit are squeezing both small
firms and the middle class.

## Data

Four first-party sources are used. Eurostat's structural business statistics by
size class (`sbs_sc_ovw`) give employment and value added for the EU members in
the 40-economy set, 2021–2024. The US Census Statistics of US Businesses
(SUSB) give employment by enterprise size, 2017–2022. The World Bank Poverty
and Inequality Platform (PIP) gives the median and Gini for the latest survey
year in 37 of the 40 economies. China and India enter through official
single-point calibrations: the State Council's 2026 SME plan reports that SMEs
provide about 80% of urban employment and 60% of GDP, and India's MSME Annual
Report 2022-23 reports 110.99 million MSME jobs against about 565 million total
employed, a 19.6% share.

| Source | Measure | Coverage | Countries |
|---|---|---|---|
| Eurostat SBS (`sbs_sc_ovw`) | Employment and value added by size class | 2021–2024 | 14 EU members |
| US Census SUSB | Employment by enterprise size | 2017–2022 | United States |
| World Bank PIP | Median welfare and Gini | Latest survey, 2015–2024 | 37 of 40 |
| China State Council / MIIT | SME share of urban employment and GDP | 2026 | China |
| India MSME Annual Report / PLFS | Registered MSME employment | 2022–23 | India |

The definitions are not harmonised. The EU counts enterprises with fewer than
250 employees, the US fewer than 500, China reports the urban SME share, and
India reports registered MSMEs only, which excludes most informal enterprises.
The levels are therefore not directly comparable across countries; the model
uses each country's own definition and compares trends within countries.

## Method

**Observed shares.** For each EU country-year, SME employment is the sum of the
0–9, 10–19, 20–49 and 50–249 size classes divided by the total. SME value added
is computed the same way. For the US, the published `<500 employees` row is
used directly. China and India enter at their official calibration points.

**Trend projection.** Each country's SME employment share is projected from its
latest observation to 2035 along its own observed annual trend, estimated by
OLS and capped at ±0.5 percentage points a year. Countries with a single
observation (China, India, Portugal) are held flat in the baseline. Three
scenarios are run:

| Scenario | Assumption |
|---|---|
| Baseline | Observed trend continues |
| Credit stress | An extra 0.25 pp a year decline for six years, then 0.10 pp a year |
| Concentration | An extra 0.50 pp a year decline through 2035 |

**Middle class.** The middle class is defined relatively, as the population
with income between 75% and 200% of the national median. Under a log-normal
income distribution this share depends only on the Gini:

```
share = Phi(ln(2)/sigma) - Phi(ln(0.75)/sigma),  sigma = sqrt(2) * Phi^-1((Gini+1)/2)
```

The baseline holds the Gini constant, so the relative middle-class share is
flat; median income still grows with M5 GDP per capita. The concentration
scenario raises the Gini by 2 points a decade, and the credit-stress scenario
by 1 point a decade. These are stress tests, not forecasts.

## Results

**SME employment shares.** The latest observations range from 19.6% in India
(registered MSMEs only) to 80% in China (urban employment). Within the
comparable EU definition, Portugal (77.1%), Italy (74.0%), Czechia (69.3%) and
Poland (67.1%) have the highest SME employment shares; Germany (55.5%), France
(53.9%) and the Netherlands (59.2%) sit lower. The US is at 45.9% on its wider
<500 definition.

SME value-added shares are lower than employment shares everywhere, which is
the productivity gap at the heart of the MSME problem. Italy's SMEs produce
61.3% of value added with 74.0% of employment; Germany's produce 46.2% with
55.5% of employment; France 44.1% with 53.9%; Spain 55.9% with 64.5%. Small
firms employ more people than they pay for.

**Trends.** The 2021–2024 data show falling SME employment shares in Germany
(−0.40 pp a year), Poland (−0.41), Italy (−0.37), Spain (−0.50, at the cap) and
Denmark (−0.50, at the cap), and the US trend is −0.26 pp a year over 2017–2022.
Sweden (+0.37) and Czechia (+0.21) move the other way. By 2035 the baseline
takes Germany to 51.1%, Italy to 70.0%, Spain to 59.0%, Poland to 62.6% and the
US to 42.4%. The concentration scenario takes the US to 37.4%, Germany to
46.1%, Italy to 65.0% and Spain to 54.0%.

**Middle class.** On the relative definition, India has the largest middle
class (71.0%), followed by Czechia (66.5%), Finland (63.8%), the Netherlands
(62.5%) and Belgium (61.5%). China is at 52.0%, Germany at 55.0%, France at
57.4%, Italy at 54.1%, Spain at 55.3% and the US at 45.8%. The US has a smaller
relative middle class than most EU countries because its income distribution is
wider, not because its median is low: the US median is 72.1 international
dollars a day, against 64.2 in Germany and 57.2 in France.

Under the baseline the relative middle-class share does not change, because
growth moves the whole distribution and the Gini is held constant. Median
incomes still rise: the US median reaches 100 international dollars a day by
2055, Germany 85.8, France 74.5, Italy 61.8, China 20.3 and India 11.1. Under
the concentration scenario the middle-class share falls by about 5 points in
China (52.0% to 45.5%), 6 points in the US (45.8% to 40.3%), 7 points in
Germany (55.0% to 48.0%) and 10 points in India (71.0% to 61.4%). This is the
central policy result: growth alone does not expand the relative middle class;
the distribution has to move with it.

## Files

| File | Contents |
|---|---|
| `config.yaml` | Countries, projection parameters, scenario assumptions |
| `download_m7_data.py` | Eurostat, SUSB and calibration downloads |
| `download_pip.py` | Parallel PIP pull |
| `build_m7.py` | Builds all outputs and figures |
| `outputs/msme_observed.csv` | Observed SME employment and value-added shares |
| `outputs/msme_projection.csv` | 2025–2035 paths under three scenarios |
| `outputs/middle_class.csv` | Median income and middle-class share, 2025–2055 |
| `outputs/country_summary.csv` | One row per country with all indicators |
| `figures/fig1_sme_observed.png` | Observed SME employment shares |
| `figures/fig2_sme_2035.png` | 2035 SME shares under three scenarios |
| `figures/fig3_middle_class.png` | Middle-class share in 2055 |
| `figures/fig4_sme_middle_class.png` | SME share against middle-class share |

## Caveats

The country coverage is uneven: 17 countries have an SME observation, 37 have
a PIP distribution, and Singapore, New Zealand and Saudi Arabia have no PIP
survey. China and India have a single SME calibration point, so their
projections are flat in the baseline and scenario-driven thereafter. The EU and
US trends cover only four and six years respectively and should be read as
short-run movements, not structural decline. The middle-class projection is a
distributional accounting exercise, not a behavioural model of wages, profits
or transfers. The Gini scenarios are stress tests. There is no firm-level
credit or insolvency data in this version; the next step is to add the World
Bank Enterprise Surveys, ECB SAFE and the OECD SME financing scoreboard so that
credit conditions can be estimated rather than assumed.

## Rebuild

```bash
cd models/m7_msme_middle_class
python3 download_m7_data.py   # Eurostat and SUSB; PIP is pulled by download_pip.py
python3 download_pip.py
python3 build_m7.py
python3 -m unittest tests.test_m7 -v
```
