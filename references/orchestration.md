# Orchestration: Owner Score, Routes, Pipeline and Hand-offs

Read by `codie-orchestrator` (agent and entry skill). Subagents read only the brief and return rules.

## The twelve P's and their order

| Phase | Book order | Skill | Output |
|---|---|---|---|
| Diagnose | intro | cs-owner-score | OWNER_SCORE.md |
| Review (loop) | all | cs-review | REVIEW.md, DATA_REQUEST.md, ledger/ |
| Orient | 1 Pricing | cs-pricing | PRICING.md |
| Orient | 2 Persona | cs-persona | PERSONA.md |
| Orient | 3 Problem | cs-problem | PROBLEM.md |
| Orient | 4 Product | cs-product | PRODUCT.md |
| Work | 5 Profit | cs-profit | PROFIT.md |
| Work | 6 Pitch | cs-pitch | PITCH.md |
| Work | 7 People | cs-people | PEOPLE.md |
| Work | 8 Promote | cs-promote | PROMOTE.md |
| Work | 9 Process | cs-process | PROCESS.md |
| Net | 10 Predicament | cs-predicament | PREDICAMENT.md |
| Net | 11 Path | cs-path | PATH.md |
| Net | 12 Protect | cs-protect | PROTECT.md |

### Dependency order (what must exist before a step can be done well)

```
OWNER_SCORE
  → PERSONA → PROBLEM → PRODUCT → PRICING                 (Orient; sub-orient)
  → PROFIT → PITCH                                        (money;   sub-money)
  → PEOPLE → PROMOTE → PROCESS                            (machine; sub-machine)
  → PREDICAMENT → PATH → PROTECT                          (Net;     sub-net)
```

The book presents Pricing first, but its pricing method needs the buyer (Persona), the cost of the pain (Problem) and the offer (Product), so the pipeline runs Pricing last within Orient. A standalone pricing request still runs cs-pricing alone. Inside Work, Promote reuses Pitch's proof; Process needs People (a named owner for each workflow). Predicament maps gaps back to Profit, Pitch, People, Promote and Process.

## Subagents

| Subagent | Skills it loads | Writes |
|---|---|---|
| `sub-orient` | cs-persona, cs-problem, cs-product, cs-pricing | PERSONA.md, PROBLEM.md, PRODUCT.md, PRICING.md |
| `sub-money` | cs-profit, cs-pitch | PROFIT.md, PITCH.md |
| `sub-machine` | cs-people, cs-promote, cs-process | PEOPLE.md, PROMOTE.md, PROCESS.md |
| `sub-net` | cs-predicament, cs-path, cs-protect | PREDICAMENT.md, PATH.md, PROTECT.md |

`cs-owner-score` and `cs-review` are run by the orchestrator itself in the conversation: the score is an interview, and the review owns the ledger that every cycle reads and updates.

## Routes ("small question = small workflow")

| Route | The owner says… | Run |
|---|---|---|
| **Focused** | names one P: "my prices are too low", "we need a sales system", "help me hire a GM", "should I sell?" | Load only that skill. No subagents, no OWNER_PLAN.md unless asked. |
| **Checkup** (default when unsure) | "I'm stuck", "I'm working all the time", "where do I start?" | cs-owner-score in chat → pick the two weakest P's → run them (Orient rule below) → OWNER_PLAN.md. |
| **Rescore** | "it's been 90 days", "rescore me", an existing `output/OWNER_SCORE.md` | cs-owner-score again, compare with the previous score, pick the next two → OWNER_PLAN.md. |
| **Review** (cyclic) | "run the weekly / monthly review", "check our numbers", "what data do you need", a scheduled run | cs-review with scope `due` (or the P's named, or `all`). Writes REVIEW.md, DATA_REQUEST.md and the ledger. Run a P skill only if the owner asks after seeing the results. |
| **Full build** | explicitly asks for all twelve | All four subagents in dependency order → OWNER_PLAN.md. Warn that the book advises two at a time. |

**Orient rule.** If either of the two weakest P's is an Orient P, run the Orient skills in dependency order up to and including it (earlier Orient outputs it needs), then the other weak P. If both are in Work or Net, run just those two (plus any skill whose output they read, only if it is missing).

## The ledger (memory between cycles)

`<workspace_root>/output/ledger/` is owned by `cs-review`:

- `CHECKS.md` — the last and previous result and key value of every check, so trends and due dates work.
- `WATCHLIST.md` — open fails and watches, missing data with cycle counters, commitments and handoffs with due dates, owner-approved threshold overrides, items marked `not tracked`, next review dates.
- `METRICS.md` — every value used, by date and data ID, for trends.
- `REVIEW_LOG.md` — one entry per review.

A Checkup or Rescore reads the ledger and the latest REVIEW.md if they exist, so scoring uses numbers instead of memory. After a Checkup, the commitments in OWNER_PLAN.md are what the next review checks.

## Brief for a subagent

Subagents have no memory of the conversation. Pass:

```
plugin_root: <absolute path>
workspace_root: <absolute path>
route: focused | checkup | rescore | full
skills_to_run: [<plugin_root>/skills/<name>/SKILL.md, ...]   # only the ones needed
facts: (each labeled supplied / customer-words / unknown)
  business: what it sells, revenue band, team size, owner's role and hours
  numbers: prices, costs, margins, cash, collections, close rate, channels ...
  owner_score: path to output/OWNER_SCORE.md if it exists
decisions_so_far: owner-approved items only
inputs: [paths in output/ or input/ the subagent may read]
write_set: [output/<FILE>.md, ...]
```

## What a subagent returns

Files written (paths), the three most important findings, proposals for the owner to decide, the signed-commitment items the owner must fill in, team handoffs, and every unknown that blocks a decision.

## OWNER_PLAN.md (written by the orchestrator only)

Level-two sections, in order:

1. `## Owner Score` — total, band, archetype, per-P table (from OWNER_SCORE.md; "not scored" for a focused run).
2. `## The Two P's This Quarter` — which two and why.
3. `## 90-Day Plan` — week-by-week or month-by-month actions drawn from those skills' outputs.
4. `## Commitments to Sign` — the owner's take-action items with blanks for dates, marked `proposed` until the owner approves.
5. `## Team Handoffs` — role, directive, deliverable, deadline (owner approves).
6. `## Open Questions` — with who can answer each.
7. `## Next 3 Actions` — exactly three, numbered 1–3.
8. `## Do Today` — the single best thing to do today.
9. `## Rescore Date` — 90 days out.
10. `## Files` — outputs written this run.

End with the not-advice note when the plan touches pay, cash, employment, contracts or a sale.
