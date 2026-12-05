# codie-sanchez-skills

An unofficial Claude Code / Codex skill library for **building a business that runs without its owner**, based on the twelve P's in Codie Sanchez's book *Own or Be Owned: Build a Business So Good It Doesn't Need You* (2026).

Each chapter's method is a skill: you score the business on the twelve P's, pick the two weakest, fix them for 90 days with concrete worksheets and team handoffs, then rescore.

> **Unofficial.** This project is not written, reviewed, endorsed or sponsored by Codie Sanchez or her companies, and it uses none of their branding. The methods are paraphrased in our own words; no book text is reproduced. Buy and read the book for the author's own words, stories and full worksheets.
>
> **Not financial, legal or tax advice.** The skills produce educational drafts. Check pay, cash, contracts, employment and tax decisions with a qualified accountant, attorney or adviser.

## How it works

The book groups twelve P's into three phases:

| Phase | P's | Question it answers |
|---|---|---|
| **Orient** | Pricing, Persona, Problem, Product | Is the business pointed at the money? |
| **Work** | Profit, Pitch, People, Promote, Process | Does the machine run without you? |
| **Net** | Predicament, Path, Protect | Do you keep what you built — and your life? |

Its operating loop: **score → fix the two weakest P's for 90 days → rescore.** If a weak P is in Orient, fix the foundation first.

The pipeline runs in dependency order, each step writing a file the next one reads:

```
OWNER_SCORE
  → PERSONA → PROBLEM → PRODUCT → PRICING        (Orient)
  → PROFIT → PITCH → PEOPLE → PROMOTE → PROCESS  (Work)
  → PREDICAMENT → PATH → PROTECT                 (Net)
```

(The book puts Pricing first; the pipeline runs it after Persona, Problem and Product because its method needs the buyer, the cost of the pain and the offer.)

The orchestrator interviews you one question at a time and runs only what you need: one skill for a focused question, or a checkup that scores you and works your two weakest P's.

## Skills

| Skill | Phase | What it does | Output |
|---|---|---|---|
| `codie-orchestrator` | Entry | One-chat guide: route, score, run the two weakest P's, write the 90-day plan | `OWNER_PLAN.md` |
| `cs-review` | Loop | Checklist review of one P, several or all: pass / fail / watch / unknown per check, missing-data report and requests, ledger that remembers open issues between cycles | `REVIEW.md` |
| `cs-owner-score` | Diagnose | Scores the twelve P's (proxy rubric from the book's self-checks), band, archetype, two weakest P's, rescore | `OWNER_SCORE.md` |
| `cs-persona` | Orient | Red flags, 10x customer (four fits), wallet share, premium drivers, release scripts | `PERSONA.md` |
| `cs-problem` | Orient | Five dead ends, 30-day test, oxygen vs dessert, receipts, cost of delay, oxygen statement | `PROBLEM.md` |
| `cs-product` | Orient | One-sentence offer, kill your zombies, time to relief, cut features, NERF, magic moments | `PRODUCT.md` |
| `cs-pricing` | Orient | Seven pricing sins, value split, 4:1:1, compared-to-what, ten pricing calls, two-option proposal | `PRICING.md` |
| `cs-profit` | Work | Seven cash leaks, working capital, owner pay, cash flow ratio, 13-week cash flow, two oars, dashboard | `PROFIT.md` |
| `cs-pitch` | Work | Ceiling math, trust upstream, proof vault, pitch playbook, anti-sales playbook, APPLE, 90-day sales build | `PITCH.md` |
| `cs-people` | Work | Ballhog check, mission/creed/values, hiring matrix (18/25, no 3s), lineholder, pipeline, keeper test | `PEOPLE.md` |
| `cs-promote` | Work | Ad trap, owned demand %, document-don't-create, capture bridges, channel ladder, owner-vs-algorithm | `PROMOTE.md` |
| `cs-process` | Work | Bottleneck masks, standards install (video, checklist), standards with teeth, three-speed rhythm | `PROCESS.md` |
| `cs-predicament` | Net | Dependency audit, real ROI, delegation kill box, absence tests, bottleneck hunter loop, number two | `PREDICAMENT.md` |
| `cs-path` | Net | Says vs does, lifestyle / scale / sell, cost of the path, sell readiness, keep / pause / kill | `PATH.md` |
| `cs-protect` | Net | Lifer check, annual audit, calendar-first non-negotiables, wealth basics, life alignment score | `PROTECT.md` |

Every method skill starts with the same **Evidence & Authority Preflight**: unknown numbers stay unknown; customer words are real or placeholders (never invented testimonials); book benchmarks are labeled as such; the owner makes every decision; outputs are drafts (nothing is "sent"); pay, cash, employment, contract and sale outputs end with the not-advice note. Each skill ends with the book's pattern of a **signed commitment** and a **team handoff** (role, deliverable, owner approves, deadline).

## Agents

