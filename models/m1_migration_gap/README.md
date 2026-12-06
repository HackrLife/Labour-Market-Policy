# M1 — Demographic accounting and the 2055 migration gap

## Question

How much net migration would each of the 40 largest economies need to hold its working-age population at the 2025 level through 2055? How does that compare with the migration actually observed in 2015–2024? Can the main origin countries — India, China, Nigeria and the Philippines — supply the implied outflow without emptying their own working-age populations? And what happens to old-age dependency under baseline, low-fertility, high-migration and constant-working-age scenarios?

This is an accounting model, not a forecast of policy. It converts the UN's demographic projections into the migration volume that would be required for a simple labour-force objective, then tests whether the implied flows are demographically available at the origin. The answer is used in the thesis as the demographic constraint that visa, education and industrial policy must operate within.

## Headline results

The 40 destinations would need **22.2 million net migrants per year** in 2026–2055 to hold their working-age populations at 2025 levels. Their actual average net migration in 2015–2024 was **3.4 million per year**, so the required flow is **6.5 times** the recent level.

China accounts for 13.9 million of the 22.2 million. Excluding China, the 40 destinations would need 8.4 million per year against 3.8 million actual — still **2.2 times** recent flows.

Nineteen of the 40 destinations have a positive gap between required and current gross inflows. The largest absolute gaps are China (13.9 million per year), Japan (0.87 million), Russia (0.77 million), Brazil (0.60 million), Korea (0.56 million), Italy (0.47 million), Spain (0.28 million), Poland (0.25 million), Germany (0.14 million) and France (0.14 million). Relative to current inflows, the gap is largest in Korea (6.2×), Japan (5.4×), Italy (5.4×), Poland (4.4×), Russia (3.4×), Singapore and Czechia (2.8×), Portugal, France and Spain (2.4×).

The other cluster is the opposite: the United States, United Kingdom, Canada, Australia, the Netherlands, Sweden, Norway, Denmark, Ireland and New Zealand already receive more net migration than the constant-working-age benchmark requires. Their policy question is composition and absorption, not volume.

Old-age dependency in 2055 is highest in Korea (80.8 people aged 65+ per 100 aged 15–64), Japan (73.6), Italy (70.8), Spain (70.3), Greece (64.9), Poland (64.3) and China (62.7). Holding the working-age population at its 2025 level lowers these ratios to 50.6 in Korea, 54.0 in Japan, 50.8 in Italy, 52.8 in Spain, 47.8 in Greece, 46.5 in Poland and 44.1 in China. The low-fertility variant raises them further: Korea 88.5, Japan 79.5, China 67.9.

The origin check is the binding constraint. At an annual emigration ceiling of 0.5% of the origin's 2055 working-age population, and limited by the origin's own demographic surplus, India could supply 4.75 million a year, Nigeria 1.25 million, the Philippines 0.47 million and China none — China's own requirement (13.9 million) exceeds its ceiling (3.3 million). The four origins together could supply **6.5 million a year, 29% of the 22.2 million gap**, or 77% of the gap excluding China. Even at a 1% ceiling the four origins cover only 35% of the total gap (94% excluding China). The gap is therefore not primarily a visa-policy quantity problem; it is a demographic availability problem.

## Data

The model uses the **UN World Population Prospects 2024** standard projection files, downloaded on 6 December 2026 from the official `population.un.org` bulk CSV endpoints. The full files are not committed because the largest is 231 MB compressed; the untouched 40-economy extracts are committed in `data/undesa/wpp_2024/curated/`, and the full-file SHA-256 hashes, byte sizes, URLs and licence are recorded in `SOURCE.json`.

| Input | Variant | Use |
|---|---|---|
| `WPP2024_PopulationByAge5GroupSex_Medium.csv.gz` | Medium | Baseline age structure, 2000–2055 |
| `WPP2024_Demographic_Indicators_Medium.csv.gz` | Medium | Total population, births, deaths, net migration, 2000–2055 |
| `WPP2024_PopulationByAge5GroupSex_OtherVariants.csv.gz` | High, Low, Zero migration | Scenario age structures, 2024–2055 |
| `WPP2024_Demographic_Indicators_OtherVariants.csv.gz` | All variants | Variant identification and cross-checks |

The 40 economies are the 40 largest in the WPP 2024 location list by output or population: the G7, 20 other advanced economies, and 13 emerging economies including China, India, Brazil, Russia, Mexico, Indonesia, Türkiye, Saudi Arabia, South Africa, Nigeria, Egypt and the Philippines. The full list is in `config.yaml`.

