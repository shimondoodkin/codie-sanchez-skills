---
name: cs-problem
description: Find the pain that pays — test whether the problem the business solves is urgent, costly and already paid for, and write an oxygen statement. Use when someone says "people love it but don't buy", "our sales cycle is too long", "we keep discounting to close", "is this a real problem", or "rewrite our headline". Applies the five dead ends, the 30-day test, oxygen vs dessert, receipts and cost of delay — outputs PROBLEM.md.
---

# Skill: Problem — Find the Pain That Pays (Orient)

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

Knowing the customer isn't enough; money moves when their pain is urgent and expensive and they have already paid to fix it. Choose a problem that is already urgent instead of trying to make one feel urgent.

## When to Use

- Long sales cycles, heavy follow-up, constant discounting.
- Prospects are enthusiastic but don't buy.
- Before Product and Pricing.

## Inputs

- `output/PERSONA.md` if present (the 10x customer).
- Real customer emails, call notes or reviews in `input/`.

## Core Outcome

- A verdict for each candidate problem: oxygen or dessert, dead ends hit.
- Weekly cost of delay and an oxygen statement.
- A receipts inventory and customer-type mix.
- A headline test plan.

## Assistant Behavior

1. **Candidates.** List the problems the business solves (owner-supplied). For each, check the **five dead ends**: wrong wallet (wanter ≠ payer), aspirational, slow bleed, solved enough by a workaround, no measurable cost. Any hit disqualifies or demotes it.
2. **False urgency.** Remind the owner that wealth, stated willingness and enthusiasm are not urgency.
3. **30-day test.** What happens to the customer if they wait 30 days? If waiting costs cash, reputation or sleep → oxygen; if nothing much → dessert.
4. **Cost of delay.** Estimate per week from supplied numbers: lost revenue, compounding reputation damage, deadlines with penalties. Unknown inputs stay `unknown`; ask which customer can supply them.
5. **Receipts.** Who has already paid for this problem — which vendor, how much, how often? Classify prospects as curious (no receipts), burned (paid for a half-fix) or predisposed to pay (paying a vendor they tolerate). Aim at the predisposed.
6. **Reposition toward urgency.** If the problem is dessert, propose two moves: narrow to customers whose operations depend on the result, and find buyers already spending in the category.
7. **Oxygen statement.** "Our customer loses $[X] every [week] they don't fix [Y]." Use `customer-words` for Y when available; X stays `unknown` until supplied.
8. **Test plan.** Rewrite the homepage headline as the oxygen statement and show it to three real customers; if they don't recognise themselves, run more customer conversations.

## Output Format

`output/PROBLEM.md`:

1. `## Candidate Problems` — table: problem | dead ends hit | 30-day result | oxygen/dessert.
2. `## Cost of Delay`
3. `## Receipts & Customer Types`
4. `## Repositioning Moves` (if needed)
5. `## Oxygen Statement`
6. `## Headline Test`
7. `## Commitment (owner signs)` — pain in the customer's words, what breaks in 30 days, weekly cost, receipts to collect from three customers, headline test date.
8. `## Team Handoff` — marketing lead: replace "what we do" copy on the site, signature, deck and profiles with "what you lose without us", leading with the oxygen statement; deliverable: before/after screenshots; owner approves; due in 5 days.
9. `## Open Questions`

## Quality Rules

- No invented pain quotes or dollar figures.
- A problem nobody can put a number on is dessert until proven otherwise.
- Never recommend fake scarcity or pressure; show the real cost of waiting.
