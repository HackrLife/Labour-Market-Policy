# M6 — Visa policy simulation for OECD destinations

M6 models the visa mix of OECD destinations and simulates five policy levers:
shifting family and humanitarian permits into work, converting students into
work permits, capping temporary work, expanding work permits across the board,
and holding the 2024 baseline. It is the visa layer of the model system: M1
sets the migration requirement, M2 sets the AI-exposure pressure on the
workforce, and M6 asks which permit routes can respond and how quickly.

## Data

The model uses the OECD's two standardised inflow series, pulled through the
OECD SDMX API on 6 December 2026:

| Dataflow | Coverage | Categories | Rows |
|---|---|---|---|
| `OECD.ELS.IMD,DSD_MIG_INT@DF_MIG_INT_PER,1.0` | 29 destinations, 2021–2025 | Work, family, humanitarian, free movement, accompanying family, other | 832 |
| `OECD.ELS.IMD,DSD_MIG_INT@DF_MIG_INT_TEMP,1.0` | 34 destinations, 2021–2024 | Students, seasonal, intra-corporate, trainees, working holiday, other | 816 |

The raw responses are in `data/migration/oecd/raw/`, the tidy extracts in
`data/migration/oecd/`, and `SOURCE.json` records the URLs, SHA-256 hashes and
row counts. The 2024 values are the baseline; where a country has no 2024
permanent series, the 2021–2024 mean is used. Five countries (Greece, Hungary,
Iceland, Latvia, Poland) have temporary but not permanent data, so their
permanent categories are zero and their results should be read as temporary-
route simulations only.

## Method

For each destination and year, the model holds the 2024 category mix and
applies the scenario lever:

```
work        = WO + shift·(FA + HU + AC) + conversion·STU(t−2) + boost·WO
family      = FA − shift·FA
humanitarian= HU − shift·HU
accompanying= AC − shift·AC
temporary   = (SEAS + INTRA + OTH)·(1 − cap) + STU + TRA + WHM
```

The student conversion adds a permanent work permit two years after the
student inflow; it does not reduce the student category, because each annual
cohort is a flow and the baseline student intake is held constant. The
temporary cap applies to seasonal, intra-corporate and other temporary work,
not to students, trainees or working-holiday permits. The sectoral scenario
raises work permits by 15% without changing the family or humanitarian routes.

The model is a flow model of permit categories, not a model of net migration.
The M1 required-migration series is used only as a scale comparison: a gross
permit inflow and a net migration requirement are different objects.

## Scenarios

| ID | Lever | Parameter |
|---|---|---|
| `s0_baseline` | Hold the 2024 mix and volume | — |
| `s1_skills_first` | Shift 20% of family, humanitarian and accompanying permits into work | `shift = 0.20` |
| `s2_student_pipeline` | Convert 25% of the student intake into work permits after two years | `conversion = 0.25`, lag 2 |
| `s3_temp_cap` | Cut seasonal, intra-corporate and other temporary work by 25% | `cap = 0.25` |
| `s4_sectoral` | Expand work permits by 15% | `boost = 0.15` |

## Results

![Baseline permit mix](figures/fig1_baseline_mix.png)

The 34 destinations issued 9.87 million permits in the 2024 baseline, of which
2.51 million (25.4%) were work permits. The United States is the largest single
destination (2.66 million permits, 27.0% work), followed by the United Kingdom
(0.92 million, 20.8%), Canada (0.92 million, 23.0%) and Australia (0.73
million, 41.3%). Germany's work share is only 13.3% because family and
humanitarian routes are large; Japan's is 49.8%, the highest in the sample.

| Scenario | Total permits, m | Work permits, m | Labour share, % | Work change vs baseline, % | Total change, % |
|---|---:|---:|---:|---:|---:|
| Baseline | 9.87 | 2.51 | 25.4 | — | — |
| Skills-first | 9.87 | 3.14 | 31.8 | +25.2 | 0.0 |
| Student pipeline | 10.34 | 2.97 | 28.8 | +18.5 | +4.7 |
| Temporary cap | 9.43 | 2.31 | 24.5 | −8.1 | −4.5 |
| Sectoral expansion | 10.02 | 2.65 | 26.5 | +5.6 | +1.4 |

