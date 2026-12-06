# Publication pipeline: Substack, peer review and the research base

This document turns the evidence base into a publishing system. It covers three outputs that use the same data but have different standards:

1. **Substack** — 3–4 posts a week plus a Sunday curated list. Fast, chart-led, argument-led, 700–1,200 words.
2. **Peer-reviewed papers** — 1 submission per quarter, 2–4 papers under review at any time, 1–2 published a year. Slow, identification-led, 6,000–10,000 words.
3. **Research base** — the registry, models, papers, code and writing that make both reproducible.

The mistake to avoid is treating these as three separate jobs. A paper should generate four to six Substack posts. A model should generate ten to fifteen. A data release should generate one or two. The Sunday list should be assembled from the week's reading, not written from scratch.

## 1. The operating rule

**Research once, publish three times.**

| Research output | Peer-reviewed use | Substack use | Research-base use |
|---|---|---|---|
| New dataset or vintage | Data section, replication package | “What the new numbers say” post | Registry entry, raw vintage, changelog |
| New model result | Paper table or figure | “The model says” post | Model output, config, README |
| New literature | Literature review | “What the paper actually finds” post | Literature CSV and map |
| New policy event | Policy implication | “What this means” post | Evidence note, dated link |
| New country case | Case-study section | “The country story” post | Country page, data keys |

Every paper folder should contain a `blog_map.md` listing the posts that come from it. Every blog post should contain a `paper_link` field pointing to the working paper or paper folder. That is how the two outputs stay connected without duplicating work.

## 2. Weekly cadence

The cadence below assumes 3–4 posts a week plus the Sunday list. It is designed around batching, not daily improvisation.

| Day | Output | Time | What it is |
|---|---|---|---|
| Sunday | **Sunday curated list** | 2–3 hours | 5–7 links, 2–3 charts, one paper, one dataset, one sentence on why each matters |
| Monday | **The Chart** | 2–3 hours | One chart from the research base; 700–900 words; one claim |
| Tuesday | **The Model** | 2–3 hours | One model result or scenario; 800–1,000 words |
| Wednesday | **Paper day** | 4–6 hours | No post; work on the current paper |
| Thursday | **The Country** | 2–3 hours | One country case; 800–1,000 words |
| Friday | **The Policy** | 2–3 hours | Visa, training, industrial or energy policy; 700–900 words |
| Saturday | Buffer | 1–2 hours | Edit, schedule, fix charts, update the calendar |

That is four posts plus the Sunday list. If a week is heavy, drop Thursday and keep the Sunday list. The Sunday list is the anchor; it is the easiest to produce and the most useful for audience retention.

### Monthly rhythm

| Week | Extra task |
|---|---|
| Week 1 | Paper pipeline review: one paper moves to the next stage |
| Week 2 | Data update: refresh one registry source and write the changelog |
| Week 3 | Literature update: add or verify five papers |
| Week 4 | Repurpose: turn the month's best post into a paper section or a policy brief |

### Quarterly rhythm

| Quarter | Paper milestone | Substack milestone |
|---|---|---|
| Q1 | Paper 1 submitted | 40–50 posts; one series established |
| Q2 | Paper 2 submitted; Paper 1 revise and resubmit | 40–50 posts; one collaboration |
| Q3 | Paper 3 submitted; Paper 2 revise and resubmit | 40–50 posts; one data descriptor |
| Q4 | Paper 4 submitted; Paper 1 accepted or resubmitted | 40–50 posts; annual review |

Four submissions a year is aggressive but realistic if the papers are short, empirical and use existing data. The acceptance rate will be low; two to four papers under review at any time is the buffer.

## 3. The Substack product

### Post formats

| Format | Length | Chart | Purpose | Frequency |
|---|---:|---|---|---|
| The Chart | 700–900 | One | One data release or one comparison | Weekly |
| The Model | 800–1,000 | One or two | One scenario or model result | Weekly |
| The Country | 800–1,000 | One | One country case | Weekly |
| The Policy | 700–900 | One | One policy proposal or evaluation | Weekly |
| Sunday curated list | 600–900 | Two or three links | Curation, context and reading | Weekly |
| Deep dive | 1,500–2,500 | Three or four | One paper or one model in full | Monthly |
| Data note | 500–700 | One table | New vintage, revision or data correction | As needed |

### The Sunday curated list

The Sunday list should have a fixed structure:

1. **One opening paragraph** — what changed this week in AI, jobs, migration or energy.
2. **Five to seven links** — official data releases, papers, policy documents, good journalism.
3. **Two or three charts** — one from the research base, one from someone else, one surprising.
4. **One paper of the week** — a peer-reviewed paper with a two-sentence summary.
5. **One dataset of the week** — a registry key, what it measures and why it is useful.
6. **One line on next week** — what to watch.

The list should take 2–3 hours, not a day. It is curation, not original analysis. The original analysis belongs in the weekday posts.

### The series

Run six series in parallel, one per weekday slot. Each series should have a landing page on Substack and a tag in the repo.

| Series | Core question | Main data | Posts per year |
|---|---|---|---:|
| The Robot Map | Who adopts, produces, trades and patents robots? | Census, NBS, METI, Comtrade, WIPO | 40–60 |
| AI at the Firm Level | Who actually uses AI, and what changes? | BTOS, ONS, StatCan, OECD, Eurostat | 30–50 |
| The Electricity Bill of AI | What does AI infrastructure cost in energy? | EIA, Eurostat, UNSD, LBNL, IEA | 20–30 |
| MSME Watch | Why are small firms falling behind? | SUSB, BTOS, ONS, StatCan, SBS | 30–40 |
| China, India and the Rest | What does the global South actually do? | NBS, Comtrade, WIPO, WDI, ILOSTAT | 30–50 |
| The 30-Year Scenario | What happens to jobs, visas and training by 2056? | M1, M2, M3, M5, M6, M7, M8 | 30–50 |

### The post template

Every post should have:

- **Title** — a claim, not a topic.
- **Subtitle** — the number and the unit.
- **One chart** — with source, year and a one-line reading.
- **The argument** — three paragraphs: what happened, why it matters, what to do.
- **The caveat** — one paragraph on what the data cannot say.
- **The link** — paper, model output or registry key.
- **The ask** — one question for readers, not a generic “let me know.”

## 4. The peer-reviewed pipeline

### Google Scholar is an index, not a publisher

Google Scholar does not publish papers. It indexes papers that are already available on a journal site, a conference proceedings site, a preprint server or an institutional repository. To appear on Google Scholar, a paper needs:

- a stable URL or DOI,
- a title and abstract,
- a PDF or HTML full text,
- a publication or posting date,
- a venue or repository name.

The practical route in economics is:

**Working paper → SSRN or RePEc/IDEAS → conference or seminar → journal submission → acceptance → DOI → Google Scholar indexing.**

For a paper that is not yet accepted, post it as a working paper on SSRN and register it with RePEc. For code and data, use Zenodo to get a DOI. For the paper itself, use the journal's DOI after acceptance.

### The first five papers

| Paper | Working title | Data | Identification | Target journals | Timing |
|---|---|---|---|---|---|
| P0 | “A source register for AI, robots and energy: 529 datasets, 37 sources and the measurement gaps” | The repo itself | Data descriptor, not causal | *Scientific Data*, *Data & Policy*, *Journal of Open Research Software* | Submit first; 6–10 weeks to write |
| P1 | “Robots and the missing middle: plant-level adoption in US manufacturing” | Census 2022 robotics, ASM 2018–2021, SUSB, BLS/QCEW | Cross-section with pre-period; size gradient; state and industry fixed effects | *Small Business Economics*, *Research Policy*, *Industrial and Corporate Change* | Submit in Q1 |
| P2 | “Robot imports and manufacturing employment in emerging economies” | Comtrade HS 847950, ILOSTAT, WDI, LPI | Shift-share exposure; PPML gravity; 2021–2024 | *World Development*, *Journal of Development Economics*, *Economic Systems Research* | Submit in Q2 |
| P3 | “AI adoption and the training divide” | BTOS, ONS BICS, StatCan, M3 training need | Firm-size gradient; cross-country comparison; local labour-market exposure | *Labour Economics*, *Oxford Economic Papers*, *Industrial Relations* | Submit in Q3 |
| P4 | “The electricity cost of AI adoption” | EIA, Eurostat, LBNL, BTOS, IEA scenarios | Scenario model; US/EU bounded estimates | *Energy Economics*, *Energy Policy*, *Nature Energy* (stretch) | Submit in Q4 |

P0 is the fastest route to a first publication and a citation anchor. It also protects the research base: the register, the licence classifications and the measurement distinctions are the contribution. Do not wait for the causal papers to publish the data descriptor.

### Paper folder standard

Every paper gets a folder under `papers/`:

```
papers/P01_robot_missing_middle/
  README.md              question, data, identification, status, target journal
  paper.qmd              manuscript
  refs.bib               bibliography
  data/                  data keys and extracts (never raw restricted data)
  code/                  analysis code
  outputs/               figures and tables
  reviews/               submission history, referee reports, response letters
  blog_map.md            Substack posts derived from the paper
```

The `README.md` should be the single source of truth for status: `idea`, `data`, `analysis`, `draft`, `internal review`, `submitted`, `R&R`, `accepted`, `published`, `rejected`.

### Submission tracker

Keep a CSV at `papers/submissions.csv` with:

`paper_id, title, target_journal, submission_date, status, decision_date, doi, notes`

This prevents the common failure mode of forgetting which version went where.

### Authorship and integrity

- Use CRediT roles for co-authors.
- Keep the analysis code and data keys in the paper folder.
- Never submit the same paper to two journals.
- Check the journal's preprint policy before posting the accepted version.
- Put a data availability statement in every paper.
- Cite the registry and model outputs with version dates.
- Do not cite a Substack post as peer-reviewed evidence; use it for outreach, not as a substitute for the paper.

### Realistic acceptance expectations

| Stage | Typical time | What to expect |
|---|---|---|
| Working paper | 1–2 weeks | SSRN/RePEc posting |
| First submission | 3–6 months to first decision | 30–50% desk reject at top journals |
| Revise and resubmit | 6–12 months | One or two rounds |
| Acceptance | 12–24 months from first submission | Normal in economics |
| Google Scholar indexing | Days to weeks after posting | SSRN/RePEc accelerate it |

Two to four papers under review is the minimum buffer for one publication a year. One paper under review is a bottleneck, not a pipeline.

## 5. The research base

### Repository structure

```
registry/sources/          one YAML per publisher
data/<domain>/             raw vintages and processed files
models/                    M1–M8
papers/                    one folder per paper
blog/                      editorial calendar, drafts, published posts
docs/research_register/    topics, datasets, literature, models, this plan
docs/evidence/             dated evidence notes
docs/synthesis/            cross-model scenarios
```

### Paper and blog linkage

Each paper has a `blog_map.md`:

| Post title | Format | Data key | Chart | Status |
|---|---|---|---|---|
| “The robot gap is a size gap” | The Chart | census/robotics_2022 | Adoption by plant size | Draft |
| “Why small firms do not automate” | The Model | census/robotics_2022; SUSB | Adoption vs employment share | Idea |

Each blog post has front matter:

```yaml
title:
series:
date:
data_keys:
paper_id:
chart:
status: idea | draft | edited | scheduled | published
```

### Citation and preservation

- Add `CITATION.cff` to the repo so GitHub shows a “Cite this repository” button.
- Use Zenodo to archive each paper's replication package and get a DOI.
- Keep a `papers/README.md` with the citation format for the register and models.
- Use version dates in every citation: “Labour-Market-Policy register, version 2026-12-06.”

## 6. The first 30 days

| Day | Task |
|---|---|
| 1 | Create ORCID, Google Scholar profile, SSRN author page and RePEc author registration |
| 2 | Create `papers/` and `blog/` folders; add `CITATION.cff` |
| 3 | Write P0 outline: data descriptor, 4,000–6,000 words |
| 4 | Build the first 8-week Substack calendar |
| 5 | Publish the first Sunday curated list |
| 6 | Draft P1 introduction and data section |
| 7 | Publish the first weekday post: “The robot gap is a size gap” |
| 8–14 | P1 analysis; three posts from the robot map |
| 15–21 | P0 draft; three posts from AI adoption |
| 22–28 | P0 internal review; Sunday list; P1 figures |
| 29–30 | Submit P0 to SSRN; submit P0 to the target journal |

## 7. Metrics that matter

Track monthly, not daily:

| Metric | Target |
|---|---|
| Substack posts | 14–17 per month |
| Sunday lists | 4–5 per month |
| Papers submitted | 1 per quarter |
| Papers under review | 2–4 |
| Papers accepted | 1–2 per year |
| Data updates | 1 per month |
| Literature additions | 5 per month |
| Replication packages with DOI | 1 per paper |

Do not track page views as the main metric. Track **subscribers who open**, **replies**, **citations**, **paper downloads** and **invitations**. Those are the signals that the research base is working.

## 8. The one-sentence version

Publish the chart on Substack, publish the identification strategy in the paper, and keep both in the same repository so the blog feeds the paper and the paper feeds the blog.