WPP population and migration values are in thousands of persons. The working-age population is the sum of the five-year age groups from 15 to 64; the old-age population is 65 and over.

## Method

### Working-age accounting

For country \(i\) and year \(t\), let \(W_{i,t}\) be the population aged 15–64 and \(M_{i,t}\) the net migration flow. The WPP medium projection embeds migration; the **zero-migration variant** removes it while holding fertility and mortality at their medium paths. The difference between the two gives the migration contribution to the age structure.

The target is the 2025 working-age population, \(W^*_i = W_{i,2025}\). The zero-migration path \(W^0_{i,t}\) is taken directly from the WPP Zero migration variant. The net migration stock needed by year \(t\) is

\[
R_{i,t} = \frac{W^*_i - W^0_{i,t}}{s_i},
\]

where \(s_i\) is the share of net migrants who are of working age. The annual flow requirement is the positive increment \(\max(0, R_{i,t} - R_{i,t-1})\). The average annual requirement over 2026–2055 is the peak required stock divided by 30; the 2055 flow is the final increment. Both are reported because the requirement accelerates in ageing countries: China's average is 13.9 million a year but its 2055 flow is 21.2 million.

### Migrant age structure

\(s_i\) is not imposed from outside. The WPP medium minus zero-migration age distribution in the first projection year 2025 identifies the age profile of the migration that the UN itself embeds in the baseline. For most countries the working-age share is close to 0.75; the United Arab Emirates and Saudi Arabia are around 0.93–0.95 because their migration is dominated by young guest workers, and Nigeria is lower because its net outflow is more family-based. Values are bounded between 0.60 and 0.95; countries with net migration below 5,000 in absolute value are assigned the default 0.75.

The same difference gives the share of migrants aged 65 and over at arrival, \(s^{65}_i\), which is used to age migrant cohorts into the 2055 old-age population. A migrant who arrives at age \(a\) in year \(t\) is \(a + (2055-t)\) in 2055; the model sums the arrival age distribution over all cohorts whose 2055 age is 65 or above.

### Gap

The actual flow is the WPP medium `NetMigrations` average over 2015–2024 (ten full years before the 2025 branch) and, separately, 2020–2024. The gap is

\[
G_i = \max(0, \text{required}_i - \max(0, \text{actual}_i)).
\]

Using gross positive inflows avoids treating net emigration as if it were an immigration programme. The signed net gap (required minus actual, including negative actual flows) is also reported. The cumulative additional migration is \(30 \times G_i\).

### Scenarios

| Scenario | Construction |
|---|---|
| Baseline | WPP medium variant |
| Zero migration | WPP Zero migration variant |
| Low fertility | WPP Low variant; the zero-migration low-fertility path is the zero-migration path plus the Low-minus-Medium working-age difference. The WPP fertility variants share the same migration path, so this isolates the fertility effect. |
| High migration | Constructed: 1.5× the 2020–2024 average gross inflow, but never below the constant-working-age requirement. The WPP has no high-migration variant, so this is a policy scenario, not a UN projection. |
| Constant working age | The required migration path above; the working-age population is held at 2025 and the 65+ population is the zero-migration path plus the aged migrant cohorts. |

### Origin feasibility

For each origin \(j\), the export capacity is the minimum of:

- a policy ceiling: 0.5% of the origin's 2055 working-age population per year (sensitivity 0.25% and 1.0%);
- the origin's **demographic export surplus**: the maximum rise of its zero-migration working-age population above the 2025 level, averaged over 30 years. This is the flow that would still leave the origin's working-age population where it started.

The domestic immigration need of the origin is subtracted. A negative net capacity means the origin is a net importer in the scenario, not a supplier. Coverage is the sum of net capacities divided by the total destination gap.

## Results

### The aggregate gap

| Metric | Thousand per year | Ratio to actual |
|---|---:|---:|
| Required, 40 destinations | 22,230 | 6.5× |
| Actual, 2015–2024 | 3,446 | 1.0× |
| Required excluding China | 8,379 | 2.2× |
| Actual excluding China | 3,786 | 1.0× |

The aggregate is dominated by China, but the conclusion does not depend on it: even without China, the required flow is more than twice the recent one. The gap is concentrated in ageing East Asia and Europe, not spread evenly across the 40.

### Which destinations

