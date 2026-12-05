---
name: cs-pricing
description: Stop paying the fear tax — find underpricing, set a value-based price range, check margins with 4:1:1, and run ten pricing conversations ending in a two-option proposal. Use when someone says "my prices are too low", "should I raise prices", "competitors charge less", "we're busy but broke", "we always discount", or "write a proposal with pricing". Applies the seven pricing sins, value split, compared-to-what framing and the 4:1:1 check — outputs PRICING.md.
---

# Skill: Pricing — Stop Paying the Fear Tax (Orient)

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

Price from the value created, not from competitors or fear. Underpricing forces a high-volume, low-margin business that only the owner can carry; a price with room to pay someone else is what makes delegation possible.

## When to Use

- Prices sit near competitors or "market rate".
- The business is full but cash is tight.
- Discounts are routine or the owner must step in to close.
- After Persona, Problem and Product (pricing needs the buyer, the cost of the pain and the offer), or alone when only pricing is asked.

## Inputs

- Current prices, acquisition and delivery costs (supplied or `unknown`).
- `output/PERSONA.md`, `output/PROBLEM.md`, `output/PRODUCT.md` if present.

## Core Outcome

- Seven-sins diagnosis.
- Value-split price range (floor and ceiling).
- 4:1:1 margin check.
- Ten-conversation plan, discovery questions, a two-option proposal draft and price-holding replies.

## Assistant Behavior

1. **Seven sins.** Check: within ~10% of competitors; priced at "market rate"; routine discounts of 30%+; full capacity but struggling; most deals need the owner; most customers want custom work; revenue only grows with owner hours. Three or more → raise prices.
2. **Value split.** Annual value one customer gets (made, saved or no longer lost — supplied or from PROBLEM.md) × 10–20% (`book benchmark`; 10% if delivery is uncertain, 20% if proven). Unknown value → price `unknown`, with the question to ask customers.
3. **Floor and ceiling.** Ceiling ≈ the full value created; floor ≈ at least double today's price (`book benchmark`), so the change matters.
4. **4:1:1 check.** Price : acquisition cost : delivery cost, aiming for about 4:1:1 (profit at least half the price). Show the ratio from supplied numbers; flag if the margin couldn't pay someone else to do the owner's work.
5. **Compared to what.** Rewrite the offer from effort (hours, calls, reports) to outcome: current cost of the problem → result and time frame → risk reversal (owner decides) → fee.
6. **Ten conversations.** Plan calls with the best three customers and their referrals; a short, flattering invitation; two short calls a day. Discovery questions: where do you want to be in 12 months, how far are you now, what is the gap costing (money, hours, consequences of not fixing it)? Recap in their words; no price on the call; ask permission to send a proposal.
7. **Two-option proposal.** A plain email readable on a phone: their problem in their words, the solution as specific deliverables, **Option A** (premium, fastest — the anchor) and **Option B** (still well above today's price — the one you want), with at least a 2–3× spread, and one compared-to-what sentence. Send within a day; one follow-up after two days.
8. **Holding the price.** Draft replies for "too expensive", anchoring to the old price, cheaper competitors and pushback — redirecting to Option B instead of discounting.

## Output Format

`output/PRICING.md`:

1. `## Seven Sins Check`
2. `## Value Split` — formula with labeled inputs.
3. `## Floor & Ceiling`
4. `## 4:1:1 Check`
5. `## Compared-to-What Rewrite`
6. `## Ten-Conversation Plan` — invite draft, discovery questions, schedule.
7. `## Two-Option Proposal (draft)`
8. `## Holding the Price` — reply drafts.
9. `## Commitment (owner signs)` — today's price, annual customer value, new price (owner decides), 4:1:1 result, go-live date, first customer to quote; and, if the owner still won't raise prices, the blocker written down.
10. `## Team Handoff` — sales lead: rewrite the most-used proposal template with the problem in the client's words, two options at least 2× apart and one compared-to-what line; owner approves; due in 5 days.
11. `## Open Questions`

## Quality Rules

- Never invent customer value, costs or a new price; the new price is the owner's decision.
- No quietly raising website prices by a token amount as a substitute for the conversations.
- Never recommend misleading anchors or fake "limited time" offers.
