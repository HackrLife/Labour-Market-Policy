# M3 — Skills supply, field mismatch and training need

M3 compares the flow of tertiary graduates by field with the occupations that
absorb them, measures overqualification from ILOSTAT's normative mismatch
series, and projects the workers who will need training or redeployment by
2035. It is the education layer of the model system: M2 supplies the AI
exposure and the 2035 employment baseline, M3 asks whether the education
system is producing the right fields and how many workers will need to move,
and M6 asks whether visa policy can fill the gaps that remain.

## Data

All series are first-party: UNESCO UIS, ILOSTAT, the US National Center for
Education Statistics (IPEDS), and the Chinese Ministry of Education.

| Source | Series | Coverage | Rows |
|---|---|---|---|
| UNESCO UIS | `GGR.6T7` gross graduation ratio (ISCED 6–7), `SAP.5T8` tertiary school-age population, `FOSGP.5T8.F110–F1000` graduate field shares | 448 units, 2010–2024 | 23,443 |
| ILOSTAT | `EMP_TEMP_SEX_OCU_NB_A` employment by ISCO-08 occupation; `EMP_TEMP_SEX_SKN_EDU_NB_A` normative education mismatch | 40 economies, 2021–2025; 34 economies for mismatch | 38,909 + 7,884 |
| NCES IPEDS | Bachelor's completions by 2-digit CIP (`C2015_A`, `C2019_A`, `C2023_A`, `C2024_A`) | United States, 2015–2024 | 132 CIP-year rows |
| China MOE | Ordinary bachelor graduates by discipline (2022); total ordinary bachelor graduates (2024) | China, 2022 and 2024 | 12 disciplines |

Raw files are in `data/education/` with URLs and SHA-256 hashes in
`data/education/SOURCE.json`. The UIS API returns the records used here
(`https://api.uis.unesco.org/api/public/data/indicators`); the bulk SDG and
OPRI archives are kept as the stable vintage. ILOSTAT is pulled from
`https://rplumber.ilo.org/data/indicator`.

## Method

**Graduate supply.** For each country, annual graduates are
`GGR.6T7 / 100 × SAP.5T8 / 5`. `SAP.5T8` is a five-year tertiary-age band, so
dividing by five approximates a single-year cohort; this is the model's main
supply assumption. Field shares come from the latest `FOSGP.5T8` year and are
renormalised to sum to one. The United States is replaced by IPEDS bachelor's
completions mapped from CIP to ISCED-F; China is replaced by MOE ordinary
bachelor graduates, with 2022 discipline shares applied to the 2024 total of
5,119,577.

**Field demand.** Each field is mapped to the ISCO-08 1-digit occupations that
absorb its graduates (for example, engineering to professionals, ICT
technicians, craft and plant workers). Demand growth is the weighted average
of those occupations' employment growth, 2015–2024. The field gap is supply
growth minus demand growth in percentage points.

**Mismatch index.** The country index is the graduate-weighted share of fields
with a gap above 10 percentage points. The excess-supply index is the
graduate-weighted average positive gap. Both are renormalised over fields with
both supply and demand data, so a missing field does not mechanically produce a
zero.

**Overqualification.** The ILOSTAT normative over-education rate for tertiary
workers is applied to tertiary employment to obtain an overqualified pool.

**Training need by 2035.** Declining occupation employment is the fall in each
ISCO-08 group between the latest observation and the M2 2035 baseline, holding
the latest occupation shares constant. Training need is declining jobs plus the
overqualified pool. It is a stock of workers who need reskilling or
redeployment, not an annual flow.

## Results

The 40 M2 economies produced 25.56 million tertiary graduates in the latest
year (29.40 million across the 125-country extended sample). The weighted
mismatch index is 17.7%: about one graduate in six is in a field whose supply
grew more than 10 percentage points faster than the occupations that absorb
it. The weighted overqualification rate is 42.2%. Training need by 2035 is
339.9 million workers, or 14.8% of employment in the 37 economies with a
complete estimate.

![Graduate supply growth](figures/fig1_graduate_supply_growth.png)

Supply growth is fastest in Argentina (22.8% a year), Egypt (14.8%), Belgium
(7.3%), Mexico (5.9%) and Sweden (5.7%), and negative in Russia (−7.4%),
New Zealand (−3.3%) and Poland (−2.3%). China (0.1%) and India (0.5%) are
growing slowly in aggregate because their graduate bases are already large;
their absolute flows (5.12 million and 7.17 million) dominate the global
supply picture.

![Field mismatch heatmap](figures/fig2_field_mismatch_heatmap.png)

The field picture is not a simple STEM shortage. Weighted across the 40
economies, arts and humanities graduates grew 12.1% a year against 2.4% demand
growth (a +9.7 percentage-point gap), agriculture +5.7 points, services +3.5
and health +3.1. Social sciences run the other way (−3.8 points: supply fell
2.0% while demand rose 1.8%), and natural sciences are roughly balanced
(−0.8). Engineering (+0.1), ICT (+1.1) and business (+2.6) are close to
balance. The excess is concentrated in humanities, services and agriculture,
not in engineering.

| Country | Mismatch share | Graduates, latest year |
|---|---:|---:|
| Argentina | 100% | 186,381 |
| Egypt | 73% | 765,234 |
| Indonesia | 32% | 1,283,883 |
| India | 29% | 7,166,177 |
| Mexico | 15% | 695,249 |
| Sweden | 8% | 57,299 |
| Norway | 7% | 41,139 |
| United Kingdom | 7% | 463,600 |

