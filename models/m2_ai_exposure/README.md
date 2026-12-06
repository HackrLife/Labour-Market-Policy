# M2 — AI task exposure and occupational demand for the top 40 economies

M2 converts the ILOSTAT generative-AI exposure gradients into employment paths
for the 40 economies that account for most of world output. It is the
occupational layer of the model system: M1 and M5 supply the working-age
population and output paths, M2 asks how much of each labour market sits in
high-exposure occupations and what adoption scenarios do to that employment,
and M3 and M6 use the result to size training and visa policy.

## Data

| Source | Series | Coverage | Use in M2 |
|---|---|---|---|
| ILOSTAT | Employment by sex and generative-AI exposure (`EMP_TEMP_SEX_GAI_NB_A`) | 125 economies, 1996–2025; 65 with a 2024 observation | Direct exposure gradients 1–5 and total employment |
| ILO Working Paper 140 | Refined global index of occupational exposure to GenAI (2025) | Global, regional and income-group estimates | Method and interpretation; 25% of global employment exposed, 3.3% in the highest gradient |
| M5 / WPP 2024 | Working-age population, 2025–2055, 40 economies | 2025–2055 | Demographic employment path |
| World Bank | FY2025 income classification | 40 economies | Bridge for countries without an ILOSTAT gradient |

The raw ILOSTAT vintage is stored under
`data/ai/ilostat/employment_by_ai_exposure_annual/` with its SHA-256 hash. The
model reads the tidy `latest.csv`; no values are edited.

## Method

**Exposure.** For each country with a 2024 ILOSTAT observation, the high-exposure
share is employment in gradients 4 and 5 as a share of total employment. The
weighted exposure intensity is

```
X = (1·G1 + 2·G2 + 3·G3 + 4·G4 + 5·G5) / (5·total)
```

so that a labour market entirely in the lowest gradient scores 0.2 and one
entirely in the highest scores 1.0. The denominator is total employment,
including the `GAI_GRADIENT_X` no-exposure residual, so a country with a large
unexposed workforce scores below 0.2 (Nigeria is 0.08).

**Direct and bridged countries.** Twenty-four of the 40 economies have a direct
ILOSTAT gradient. The other sixteen — including China and the United States —
do not, because the ILO global estimation model does not publish a 2024
gradient for them. Those countries receive the employment-weighted average
exposure of their World Bank income group, computed only from the directly
observed countries in that group, and are flagged `bridge = True`. This is a
transparent bridge, not an estimate of the missing national data.

**Employment in 2025.** For direct countries, total employment in the 2024
ILOSTAT gradient is used as the 2025 level. For bridged countries, 2025
employment is the M5 working-age population multiplied by the employment rate
of the same income group among direct countries.

**Demographic path.** Employment before AI effects follows the M5 baseline
working-age population:

```
E0(y) = E(2025) · WAP(y) / WAP(2025)
```

**AI effect.** Each scenario sets a 2025 adoption share `a0` and a 2055 share
`a1`, applied linearly. Only adoption above the 2025 level affects employment,
so the 2025 index is exactly 100. With `τ = 0.35` of tasks exposed inside an
exposed occupation, the displacement and augmentation terms are

```
D(y) = E · τ · (a(y) − a0) · s
A(y) = E · τ · (a(y) − a0) · g + (1 − E) · (a(y) − a0) · n
E(y) = E0(y) · (1 + A(y) − D(y))
```

where `s` is the substitution share, `g` the augmentation share and `n = 0.02`
the job-creation effect of adoption outside exposed occupations. The
parameters are scenario assumptions, not estimated elasticities.

## Scenarios

| ID | Adoption 2025 → 2055 | Substitution `s` | Augmentation `g` | Interpretation |
|---|---|---|---|---|
| `s0_slow` | 5% → 25% | 0.60 | 0.25 | Slow diffusion, current bottlenecks persist |
| `s1_baseline` | 10% → 50% | 0.60 | 0.25 | Central case |
| `s2_accelerated` | 15% → 80% | 0.60 | 0.25 | Rapid capability and adoption gains |
| `s3_augmentation` | 15% → 80% | 0.30 | 0.50 | AI complements workers; firms redesign jobs |
| `s4_substitution` | 15% → 80% | 0.80 | 0.15 | Cost-cutting dominates; little job redesign |

## Results

![Exposure by country](figures/fig1_exposure_by_country.png)

