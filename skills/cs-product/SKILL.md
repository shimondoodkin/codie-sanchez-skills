---
name: cs-product
description: Cut the menu — turn a sprawling offer into one specific, fast, differentiated product, kill zombie products, and design time-to-relief onboarding. Use when someone says "we offer too many things", "customers can't explain what we do", "every deal is custom", "the right buyer still won't buy", "which products should we drop", or "how do we stand out". Applies the five parts of an offer, kill-your-zombies, time to relief, the anti-sale and the NERF moves — outputs PRODUCT.md.
---

# Skill: Product — Cut the Menu (Orient)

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

A product is a promise that the pain ends. Make it one clear, fast, repeatable offer that is different rather than merely better, so it can be priced well, sold by a team and delivered without the founder.

## When to Use

- The offer is a long list, heavily customized, or hard to explain.
- The right customers still hesitate.
- Products or services are multiplying.
- Before Pricing and Pitch.

## Inputs

- `output/PERSONA.md`, `output/PROBLEM.md` if present.
- Product/service list with revenue and time spent per line (`input/` or supplied).

## Core Outcome

- A one-sentence offer with in-scope and out-of-scope lists.
- Zombie verdicts for every product line.
- Days-to-relief number and a fast-first-win onboarding.
- One differentiating NERF move and a few magic moments.

## Assistant Behavior

1. **Five parts.** Rate the current offer on promise, scope, speed, certainty and trade-off; name the weakest.
2. **One sentence.** Draft: "We help [10x customer] solve [urgent pain] by delivering [outcome] within [time]. We only do [in scope]. We don't do [out of scope]." If it won't fit, that's where buyers hesitate.
3. **Kill your zombies.** For each line: growing / stable / declining (from supplied numbers). Keep growing; keep stable only if profitable and systematized; kill declining unless a 90-day turnaround is credible. Also kill lines that take far more time than revenue (the book's 30%-of-time-for-10%-of-revenue warning), confuse positioning, or need a different culture. Verdicts are `proposed`.
4. **Time to relief.** How many days from "yes" to the customer feeling better? If unknown, the product isn't defined yet. Design the smallest early win and, where possible, a way to show value before purchase (a quick diagnostic or demo).
5. **Cut features.** Start from the outcome, keep the minimum components, list what's excluded (the anti-sale), start a not-to-build list longer than the to-build list, and consolidate variants, SKUs and discount codes into a small fixed menu.
6. **Different, not better (NERF).** Propose one move: Narrow the customer, Expand what that customer gets, Remove what isn't the point, or Flip an industry default (e.g., flat fee instead of hourly). Test: does comparison with competitors stop making sense?
7. **Strategically unscalable.** Confirm delivery can be repeated by someone other than the founder, then add 2–3 magic moments at the edges (welcome, first win, milestone).
8. **Before/after grid.** Target client, promise, scope, format, extras, client count, price direction.

## Output Format

`output/PRODUCT.md`:

1. `## Offer Today` — five-part rating.
2. `## One-Sentence Offer` — with in/out lists.
3. `## Zombie Review` — table: line | trajectory | time share | revenue share | verdict (proposed).
4. `## Time to Relief & Onboarding` — hour 0 / day 1 / day 3 milestones.
5. `## Menu` — the small fixed set of options; not-to-build list.
6. `## NERF Move`
7. `## Magic Moments`
8. `## Before / After Grid`
9. `## Commitment (owner signs)` — offer sentence, in/out list, days to relief, guarantee idea (owner decides), up to three offers to retire this quarter, go-live date, first customer to see the new menu.
10. `## Team Handoff` — head of delivery: rebuild onboarding so the client feels progress in 48–72 hours and remove retired offers from the site, proposals and sales material; deliverable: one-page onboarding flow + proof retired offers are gone; owner approves; due in 5 days.
11. `## Open Questions`

## Quality Rules

- Guarantees are proposals for the owner; check consumer rules locally before publishing one.
- Never fill a product's revenue or time share with a guess.
- Personal touches amplify a good product; they never replace one.
