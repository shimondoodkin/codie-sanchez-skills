# codie-sanchez-skills

An unofficial Claude Code / Codex skill library for **buying "boring", cash-flowing small businesses**: deciding what to buy, finding owners, valuing the business, structuring and negotiating the deal, diligence and the first 100 days.

It is inspired by the publicly available teaching of Codie Sanchez (interviews, podcasts, articles, and public summaries of her book *Main Street Millionaire*). The methods are paraphrased in our own words; no book text is reproduced.

> **Unofficial.** This project is not written, reviewed, endorsed or sponsored by Codie Sanchez, Contrarian Thinking or any related company, and it does not use their branding. The skills never speak as her.
>
> **Not financial or legal advice.** The skills produce educational drafts. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

## Why a pipeline

"Help me buy a business" is too big for one prompt. Buying a small business has a dependency order: you can't value a business you haven't screened, structure a deal you haven't valued, or negotiate a structure that doesn't exist. Each step is a skill that writes a file the next step reads:

```
DEAL_BOX → BUSINESS_SCREEN → DEAL_SOURCING → OWNER_OUTREACH      (search)
        → VALUATION → CONTRARIAN_CHECK                            (evaluate)
        → DEAL_STRUCTURE → NEGOTIATION → LOI                      (deal)
        → DUE_DILIGENCE (→ loops back to valuation if numbers change)  (diligence)
        → FIRST_100_DAYS ∥ OPERATOR_HIRING                        (operate)
```

The orchestrator interviews you one question at a time, works out where you are (searching, have a target, under LOI, post-close, or one quick task) and runs only the stages you need.

## Skills

| Skill | Stage | What it does | Output |
|---|---|---|---|
| `codie-orchestrator` | Entry | One-chat guide: interviews, detects the stage, runs the needed stages, writes the summary | `DEAL_SUMMARY.md` |
| `cs-deal-box` | Search | Your written buying criteria: capital, role, size, geography, deal-breakers, five-minute checklist | `DEAL_BOX.md` |
| `cs-business-screen` | Search | Scores industries or a listing on durability, recurring revenue, margins, owner dependence; avoid-list hits | `BUSINESS_SCREEN.md` |
| `cs-deal-sourcing` | Search | Channel plan (public declaration, your own P&L, referrals, public records, brokers) and pipeline tracker | `DEAL_SOURCING.md` |
| `cs-owner-outreach` | Search | Letters, emails, call scripts and follow-up in your voice; seller-motivation map; first-call questions | `OWNER_OUTREACH.md` |
| `cs-valuation` | Evaluate | SDE recast, add-back review, multiple logic, value range, debt-service check | `VALUATION.md` |
| `cs-contrarian-check` | Evaluate | Consensus vs contrarian view, must-be-true list, pre-mortem, buying-a-job test, risk of ruin | `CONTRARIAN_CHECK.md` |
| `cs-deal-structure` | Deal | SBA-backed loan, seller note, earn-out and equity options compared on cash, coverage and risk | `DEAL_STRUCTURE.md` |
| `cs-negotiation` | Deal | Seller priorities, walk-away, tradeables, concession plan, talk tracks, post-diligence re-trade | `NEGOTIATION.md` |
| `cs-loi` | Deal | Letter-of-intent term outline for attorney review; binding vs non-binding terms | `LOI.md` |
| `cs-due-diligence` | Diligence | Request list, three-way revenue reconciliation, legal/ops/people checks, red-flag log | `DUE_DILIGENCE.md` |
| `cs-first-100-days` | Operate | Day-0 checklist, learn → stabilize → improve plan, staged seller handover, weekly numbers | `FIRST_100_DAYS.md` |
| `cs-operator-hiring` | Operate | Affordability check, role scorecard, pay design, sourcing, interviews, 30/60/90 ramp | `OPERATOR_HIRING.md` |

Every method skill starts with the same **Evidence & Authority Preflight**: unknown numbers stay unknown, seller claims stay `seller-stated` until documents confirm them, the buyer makes every decision, outputs are drafts (nothing is "sent" or "signed"), and valuation/financing/legal outputs end with the not-advice note.

## Agents

| Agent | Role | Skills loaded | Writes |
|---|---|---|---|
| `codie-orchestrator` | Entry point; interviews and routes | (all, on demand) | `DEAL_SUMMARY.md` |
| `sub-search` | Search stage | cs-deal-box, cs-business-screen, cs-deal-sourcing, cs-owner-outreach | `DEAL_BOX.md`, `BUSINESS_SCREEN.md`, `DEAL_SOURCING.md`, `OWNER_OUTREACH.md` |
| `sub-evaluate` | Evaluate stage | cs-valuation, cs-contrarian-check | `VALUATION.md`, `CONTRARIAN_CHECK.md` |
| `sub-deal` | Deal stage | cs-deal-structure, cs-negotiation, cs-loi | `DEAL_STRUCTURE.md`, `NEGOTIATION.md`, `LOI.md` |
| `sub-diligence` | Diligence stage | cs-due-diligence | `DUE_DILIGENCE.md` |
| `sub-operate` | Operate stage | cs-first-100-days, cs-operator-hiring | `FIRST_100_DAYS.md`, `OPERATOR_HIRING.md` |

Subagents are internal: only the orchestrator calls them, and they never interview you.

## Install

**As a plugin (Claude Code):** add this folder (or its Git URL, once published) as a plugin marketplace and install `codie-sanchez-skills`. The manifests are in `.claude-plugin/`. Codex uses `.codex-plugin/plugin.json`.

**By copying:** copy the content folders into a `.claude/` directory. The shared `references/` folder must sit beside `skills/`.

```bash
# this project only
cp -r skills/ agents/ references/ .claude/
# all projects
cp -r skills/ agents/ references/ ~/.claude/
```

Restart Claude Code after installing.

## Use

- Full guide: "I want to buy a small business" → `codie-orchestrator`.
- One task: "Value this pool-route business: …" → `cs-valuation` runs alone.
- Put listings, P&Ls and notes in `input/`; drafts are written to `output/` (both ignored by git).

## Layout

```
skills/<name>/SKILL.md     one method per skill
agents/                    orchestrator + 5 stage subagents
references/                key-points.md (the method, with sources), evidence-and-advice.md, orchestration.md
evals/fictional-deal/      a fictional deal scenario with grading criteria
tests/                     structure test (frontmatter, README listing, preflight, manifests)
input/  output/            your files / generated drafts
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Credits and attribution

- Method structure (one framework = one skill, stage subagents, orchestrator, evidence preflight) follows the pattern of [hormozi-skills](https://github.com/alexsmedile/hormozi-skills) by Alessandro Smedile and the simpliolabs fork.
- Ideas are paraphrased from public material by and about Codie Sanchez; see the source list in [`references/key-points.md`](references/key-points.md). Read her book *Main Street Millionaire* for her own words.
- Points marked **[general practice]** in the key-points reference are standard small-business acquisition practice, not attributed to her.

## License

MIT — see [LICENSE](LICENSE). The license covers this repository's own text and code; it grants no rights in any third party's names, trademarks or works.
