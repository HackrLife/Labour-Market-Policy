# M8 — Manufacturing, ports and China exposure

M8 measures how much of each economy's manufacturing employment sits in
activities exposed to Chinese import competition, how port and logistics
quality changes that exposure, and what reshoring, diversification and port
investment would do to manufacturing jobs by 2035. It is the trade and
production block of the model system, and the one that connects the MSME and
middle-class results in M7 to the global trading order.

## Data

Three first-party sources are used. UN Comtrade gives each economy's total
merchandise imports and imports from China for the latest year with both
observations (2023 or 2024). The World Bank Logistics Performance Index (LPI)
gives the latest overall port and logistics score on a 1–5 scale. ILOSTAT gives
total and manufacturing employment (ISIC C) for 2021–2025.

| Source | Measure | Coverage | Countries |
|---|---|---|---|
| UN Comtrade | Total and China merchandise imports | 2023–2024 | 37 of 40 |
| World Bank LPI | Overall logistics score (1–5) | Latest, 2022–2023 | 37 |
| ILOSTAT | Total and manufacturing employment | 2021–2025 | 39 of 40 |

China, Switzerland and Russia are missing from the Comtrade extract: China is
the source country rather than a destination of its own imports, and the other
two did not return a consistent pair of observations in the public preview API.
Saudi Arabia has no ILOSTAT manufacturing series. The final exposure panel
covers 35 economies.

## Method

**China import share.** For each economy, the share is imports from China
divided by total merchandise imports, both in the same year. The public
Comtrade preview returns total imports and partner imports separately, so the
years were aligned country by country before the share was computed.

**Exposure.** Manufacturing jobs exposed to Chinese import competition are

```
exposed_jobs = manufacturing_employment x China_import_share x (1 - 0.30 x port_score)
```

where `port_score` rescales the LPI to 0–1 across the sample. The 0.30 factor
means that an economy with the best logistics in the sample carries 30% less
exposure than the same economy with the worst logistics, because better ports
make it easier to switch sourcing and move up the value chain. The exposure
measure is proportional: it assumes Chinese import penetration is spread across
manufacturing in line with its share of total imports. It is an upper-bound
indicator of competitive pressure, not an estimate of jobs lost.

**Scenarios to 2035.** Manufacturing employment follows the M1 baseline
working-age population, with the manufacturing share of employment held at its
latest value. Three partial-equilibrium scenarios are layered on top:

| Scenario | Assumption | Job effect |
|---|---|---|
| Reshoring | China's import share falls 10 points by 2030 | 0.30 manufacturing jobs per point of share, phased over five years |
| Diversification | China's share falls 5 points, replaced by other Asian suppliers | 0.15 jobs per point |
| Port investment | Economies below median LPI gain 0.3 LPI points | 0.05% a year extra manufacturing employment, 2026–2035 |

The elasticities are scenario parameters, not estimated causal effects. They
translate a trade shift into domestic manufacturing jobs under the assumption
that the displaced imports are produced at home rather than replaced by third
countries.

## Results

**China dependence.** China supplies 31.4% of Indonesia's merchandise imports,
25.5% of the Philippines', 24.9% of Brazil's, 22.5% of Japan's, 22.1% of
Korea's, 21.5% of South Africa's, 20.3% of Mexico's, 18.2% of India's, 13.8% of
the United States', 12.0% of Germany's and 9.1% of Italy's. The range is wide:
the least exposed economy in the sample imports 3.7% of its goods from China,
the most exposed 31.4%.

**Exposed jobs.** The 35 economies carry 36.5 million manufacturing jobs in
activities proportional to their China import exposure. India accounts for 10.8
million, Indonesia 6.1 million, Brazil 3.0 million, Japan 2.3 million, the
United States 2.2 million, Nigeria 2.1 million, Mexico 2.0 million, Korea 1.0
million, Germany 0.9 million and the Philippines 0.9 million. Emerging
economies carry 27.0 million of the 36.5 million total (74%), the G7 6.7
million (18%) and the other advanced economies 2.8 million (8%).

For context, China's own manufacturing workforce is 215.2 million (ILOSTAT,
2023), 3.6 times India's 59.5 million and 13.6 times the US 15.8 million. The
exposure measure is therefore not a story about China losing manufacturing; it
is a story about how much of everyone else's manufacturing competes with
Chinese output.

**Ports.** Logistics scores run from 2.6 (Nigeria) to 4.3 in the sample.
India's LPI of 3.4 is above Mexico's 2.9, but India's manufacturing base is six
times larger and its China share is similar, which is why its exposure is five
times larger. Germany and Japan combine high LPI scores with large
manufacturing bases and moderate China shares, so their port advantage offsets
part of the exposure.

**Scenarios.** Reshoring 10 points of China's import share would support 5.82
million manufacturing jobs by 2035: 1.79 million in India, 0.58 million in
Indonesia, 0.47 million in the United States, 0.36 million in Brazil, 0.35
million in Nigeria, 0.31 million in Japan, 0.29 million in Mexico and 0.23
million in Germany. Diversification of 5 points would support 1.45 million, and
port investment in below-median economies 0.65 million. The reshoring gain is
16% of current exposure, which shows how much of the exposure would remain even
after a substantial trade shift.

## Files

| File | Contents |
|---|---|
| `config.yaml` | Countries, horizon, trade and port scenario parameters |
| `download_m8_data.py` | Comtrade, LPI and ILOSTAT pull |
| `fill_comtrade.py`, `align_comtrade.py` | Complete and align the Comtrade year pairs |
| `download_ilo.py` | ILOSTAT manufacturing pull |
| `build_m8.py` | Builds all outputs and figures |
| `outputs/country_exposure.csv` | China share, LPI, manufacturing employment and exposure |
| `outputs/country_summary.csv` | Exposure and 2035 scenario gains by country |
| `outputs/scenario_panel.csv` | 2025–2035 paths for all scenarios |
| `figures/fig1_exposed_jobs.png` | Top 20 economies by exposed manufacturing jobs |
| `figures/fig2_ports_china.png` | LPI against China import share |
| `figures/fig3_reshoring.png` | Exposure and the reshoring gain |

## Caveats

The Comtrade public preview has a call quota and the extract mixes 2023 and
2024 depending on the reporter; the year is recorded for every country. The
exposure measure is proportional and assumes Chinese imports compete evenly
across manufacturing; it does not use input-output coefficients, so it cannot
separate final goods from intermediates. The scenario elasticities are
assumptions, not estimates from a trade model. Port quality is measured by the
LPI, which is a perception-based index and is available only for 2022–2023.
The next step is to replace the proportional exposure with OECD TiVA foreign
value added from China and to add port-level shipping data from UNCTAD.

## Rebuild

```bash
cd models/m8_manufacturing_ports
python3 download_m8_data.py   # Comtrade quota permitting
python3 fill_comtrade.py
python3 align_comtrade.py
python3 download_ilo.py
python3 build_m8.py
python3 -m unittest tests.test_m8 -v
```