![Overqualification and AI exposure](figures/fig3_overqualification_exposure.png)

Overqualification and AI exposure pull in opposite directions. The economies
with the highest overqualification rates are lower-exposure emerging systems
(India 50.9%, Korea 56.0%, Mexico, Brazil), while the highest-exposure advanced
economies sit at 36–41% (United States 40.8%, Germany 38.2%, United Kingdom
36.4%). AI exposure is not a proxy for graduate mismatch; the two pressures
hit different labour markets.

![Training need](figures/fig4_training_need.png)

Korea has the highest training need (51.8% of employment: 5.5 million declining
jobs plus a 9.4 million overqualified pool), followed by the United Arab
Emirates (36.3%), the United States (30.9%), Japan (30.6%) and Spain (30.6%).
China's need is 40.0 million (5.9% of employment), almost entirely from
declining occupations rather than overqualification, because no comparable
ILOSTAT mismatch series exists for China. India's need is 64.1 million (13.4%):
28.1 million declining jobs plus a 36.0 million overqualified pool.

## What a field reallocation would do

The model also runs a static composition test. For each country with field-gap
data, it moves 10 or 20 percentage points of the graduate cohort out of fields
with a gap above 10 points and into either the shortage fields (gap below zero)
or engineering and ICT, then recomputes the mismatch and excess-supply indices
with the observed field gaps held fixed. This is a diagnostic of composition,
not a forecast of reform: it does not model how supply responds, how demand
changes, or how graduates choose fields.

| Scenario | Graduates in oversupplied fields, % | Excess-supply index |
|---|---:|---:|
| Baseline | 17.7 | 5.0 |
| Rebalance 10pp to shortage fields | 12.5 | 4.0 |
| STEM 10pp to engineering and ICT | 13.1 | 4.1 |
| Rebalance 20pp to shortage fields | 10.0 | 3.5 |

![Field reallocation scenarios](figures/fig5_reallocation_scenarios.png)

Moving 10 points of the cohort into shortage fields cuts the mismatch index by
5.2 points (29%) and the excess-supply index by 1.0 point. Moving the same 10
points into engineering and ICT cuts the mismatch by only 4.6 points and the
excess-supply index by 0.9, because engineering (+0.1) and ICT (+1.1) are not
shortage fields; the policy reduces the headline mismatch by adding graduates
to fields that are already close to balance. Doubling the reallocation to 20
points takes the mismatch index to 10.0%, close to the 10-point threshold that
defines a field as mismatched.

## What this implies for education and visa policy

1. **The marginal graduate is not in STEM.** The largest field gaps are in
   arts, humanities, services and agriculture. Expanding engineering places
   further is not supported by the 2015–2024 occupation data: a 10-point
   reallocation to shortage fields cuts the mismatch index to 12.5%, while the
   same reallocation to engineering and ICT only reaches 13.1%. The shortage is
   in social sciences and, more weakly, natural sciences.
2. **Overqualification is a stock problem, not a flow problem.** The
   overqualified pool is larger than the declining-jobs component in the
   United States, Korea, India, Germany and the United Kingdom. Reskilling the
   existing stock matters more than changing this year's intake.
3. **Training need is concentrated in large, ageing and credential-heavy
   labour markets.** Korea, the United States, China, India and Japan account
   for most of the 339.9 million. A global training programme that ignores
   China and India misses the majority of the need.
4. **Visa policy should target fields with genuine shortages.** The skills-first
   visa lever in M6 raises work permits by 25.2%, but it is field-blind. M3
   says the fields to prioritise are social sciences, natural sciences and
   health, not engineering or ICT, where supply and demand are already close.
5. **Education reform should shift the composition of supply, not just the
   level.** The reallocation test shows that composition is the lever: 10
   points moved from oversupplied to shortage fields cuts the mismatch index
   by 29%, and 20 points brings it to 10%. The data support selection, quality
   and field planning more than a simple expansion argument: the systems with
   the largest excess supply are those that expanded access fastest without
   matching field demand.

## Limitations

- The field-to-occupation mapping is a judgement. It follows ISCED-F/ISCO-08
  conventions but no official crosswalk exists at this level of aggregation.
- UIS `SAP.5T8` is a five-year band; dividing by five is an approximation.
  Countries with a GGR only before 2015 are flagged: Brazil uses 2012 GGR with
  2024 population, Ireland 2010 with 2024 population. The Philippines, Nigeria
  and the UAE have no GGR and use the income-group median GGR applied to their
  own UIS school-age population. All are marked in `supply_vintage`.
- Canada, New Zealand, Saudi Arabia and South Africa have no ISCO-08 series in
  ILOSTAT and use the global median occupation distribution; their training
  need is left missing when that bridge produces no decline and no
  overqualified pool.
- China's occupation distribution is the 2020 census seven-group table,
  bridged to ISCO-08 and held constant; its field supply uses 2022 discipline
  shares applied to 2024. China has no field mismatch index or
  overqualification rate.
- Japan reports only seven ISCO-08 groups (no clerical support and no craft
  workers); the missing groups are excluded from its decline calculation.
  Mismatch is missing for Japan and China.
- Overqualification is missing for Japan, Canada, Singapore, New Zealand,
  China and Saudi Arabia.
- Training need is a stock, not a flow, and excludes unemployed and inactive
  people who may also need training.
