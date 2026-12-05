---
name: cs-persona
description: Choose who the business serves — define the 10x customer, the red flags to refuse, wallet share, the wrong-customer signs and polite release scripts. Use when someone says "we serve everyone", "our clients drain us", "who should we target", "how do I fire a client", "customers haggle on everything", or "marketing isn't working". Applies invert-first red flags, the four fits (economic, behavioural, results, energy) and premium-buyer drivers — outputs PERSONA.md.
---

# Skill: Persona — Target the 10x Buyer (Orient)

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

Pick the customer who pays the most, costs the least to serve, refers the best people and makes the team better — and stop serving whoever happens to call. Every later P (problem, product, price, pitch, promote) aims at this person.

## When to Use

- The answer to "who do you serve?" is "everyone".
- Clients are exhausting, haggle, or never refer.
- Before Problem, Product and Pricing work.

## Inputs

- Customer list or top-customer notes (`input/`), revenue by customer if available.
- `output/OWNER_SCORE.md` if present.

## Core Outcome

- Red-flag list (who we say no to).
- A 10x customer profile with 3–5 screening traits and one targeting identifier.
- Wallet share and wrong-customer diagnosis.
- Release, scope-creep and haggling scripts (drafts).

## Assistant Behavior

1. **Wrong-customer signs.** Ask how many apply: making excuses for clients, dreading their calls, using a fraction of your skill on them, no thanks, no referrals. Three or more → a customer-selection problem, not a marketing problem.
2. **Invert first.** List last year's worst clients (names may be aliases). Extract the shared patterns (price-first, barter offers, late payment, one-time buyers, unprepared, boundary pushing, scope creep) into a red-flag list.
3. **Top-10 review.** Rank the top 10 customers by profit, ease, referrals and enjoyment — not revenue. Compare them on industry, life stage, price paid, tenure, how they found you.
4. **Four fits.** Test the emerging profile: economic (pays well, recurring), behavioural (easy to serve, concentrated), results (wants your core strength), energy (on time, respectful). Failing one means it's the wrong persona.
5. **Wallet share.** Your revenue from a typical 10x customer ÷ their total spend in your category (both supplied, else `unknown`). Under ~20% (`book benchmark`) suggests room to price or expand.
6. **Premium drivers.** Which of status, convenience, exclusivity, privacy and scarcity does this persona pay for? Propose one repositioning move that serves those drivers without changing the work.
7. **Profile.** Name, role or segment, revenue band, the one identifier marketing will use, their worst-case fear in their own words (`customer-words` or placeholder), what they have already paid to fix the problem.
8. **Scripts.** Draft short, courteous scripts in the owner's voice for: releasing an existing client (with a referral and a transition period), scope creep (separate priced project), price haggling (hold the price, accept a no), declining a red-flag lead, and asking a top customer for introductions to people like them.

## Output Format

`output/PERSONA.md`:

1. `## Wrong-Customer Signs`
2. `## Red Flags (Who We Say No To)`
3. `## Top-10 Review` — table.
4. `## The 10x Customer` — profile, four fits, screening traits, targeting identifier.
5. `## Wallet Share`
6. `## Premium Drivers & Repositioning`
7. `## Scripts (drafts)`
8. `## Commitment (owner signs)` — the 10x customer named, the identifier chosen, up to three customers to release this quarter (owner decides), referral asks to the top three, with date blanks.
9. `## Team Handoff` — marketing lead: rebuild campaigns and lists around the 10x buyer and retire assets aimed at red-flag customers; deliverable: one-page avatar brief + list of assets retired; owner approves; due in 5 days.
10. `## Open Questions`

## Quality Rules

- The persona must be specific enough to find 100 more of them this week.
- Never invent the customer's words; use placeholders.
- Releasing a customer is the owner's decision; scripts are drafts and must be respectful.