| Country | Required 2026–2055 | Actual 2015–2024 | Gap | Ratio |
|---|---:|---:|---:|---:|
| China | 13,851 | −340 | 13,851 | n/a |
| Japan | 1,062 | 196 | 867 | 5.4× |
| Russia | 1,089 | 317 | 772 | 3.4× |
| Brazil | 604 | −179 | 604 | n/a |
| Germany | 644 | 501 | 143 | 1.3× |
| Korea | 662 | 107 | 555 | 6.2× |
| Italy | 575 | 107 | 468 | 5.4× |
| Spain | 483 | 202 | 281 | 2.4× |
| Poland | 316 | 71 | 245 | 4.4× |
| France | 233 | 96 | 137 | 2.4× |

The United States (1,217 required against 1,395 actual), the United Kingdom (294 against 339), Canada (250 against 345), Australia (82 against 174), the Netherlands (98 against 109), Sweden (46 against 72), Norway (29 against 31), Denmark (25 against 28), Ireland (21 against 34) and New Zealand (15 against 43) have no positive gap. These are the destinations where the current policy regime is already at or above the constant-working-age benchmark. The policy question there is who arrives, how quickly they are absorbed and whether the inflow is sustainable, not how to increase the volume.

### Old-age dependency

| Country | 2025 baseline | 2055 baseline | 2055 zero migration | 2055 constant W | 2055 low fertility |
|---|---:|---:|---:|---:|---:|
| Korea | 29.3 | 80.8 | 85.7 | 50.6 | 88.5 |
| Japan | 51.0 | 73.6 | 80.2 | 54.0 | 79.5 |
| Italy | 39.7 | 70.8 | 76.4 | 50.8 | 76.6 |
| Spain | 32.9 | 70.3 | 77.7 | 52.8 | 75.9 |
| Greece | 38.9 | 64.9 | 69.0 | 47.8 | 69.9 |
| Poland | 32.0 | 64.3 | 62.4 | 46.5 | 69.4 |
| China | 21.4 | 62.7 | 62.0 | 44.1 | 67.9 |
| Germany | 38.0 | 55.3 | 61.9 | 45.1 | 59.2 |

Holding the working-age population constant is the single largest lever on dependency in the ageing countries: it cuts Korea's 2055 ratio by 30 points, Japan's by 20, Italy's by 20, Spain's by 18 and China's by 19. Low fertility adds another 5–8 points. In the countries whose working-age population is still growing (the United States, Canada, India, Indonesia, Mexico, Egypt, Israel, South Africa, Saudi Arabia and the UAE), the constant-2025 constraint is not a policy improvement: it would require emigration and can raise the dependency ratio. The scenario columns should therefore be read as accounting counterfactuals, not welfare rankings.

The UAE and Saudi Arabia are the clearest examples of policy-dependent demography. Their baseline 2055 dependency ratios are 3.0 and 13.7 because the WPP assumes continued young labour immigration; with zero migration they rise to 55.5 and 36.5. A guest-worker model that stops admitting workers ages very quickly.

### Origins

| Origin | 2055 working-age | Cap at 0.5% | Demographic surplus | Domestic need | Net capacity |
|---|---:|---:|---:|---:|---:|
| India | 1,122,983 | 5,615 | 4,752 | 0 | 4,752 |
| China | 667,855 | 3,339 | 136 | 13,851 | 0 |
| Nigeria | 250,983 | 1,255 | 3,771 | 0 | 1,255 |
| Philippines | 93,096 | 465 | 597 | 0 | 465 |
| Four origins | — | 10,675 | 9,256 | 13,851 | 6,473 |

At the 0.5% ceiling the four origins cover 29% of the total gap; excluding China, 77%. At 0.25% the coverage is 16.5% (43.6% excluding China); at 1.0% it is 35.3% (93.5% excluding China). The ceiling binds for Nigeria and the Philippines; the demographic surplus binds for India at the 1% ceiling; China has no net capacity at any ceiling because its own requirement exceeds its export capacity.

This is the central policy result of M1. The destinations with the largest gaps — China, Japan, Korea, Italy, Spain — are themselves ageing and have little demographic room. The origins with the most room — India, Nigeria, the Philippines — are not the destinations with the largest demand, and their surpluses are finite. The 2055 gap cannot be closed by scaling up existing visa programmes; it requires either higher participation and productivity, a higher retirement age, or a much larger and more selective immigration system than any current OECD programme.

## What this means for the thesis

