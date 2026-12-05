# Orchestration: Stages, Pipeline and Hand-offs

Read by `codie-orchestrator` (agent and entry skill). Subagents read it only for the hand-off rules.

## The pipeline (dependency order)

```
DEAL_BOX → BUSINESS_SCREEN → DEAL_SOURCING → OWNER_OUTREACH        (Stage 1: search)
        → VALUATION → CONTRARIAN_CHECK                              (Stage 2: evaluate)
        → DEAL_STRUCTURE → NEGOTIATION → LOI                        (Stage 3: deal)
        → DUE_DILIGENCE  (→ back to VALUATION / DEAL_STRUCTURE if findings change the numbers)  (Stage 4: diligence)
        → FIRST_100_DAYS ∥ OPERATOR_HIRING                          (Stage 5: operate)
```

Each arrow is a hand-off of a written file in `<workspace_root>/output/`. `FIRST_100_DAYS` and `OPERATOR_HIRING` do not depend on each other and may run in parallel. `CONTRARIAN_CHECK` may also run at any point the buyer is excited about a deal.

## Subagents

| Subagent | Skills it loads | Writes |
|---|---|---|
| `sub-search` | cs-deal-box, cs-business-screen, cs-deal-sourcing, cs-owner-outreach | DEAL_BOX.md, BUSINESS_SCREEN.md, DEAL_SOURCING.md, OWNER_OUTREACH.md |
| `sub-evaluate` | cs-valuation, cs-contrarian-check | VALUATION.md, CONTRARIAN_CHECK.md |
| `sub-deal` | cs-deal-structure, cs-negotiation, cs-loi | DEAL_STRUCTURE.md, NEGOTIATION.md, LOI.md |
| `sub-diligence` | cs-due-diligence | DUE_DILIGENCE.md |
| `sub-operate` | cs-first-100-days, cs-operator-hiring | FIRST_100_DAYS.md, OPERATOR_HIRING.md |

## Stage detection

Ask one question at a time until the stage is clear. Typical signals:

| Stage | The buyer says… | Run |
|---|---|---|
| **A. Searching** | "I want to buy a business", "what should I buy", "how do I find deals" | sub-search (all four) → stop. Offer sub-evaluate once a target appears. |
| **B. Have a target** | a listing, a CIM, a P&L, "the owner wants $X" | sub-evaluate → sub-deal. Run sub-search's cs-deal-box first only if no deal box exists. |
| **C. Under LOI** | "we signed an LOI", "we're in diligence", "lender asked for…" | sub-diligence → if red flags change the numbers, re-run cs-valuation and cs-deal-structure and update NEGOTIATION.md. |
| **D. Post-close** | "I just bought…", "closing next month", "how do I take over" | sub-operate (both skills). |
| **E. One precise task** | "value this", "write a letter to an owner", "red-flag this P&L" | Load only that one skill. No subagents, no DEAL_SUMMARY.md unless asked. |

Small question = small workflow. Never run a stage the buyer does not need.

## Brief for a subagent

Pass a structured brief; subagents have no memory of the conversation.

```
plugin_root: <absolute path>
workspace_root: <absolute path>
stage: A|B|C|D
skills_to_load: [<plugin_root>/skills/<name>/SKILL.md, ...]
facts: (each with its label: supplied / seller-stated / verified / unknown)
  buyer: capital available, experience, time, location, risk limits
  target: name or alias, industry, location, age, revenue, SDE, add-backs, asking price, staff, lease, reason for sale
decisions_so_far: (buyer-approved items only)
inputs: [paths in output/ or input/ the subagent may read]
write_set: [output/<FILE>.md, ...]
```

## What a subagent returns

Files written (paths), the three most important findings, proposals for the buyer to decide, every unknown that blocks a decision, and red flags.

## DEAL_SUMMARY.md (written by the orchestrator only)

After the needed stages finish, write `<workspace_root>/output/DEAL_SUMMARY.md` with these level-two sections:

1. `## Where You Are` — stage and one-paragraph status of the deal.
2. `## Key Numbers` — table of each number with its label (`supplied`, `seller-stated`, `verified`, `inferred`, `unknown`).
3. `## Decisions` — what the buyer approved, and what is still only proposed.
4. `## Red Flags & Open Questions` — with who can answer each.
5. `## Next 3 Actions` — exactly three, numbered 1–3, in priority order.
6. `## Do Today` — the single best thing to do today.
7. `## Files` — the outputs written this run.

End with the not-advice note from `<plugin_root>/references/evidence-and-advice.md`.
