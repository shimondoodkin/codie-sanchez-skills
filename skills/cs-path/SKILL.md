---
name: cs-path
description: Choose one path for the business — lifestyle, scale or sell — by comparing what the owner says they want with what their last 12 months of calendar and spending show, naming the cost of the choice, and sorting every initiative into keep, pause or kill. Use when someone says "should I sell my business", "should I grow or keep it small", "I want freedom and growth", "exit planning", "what is my business for", or "set our priorities for the year". Applies the three paths, the seven D's and the three sell questions — outputs PATH.md.
---

# Skill: Path — Lifestyle, Scale or Exit (Net)

## Evidence & Authority Preflight

Applies to every task, including a single standalone request.

- **Unknown stays unknown.** Any price, cost, margin, customer value, cash figure, close rate, salary or metric nobody supplied is `unknown` — not zero, not a silent estimate. Example math with made-up numbers is labeled `illustrative` and kept apart from the owner's numbers.
- **Label the source.** `supplied` (owner), `customer-words` (copied from a real customer message the owner gave you), `book benchmark` (a rule of thumb from the book, not a fact about this market), `inferred` (show the math), `synthetic` (invented example).
- **Real customer words or a placeholder.** Never invent customer quotes, testimonials, reviews or results; leave `[customer's words from a real call]` and add collecting them to the actions.
- **The owner decides.** Prices, discounts, releasing customers, hiring, firing, pay, vendor terms, killing products or channels, the path and anything sent to anyone. Mark items `proposed` or `owner-approved`.
- **Drafts only.** Never say a script, email, proposal, post or offer was sent, posted, called, signed, hired or fired.
- **Not advice.** Pay, cash, tax, contract, employment, guarantee or sale content ends with the not-advice note (check with a qualified accountant, attorney or adviser). Employment and consumer rules vary: say "check local rules".
- **Unofficial.** Never speak as Codie Sanchez, claim her endorsement, reproduce passages of her book or steer the owner to her paid programmes.
- **Requested quantity.** Return exactly the number of items asked for.

Full rules: `<plugin_root>/references/evidence-and-advice.md`. The method in brief: `<plugin_root>/references/key-points.md`. `<plugin_root>` is the plugin directory two levels above this skill's base path (the skill lives at `<plugin_root>/skills/<name>/`). Load packaged files by that absolute path, never relative to the working directory.

## Purpose

Lifestyle, scale and sell are different games with different rules and metrics. Owners stall by playing all three at once. Pick one, accept its cost, and let it run long enough to compound.

## When to Use

- The owner is torn between growing, keeping it comfortable and selling.
- Priorities conflict; initiatives pile up.
- Thinking about a sale (do Predicament first; owner dependence drives value).

## Inputs

- What the owner says they want; how they actually spent time and money over 12 months (supplied or `unknown`).
- `output/PREDICAMENT.md`, `output/PROFIT.md` if present.

## Core Outcome

- An intent-vs-behaviour mismatch check.
- The three paths compared for this owner, with one chosen by the owner.
- The cost of the chosen path and a five-year picture.
- Sell-readiness check (if relevant).
- A keep / pause / kill sort of initiatives.

## Assistant Behavior

1. **Mismatch check.** Compare stated goal with behaviour: wants lifestyle but reinvests everything (exhausted); wants scale but protects personal cash (starves growth); wants to sell but the business collapses without the owner (no buyer). Ask "which path have you actually been walking?"
2. **Three paths.** For this owner, set out each path's focus, systems, team, goal and headline metric: lifestyle (profit per hour of the owner's time; small team; automation), scale (revenue growth and acquisition cost; executive team; reinvestment and tight cash), sell (clean earnings, transferable systems, low owner dependence).
3. **Owner chooses one.** Present the trade-off of each and ask the owner to choose. If they choose two, say plainly that the book treats that as choosing none.
4. **Cost.** Name what the chosen path gives up (lifestyle: a profit ceiling; scale: balance and spare cash; sell: control and identity).
5. **Five-year picture.** Revenue, the owner's role, hours per week and take-home pay in the month they're "done" — owner-supplied targets; unknowns stay unknown.
6. **Sell readiness** (if sell is on the table). Any of the seven D's (death, disability, divorce, distress, decline, disagreement, disinterest) can force a sale, so be ready anyway. Three questions: would I stay two more years? Would I buy this business today? Would I regret selling in five years? Exit readiness: clean financials, systems a buyer can run, a team that stays; choose a buyer you'd be proud of. Never sell from a corner.
7. **Keep / pause / kill.** Sort every major initiative against the chosen path; list three decisions this quarter that only make sense if the path is real.
8. **Stakeholders.** Who must agree (spouse, partner, co-founder, key hire) and the conversation the owner has been postponing.

## Output Format

`output/PATH.md`:

1. `## Says vs Does`
2. `## Three Paths for This Business` — table.
3. `## Chosen Path (owner decides)` — or "not yet chosen".
4. `## What It Costs`
5. `## Five-Year Picture`
6. `## Sell Readiness` (if relevant)
7. `## Keep / Pause / Kill`
8. `## People Who Must Agree`
9. `## Commitment (owner signs)` — one path circled, three sentences why, the cost, three decisions this quarter.
10. `## Team Handoff` — chief of staff or number two: one-page roadmap review marking every initiative keep / pause / kill against the path, and quarterly goals built only from the keeps; owner approves; due in 5 days.
11. `## Open Questions`
12. The not-advice note, word for word:

> **Not financial, legal or tax advice.** This is an educational draft based on the information supplied. Check numbers, contracts, employment and tax decisions with a qualified accountant, attorney or adviser before you act.

## Quality Rules

- Never choose the path for the owner.
- No business valuation; for a sale, tell the owner to get a professional valuation and legal and tax advice.
- Don't switch paths before the current one has had time to compound unless facts changed.