| Agent | Role | Skills loaded | Writes |
|---|---|---|---|
| `codie-orchestrator` | Entry point; interviews, scores, reviews, routes | cs-owner-score and cs-review (itself), others via subagents | `OWNER_SCORE.md`, `REVIEW.md`, `OWNER_PLAN.md`, `ledger/` |
| `sub-orient` | Orient | cs-persona, cs-problem, cs-product, cs-pricing | `PERSONA.md`, `PROBLEM.md`, `PRODUCT.md`, `PRICING.md` |
| `sub-money` | Work: cash and sales | cs-profit, cs-pitch | `PROFIT.md`, `PITCH.md` |
| `sub-machine` | Work: team, demand, systems | cs-people, cs-promote, cs-process | `PEOPLE.md`, `PROMOTE.md`, `PROCESS.md` |
| `sub-net` | Net | cs-predicament, cs-path, cs-protect | `PREDICAMENT.md`, `PATH.md`, `PROTECT.md` |

Subagents are internal: only the orchestrator calls them, they run only the skills named in their brief, and they never interview you.

## Recurring review (checklist + data + memory)

`cs-review` turns the twelve P's into a checklist that runs on numbers. `references/checklist.md` defines 42 data items (who usually has each, and how often it should be refreshed: weekly, monthly or quarterly) and 41 checks, each with a pass rule, the data it needs and a cadence.

Each run:

1. **Scope** — one P ("review profit"), several ("pricing and pitch"), `all`, or `due` (only checks whose cadence has come round; the default for scheduled runs).
2. **Data** — reads `input/DATA.md` (created from a template on the first run; fill what you have, write `not tracked` to stop being asked), other files in `input/`, and recent outputs.
3. **Checks** — each one is **pass**, **fail**, **watch** (near the threshold or getting worse), **baseline** (first reading of a trend, judged next time) or **unknown** (data missing, stale or partial). Missing data never becomes a pass or a fail.
4. **Missing data** — `output/DATA_REQUEST.md` lists what's missing or stale, which checks it blocks, who usually has it, and draft requests per person. Items missing two runs in a row are escalated.
5. **Memory** — `output/ledger/` keeps the last result of every check, a watchlist (open fails, missing-data counters, commitments and handoffs with due dates, your threshold overrides, next review dates), a metrics history for trends, and a review log. The next run starts from it, so it asks again for what's still missing and checks what was promised.
6. **Next step** — at most two P's to work on, with the skill to run.

To run it on a cycle, ask for "the weekly review" each Monday, or schedule a headless run, e.g. `claude -p "run cs-review with scope due"` from the project folder in your task scheduler.

## Install

**As a plugin (Claude Code):** add the marketplace and install the plugin:

```
/plugin marketplace add shimondoodkin/codie-sanchez-skills
/plugin install codie-sanchez-skills@codie-sanchez-skills
```

 Manifests: `.claude-plugin/` (Claude Code), `.codex-plugin/` (Codex).

**By copying:** copy the content folders into a `.claude/` directory; `references/` must sit beside `skills/`.

```bash
# this project only
cp -r skills/ agents/ references/ .claude/
# all projects
cp -r skills/ agents/ references/ ~/.claude/
```

Restart Claude Code after installing.

## Use

- Checkup: "My business can't run without me — where do I start?" → `codie-orchestrator` scores you and works your two weakest P's.
- Focused: "My prices are too low" → `cs-pricing` runs alone. "Help me hire a GM" → `cs-people`.
- Every 90 days: "Rescore me" → compares with your last `OWNER_SCORE.md`.
- Every week: "Run the weekly review" → `cs-review` checks what's due, lists missing data and updates the ledger.
- Put P&Ls, customer emails, call notes and team lists in `input/`; drafts go to `output/` (both ignored by git).

## Layout

```
skills/<name>/SKILL.md     one P per skill, cs-owner-score (+ rubric), cs-review (+ data-sheet template)
agents/                    orchestrator + 4 phase subagents
references/                key-points.md (the method in our words), checklist.md (data catalog + checks), evidence-and-advice.md, orchestration.md
evals/fictional-owner/     a fictional business scenario with grading criteria
tests/                     structure test (frontmatter, README listing, preflight, ownership, checklist integrity, manifests)
input/  output/            your files / generated drafts
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Credits and attribution

- Method source: Codie Sanchez, *Own or Be Owned: Build a Business So Good It Doesn't Need You* (2026). Framework names (the twelve P's, Owner Score bands, archetypes, 4:1:1, NERF, APPLE, the hiring matrix and others) are the book's; all explanations are paraphrased. The book's official Owner Score quiz is not reproduced; `cs-owner-score` uses a proxy rubric built from the chapters' self-checks.
- Library pattern (one framework = one skill, phase subagents, orchestrator, evidence preflight) follows [hormozi-skills](https://github.com/alexsmedile/hormozi-skills) by Alessandro Smedile and the simpliolabs fork.

## License

MIT — see [LICENSE](LICENSE). The license covers this repository's own text and code; it grants no rights in the book or in any third party's names, trademarks or works.