![Work permits by scenario](figures/fig2_work_permits.png)

The skills-first lever is the most powerful on the work-permit count: it adds
0.63 million work permits a year without changing the total. The effect is
largest where the family and humanitarian share is high: Germany (+54.7%),
Belgium (+99.8%) and Switzerland (+277.7%) have small work bases, so a 20%
shift produces a large percentage change. In absolute terms the United States
(+0.24 million), Canada (+0.06 million), the United Kingdom (+0.06 million)
and Germany (+0.05 million) gain the most.

![Labour share](figures/fig3_labour_share.png)

The student pipeline is the only lever that raises both the work count and the
total: it adds 0.46 million work permits and 0.46 million permits overall by
2055, because the converted students were already in the temporary flow and
become permanent workers after the lag. The temporary cap reduces the work
count by 8.1% and the total by 4.5%; it falls hardest on Korea (−11.4%) and
Poland (−23.2%), where temporary work is a large share of the flow.

![Student pipeline](figures/fig4_student_pipeline.png)

**Comparison with M1.** The gross-permit totals are not net migration. The
United States issues 2.19 times the net migration M1 says it needs, Germany
1.03 times and Japan 0.57 times. The US and Germany therefore have room to
reallocate existing permits toward work without raising the total; Japan does
not, and would need to expand the total or accept a larger demographic gap.
This is the policy distinction the thesis needs: visa reform in high-volume
systems is mostly a mix problem, while in low-volume systems it is a volume
problem.

## What this implies for visa policy

1. **Skills-first is a mix lever, not a volume lever.** It raises the work
   share from 25.4% to 31.8% at constant total. That is enough to matter for
   shortage occupations, but it cannot close the M1 gap on its own.
2. **The student pipeline is the only lever that adds to both work and total
   flows.** It is also the slowest: the conversion happens two years after the
   student intake, so the policy has to be announced before the demographic
   pressure peaks.
3. **Temporary caps are a blunt instrument.** They cut the work count by 8.1%
   and hit Korea and Poland hardest, where temporary work is a large share of
   the flow. Caps should be sector-specific, not across the board.
4. **Sectoral expansion is the smallest lever in aggregate but the most
   targeted.** A 15% work-permit expansion adds 0.14 million work permits a
   year; paired with a shortage-occupation list, it can be aimed at care,
   construction and skilled trades.

## Limitations

- The model covers 34 OECD destinations, not the whole world; China and India
  are not destinations in these series.
- Permit categories are standardised by the OECD but national definitions
  still differ; a work permit in one country is not the same as in another.
- The baseline holds the 2024 volume and mix constant; it does not project
  demand, wages or approval rates.
- The student conversion assumes a constant student intake and a fixed two-year
  lag; it does not model study-to-work take-up rates by field.
- The M1 comparison is a scale check, not an identity: gross permits and net
  migration are different measures.
- Eight destinations (Estonia, Hungary, Iceland, Lithuania, Luxembourg, Latvia,
  Slovakia and Slovenia) are outside the 40-economy M1 set, so their
  `m1_required_persons` and `baseline_total_to_required` columns are blank;
  their permit scenarios are unaffected.

## Files

| File | Contents |
|---|---|
| `config.yaml` | Destinations, scenarios, paths |
| `download_m6_data.py` | Pulls and tidies the two OECD dataflows |
| `build_m6.py` | Builds all outputs and figures |
| `outputs/scenario_panel.csv` | 34 destinations × 31 years × 5 scenarios |
| `outputs/country_summary.csv` | Baseline mix, 2055 outcomes and M1 comparison |
| `outputs/oecd_summary.csv` | OECD aggregate by scenario-year |
| `figures/` | Four figures used above |
