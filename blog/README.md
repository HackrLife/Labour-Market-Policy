# Blog and Substack

The blog is the fast output; the papers are the slow output. Both use the same registry keys and model outputs.

## Weekly rhythm

| Day | Format | Length | Output |
|---|---|---:|---|
| Sunday | Sunday curated list | 600–900 | 5–7 links, 2–3 charts, one paper, one dataset |
| Monday | The Chart | 700–900 | One chart, one claim |
| Tuesday | The Model | 800–1,000 | One scenario or model result |
| Thursday | The Country | 800–1,000 | One country case |
| Friday | The Policy | 700–900 | One policy proposal or evaluation |
| Saturday | Buffer | — | Edit, schedule, update calendar |

## Series

| Series | Core question | Main data |
|---|---|---|
| The Robot Map | Who adopts, produces, trades and patents robots? | Census, NBS, METI, Comtrade, WIPO |
| AI at the Firm Level | Who actually uses AI, and what changes? | BTOS, ONS, StatCan, OECD, Eurostat |
| The Electricity Bill of AI | What does AI infrastructure cost in energy? | EIA, Eurostat, UNSD, LBNL, IEA |
| MSME Watch | Why are small firms falling behind? | SUSB, BTOS, ONS, StatCan, SBS |
| China, India and the Rest | What does the global South actually do? | NBS, Comtrade, WIPO, WDI, ILOSTAT |
| The 30-Year Scenario | What happens to jobs, visas and training by 2056? | M1, M2, M3, M5, M6, M7, M8 |

## Post template

```markdown
---
title:
series:
date:
data_keys:
paper_id:
chart:
status: idea | draft | edited | scheduled | published
---

**The number:** one sentence with the figure and unit.

**What happened:** three paragraphs.

**Why it matters:** three paragraphs.

**What the data cannot say:** one paragraph.

**What to do:** one paragraph.

**Read next:** paper, model output or registry key.
```

## Calendar

`blog/calendar.csv` is the rolling 8-week plan. Keep one row per post. Move rows to `published` only when the URL exists.

## Rule

One chart, one argument, one caveat. If a post needs three charts, it is a deep dive or a paper section, not a weekday post.