Exposure is highest in Norway (32.3%), Austria (31.5%) and Germany (31.1%),
and lowest in Nigeria (3.7%), Egypt and Indonesia. The income gradient is
clear — 28% of employment in high-income countries, 20% in upper-middle-income
countries and 13% in lower-middle-income countries — but the dispersion within
groups is large: India (14.8%) is closer to Brazil (20.0%) than to Nigeria.

![Exposure and income](figures/fig3_exposure_vs_income.png)

The 40 economies employed 2.34 billion people in 2025. On the M5 demographic
baseline that falls to 2.25 billion by 2055 (−4.0%), driven by China, Japan,
Korea and Europe. AI adoption operates on top of that demographic path:

| Scenario | 2055 employment, m | Change vs baseline, m | Change, % |
|---|---:|---:|---:|
| No AI effect | 2,246.8 | — | — |
| Slow adoption | 2,243.9 | −2.9 | −0.13 |
| Baseline | 2,240.9 | −5.9 | −0.26 |
| Accelerated | 2,237.3 | −9.5 | −0.42 |
| Augmentation-led | 2,289.6 | +42.8 | +1.91 |
| Substitution-heavy | 2,208.7 | −38.1 | −1.70 |

In the baseline scenario the model displaces 35.1 million jobs and augments
29.3 million, a gross turnover of 64 million against a net loss of 5.9 million.
That ratio is the central result: exposure is not displacement, and the
difference between the augmentation and substitution scenarios (+42.8 million
versus −38.1 million) is larger than the net effect of the central case.

![Scenario paths](figures/fig2_scenario_paths.png)

| Economy | Exposure, % | 2025 employment, m | Baseline 2055, m | Baseline AI effect, % | Accelerated AI effect, % |
|---|---:|---:|---:|---:|---:|
| United States (bridge) | 28.4 | 165.9 | 172.6 | −0.82 | −1.33 |
| China (bridge) | 19.6 | 679.1 | 459.6 | −0.32 | −0.52 |
| India | 14.8 | 482.8 | 541.3 | −0.04 | −0.07 |
| Germany | 31.1 | 42.8 | 34.9 | −0.97 | −1.58 |
| Brazil | 20.0 | 102.1 | 91.2 | −0.34 | −0.55 |
| Nigeria | 3.7 | 93.1 | 174.4 | +0.59 | +0.96 |

![Net employment change](figures/fig4_net_employment_change.png)

China's working-age population falls so fast that its baseline employment
declines by 220 million by 2055, more than thirty times the AI effect in the
central scenario. India's working-age population still grows, so its baseline
employment rises by 58 million; AI adoption shaves less than 0.1% off that
path. The demographic and AI transitions therefore hit different economies at
different times: ageing dominates in China and Europe, while AI exposure
dominates the policy debate in the high-income economies where exposure is
highest.

## What this implies for policy

1. **Training has to be targeted at the exposed occupations, not the whole
   workforce.** The 35 million displaced in the baseline are concentrated in
   clerical, administrative and customer-service work in high-income
   economies. That is where retraining and job redesign pay.
2. **The augmentation scenario is a policy choice, not a forecast.** The
   +42.8 million outcome requires firms to redesign tasks, workers to retain
   agency over AI-assisted work, and institutions to share the productivity
   gain. Without that, the same adoption path produces the −38.1 million
   substitution outcome.
3. **China and the United States need national exposure data.** The two largest
   labour markets are bridged from their income-group averages. A national
   gradient for either would change the global total more than any scenario
   parameter.

## Limitations

- Exposure is measured in 2024 and held constant; occupational structure is
  fixed within each country.
- Sixteen countries, including China and the United States, use an
  income-group bridge rather than a national gradient.
- The model has no wage adjustment, no general-equilibrium demand channel and
  no endogenous adoption response to wages.
- Employment before AI effects follows the M5 demographic baseline only; it
  does not model changes in participation, hours or retirement age.
- The scenario parameters are assumptions. The model is built to compare
  scenarios, not to predict the adoption path.

## Files

| File | Contents |
|---|---|
| `config.yaml` | Country list, income groups, scenario parameters, paths |
| `build_m2.py` | Builds all outputs and figures |
| `outputs/country_summary.csv` | Exposure, employment and 2055 outcomes by country |
| `outputs/scenario_panel.csv` | 40 countries × 31 years × 5 scenarios |
| `outputs/group_summary.csv` | Income-group and M5-group aggregates |
| `outputs/global_summary.csv` | 40-economy totals |
| `figures/` | Four figures used above |