1. **Visa policy is a allocation problem, not only a volume problem.** The volume implied by constant working-age populations is 6.5× recent flows and is not available at the origin. The policy question becomes how to select, retain and integrate the smaller flow that is available, and how to share it across destinations.
2. **China is the pivot.** In the WPP 2024 baseline China is a net emigration country; in the constant-working-age accounting it is the world's largest structural immigration need. That reversal changes the geopolitics of migration and the meaning of "origin country" in the 2040s.
3. **The US–UK–Canada–Australia cluster is the exception.** These destinations already exceed the constant-working-age benchmark. Their constraint is absorption and composition, which connects M1 to T5 (immigrant integration) and T6 (education and mismatch).
4. **Education and skills policy are complements, not substitutes.** The demographic gap is too large to be closed by training alone, but the smaller flows that are available will be more valuable, and selection will matter more. This is the bridge from M1 to M3 (mismatch) and M5 (GDP per capita forecasts).
5. **The 2055 constraint is not a prediction.** It is a benchmark that shows how far current demographic paths are from a constant labour force. The thesis will use it to frame the policy space, not to forecast actual migration.

## Assumptions and limitations

- The WPP medium variant is the baseline. Its 2020–2024 migration estimates include the post-pandemic surge, which is unusually high in the United States, Canada and the United Kingdom; the "actual" comparison is therefore generous to those destinations.
- The zero-migration variant is the clean counterfactual for migration, but it holds fertility and mortality at medium. The low-fertility zero-migration path is constructed from the Low–Medium difference because the WPP does not publish a combined low-fertility/zero-migration age table.
- Migrant age shares are derived from the WPP medium-minus-zero difference in 2025. For net-emigration countries this describes the age profile of emigrants, not immigrants; the bounds and defaults limit the distortion.
- The model holds participation, retirement age and productivity constant. It says nothing about labour demand, wages or the employment rate of migrants; those belong to M3 and M5.
- The origin ceiling (0.5% of working-age population) and the demographic surplus are supply-side accounting constructs. They are not estimates of willingness to emigrate, and they ignore bilateral corridors, language, diaspora and visa preferences.
- Origin coverage is aggregate, not destination-specific. A destination-by-origin allocation would require the UN bilateral stock matrix and is left for the corridor model (M4).
- The high-migration scenario is constructed, not a WPP variant. It is a policy sensitivity, not a UN projection.
- WPP net migration is modelled and can be a residual; negative values for China, India, Brazil, Mexico and the Philippines should be read as net emigration estimates, not precise flow counts.

## Files

| File | Content |
|---|---|
| `config.yaml` | 40 economies, scenario parameters, windows, paths |
| `build_m1.py` | Reproducible build: reads the curated WPP extracts, writes all outputs and figures |
| `outputs/country_summary_2055.csv` | One row per country: working-age paths, required flows, gaps, dependency under five scenarios, migrant age shares, export surplus |
| `outputs/country_year_panel.csv` | Country × year panel, 2025–2055: working-age baseline/zero/low, 65+ baseline/zero, net migration, required stock and flow, dependency |
| `outputs/origin_feasibility.csv` | Four origins × three ceilings plus the combined row: cap, surplus, domestic need, net capacity, coverage |
| `outputs/scenario_summary.csv` | G7, other advanced and emerging aggregates |
| `figures/fig1_working_age_paths.png` | Working-age population, medium vs zero migration, six economies |
| `figures/fig2_required_vs_actual.png` | Required vs actual annual net migration, top 20 excluding China |
| `figures/fig3_gap_ratio.png` | Required ÷ actual ratio for destinations with positive inflows |
| `figures/fig4_dependency_2055.png` | 2055 old-age dependency, baseline vs constant working age |
| `figures/fig5_origin_feasibility.png` | Origin cap, demographic surplus, domestic need and net capacity |

## Reproduce

```bash
cd models/m1_migration_gap
python3 build_m1.py
```

The build needs only `pandas`, `numpy`, `PyYAML` and `matplotlib`. It reads `data/undesa/wpp_2024/curated/` and writes to `outputs/` and `figures/`. The full WPP source files can be re-downloaded from the URLs in `data/undesa/wpp_2024/curated/SOURCE.json` and checked against the recorded SHA-256 hashes.

## Citation

United Nations, Department of Economic and Social Affairs, Population Division (2024). *World Population Prospects 2024*, standard projection files, medium, low and zero-migration variants. Data downloaded 6 December 2026. CC BY 3.0 IGO.
