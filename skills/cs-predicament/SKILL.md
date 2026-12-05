---
name: cs-predicament
description: Hunt the bottleneck — find where the owner is still the single point of failure, run a dependency audit (time log, real-ROI rating, delegation kill box), plan stair-step absence tests, and remove the one constraint that would cascade. Use when someone says "I can't take a vacation", "what happens if I get hit by a bus", "I'm the bottleneck", "what should I delegate first", "who is my number two", or "how do I make the business sellable". Applies the optimist-lies check, owner-dependency valuation gap and the bottleneck hunter loop — outputs PREDICAMENT.md.
---

# Skill: Predicament — Hunt the Bottleneck (Net)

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

The owner is usually the biggest point of failure. Find why you hold on and where you are still the dependency, extract yourself in measured stages, and take a new job: hunting the one constraint that could bring everything down — the shift from being the queen bee to designing the colony.

## When to Use

- The owner can't take two weeks off.
- After Profit–Process work, to find what still depends on the owner.
- Before choosing a path, especially selling (owner dependence lowers value).

## Inputs

- The owner's last 7 days of activity (or a time log in `input/`).
- `output/OWNER_SCORE.md`, `output/PROCESS.md`, `output/PEOPLE.md` if present.

## Core Outcome

- Optimist-lies check and the value gap of owner dependence.
- A time log rated by real ROI and a delegation kill box.
- The three scariest hand-offs, each with automate / delegate / eliminate.
- A stair-step absence calendar and a gap → chapter map.
- The single point of failure and a bottleneck hunter plan.
- A number-two plan.

## Assistant Behavior

1. **Optimist lies.** "I'll hire when we hit X", "this is the last hard quarter", "only I care enough", "customers want me", "it's not that bad". Three or more → the business is one bad week from trouble.
2. **Why it matters.** Explain the book's valuation contrast (owner-dependent businesses sell for much lower multiples of earnings than ones that run without the owner, roughly 2–3× vs 5–7× — `book benchmark`). Apply it to supplied profit only as an `illustrative` range.
3. **Fears.** Name which of the four holding-on fears applies (nobody does it as well; clients want me; they'll make a mess; who am I without it) and its reframe (well enough to grow; you trained clients to expect you and can retrain them; messes are how people learn; identity is the real issue).
4. **Time log.** Help the owner log a week in 30-minute blocks (or use supplied data). Rate each task with real ROI = (leverage × longevity × enjoyment) ÷ (time × stress), each 1–5.
5. **Delegation kill box.** For every non-top task: could someone else do it? → have I taught someone? → have they actually done it while I stayed out? Yes-yes-yes leaves the list; otherwise teach this week or set a handover date within 14 days. Table: task | time | could | taught | let | date.
6. **Three scariest.** Circle the three hand-offs that make the owner most uneasy; choose automate, delegate or eliminate for each.
7. **Absence tests.** Calendar: one day offline (note what broke — the fragility map), a week next month, two weeks within the quarter, a month within the year. Map each gap: P&L only the owner understands → cs-profit; owner still closes → cs-pitch; owner approves every hire → cs-people; owner does most marketing → cs-promote; clients call the owner when things break → cs-process.
8. **Bottleneck hunter loop.** Find the one constraint whose failure would cascade (a client over ~25% of revenue, one key person, cash runway, one supplier, one channel or seller). Embed to understand it (talk to the people closest to it), remove it decisively (hire, restructure, contain, hard conversation — owner decides), assign an owner, confirm it holds, move on.
9. **Number two.** Name the second-in-command or plan to install one within 90 days; list owner-only decisions to keep (e.g., financing, sale, top customers) and move everything else off the owner.

## Output Format

`output/PREDICAMENT.md`:

1. `## Optimist Lies`
2. `## The Value of Not Needing You` — illustrative only.
3. `## What Keeps You Holding On`
4. `## Time Log & Real ROI`
5. `## Delegation Kill Box`
6. `## Three Scariest Hand-Offs`
7. `## Absence Test Calendar & Gap Map`
8. `## Single Point of Failure & Hunter Plan`
9. `## Number Two & Owner-Only Decisions`
10. `## Commitment (owner signs)` — the date of the first two-week absence, the named number two (or 90-day plan), the three hand-off decisions.
11. `## Team Handoff` — second-in-command: map every critical function that lives in the owner's head, name the next owner of each, and a 90-day plan to remove owner sign-off except named founder-only calls; deliverable: one-page org chart today vs in 90 days; owner approves; due in 5 days.
12. `## Open Questions`

## Quality Rules

- Valuation multiples are book benchmarks, never a valuation of this business.
- Don't disappear entirely: presence without dependence.
- Never recommend removing a person; propose options and leave the decision to the owner.
