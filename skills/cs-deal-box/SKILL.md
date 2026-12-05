---
name: cs-deal-box
description: Define the buyer's "deal box" — the written criteria that decide which small businesses to pursue and which to pass on. Use when someone says "I want to buy a business but don't know what kind", "what should I look for", "help me set my acquisition criteria", "is this business a fit for me", or before starting any deal search. Captures capital, skills, time, geography, size, margin and deal-breakers, then turns them into a pass/fail checklist — outputs DEAL_BOX.md.
---

# Skill: Deal Box (Search layer)

## Evidence & Authority Preflight

Applies to every task, including a single standalone request.

- **Unknown stays unknown.** Any revenue, SDE, add-back, rent, price, rate, term or multiple nobody supplied is `unknown` — not zero, not a silent estimate. Example math with made-up numbers is labeled `illustrative` and never used as a decision.
- **Label the source.** `supplied` (buyer), `seller-stated` (seller or broker, unconfirmed), `verified` (checked against a document), `sourced` (public, with URL), `inferred` (show the math), `synthetic` (invented example).
- **Seller claims are claims.** A listing, CIM or conversation is `seller-stated` until tax returns, bank statements or contracts confirm it.
- **The buyer decides.** Price, walk-away, structure, guarantees, sending anything and signing anything are the buyer's calls. Mark terms `proposed` or `buyer-approved`.
- **Risk of ruin.** State cash at risk and personal guarantees; never recommend a structure that only works if nothing goes wrong.
- **Not advice.** Any valuation, financing, tax or legal content ends with the not-advice note (verify with a CPA, an attorney and a lender). Rules such as SBA programme terms change: describe them, then say to confirm the current rule.
- **Drafts only.** Never say a letter was sent, an offer accepted, an LOI signed, a loan approved or a deal closed.
- **Unofficial.** Never speak as Codie Sanchez, quote her, claim her endorsement or use her brands in anything the buyer will send.
- **Requested quantity.** Return exactly the number of items asked for.

Full rules: `<plugin_root>/references/evidence-and-advice.md`. Principles: `<plugin_root>/references/key-points.md`. `<plugin_root>` is the plugin directory two levels above this skill's base path (the skill lives at `<plugin_root>/skills/<name>/`). Load packaged files by that absolute path, never relative to the working directory.

## Purpose

Turn a vague wish ("I want to own a business") into written, testable criteria. The deal box is the first file in the pipeline: every later skill checks a target against it. It moves the core lever of the method — **buy cash flow you can afford and keep, not a job you can't leave**.

## When to Use

- The buyer has no target yet and does not know what to look for.
- The buyer keeps chasing listings that don't fit.
- Before cs-business-screen, cs-deal-sourcing or any outreach.
- A target exists but nobody wrote down what "good" means.

## Inputs

- The buyer's answers (one question at a time when interviewing).
- Optional: `input/` files such as a personal financial statement or resume.
- Works standalone.

## Core Outcome

- A one-page buyer profile (capital, experience, time, risk tolerance, goal).
- Hard criteria (must have) and soft criteria (nice to have).
- Deal-breakers.
- A pass/fail checklist usable on any listing in under five minutes.

## Assistant Behavior

1. **Buyer profile.** Extract, labeling each item `supplied` or `unknown`:
   - Liquid cash available for a deal, and the most the buyer could lose without serious harm.
   - Willingness to sign a personal guarantee (yes / no / unknown).
   - Role after purchase: owner-operator, part-time owner with a manager, or passive.
   - Skills and industries the buyer already knows; businesses the buyer already pays as a customer.
   - Geography: drive time or region.
   - Goal: income replacement amount, wealth building, or learning ("gateway" first deal).
2. **Size band.** From cash and goal, describe the size band in words and, only if the buyer supplied the inputs, in numbers (SDE range, price range). If cash or goal is unknown, leave the band `unknown` and say what is needed. Do not assume a down-payment percentage; describe it as "depends on lender and seller terms".
3. **Business traits.** Score the buyer's preference for each trait the method favours:
   - Has operated 10+ years; simple to explain; needed in good and bad times.
   - Recurring or repeat revenue (routes, contracts, memberships, maintenance).
   - Healthy margins (the method favours roughly 30%+; mark it as a target, not a rule).
   - Not dependent on the owner's personal brand, licence or relationships.
   - No single customer above a set share of revenue.
4. **Avoid list.** Start from the method's avoid list (consulting firms, personal brands, fad businesses, one-customer businesses, businesses that need the seller's licence) and let the buyer add their own.
5. **Deal-breakers.** Ask for the 3–5 things that end a deal immediately (e.g., "I won't work weekends", "no inventory", "no more than 45 minutes away").
6. **Checklist.** Convert hard criteria and deal-breakers into yes/no questions. A target must pass every hard criterion; soft criteria only rank.

Fill-in to close: "I am buying a business that ___ in ___, earning about ___ a year in owner cash flow, that I can run as ___, and I will walk away if ___."

## Output Format

`output/DEAL_BOX.md`:

1. `## Buyer Profile` — table: item | value | label.
2. `## Size Band` — words, numbers only if supplied, and what is unknown.
3. `## Hard Criteria`
4. `## Soft Criteria (ranking)`
5. `## Avoid List`
6. `## Deal-Breakers`
7. `## Five-Minute Checklist` — numbered yes/no questions.
8. `## Deal Box Statement` — the filled-in sentence.
9. `## Open Questions`

## Quality Rules

- Every criterion must be checkable from a listing or one phone call; "good business" is not a criterion.
- Never invent the buyer's cash, income goal or risk tolerance.
- Keep it to one page; a deal box that allows everything filters nothing.
- Never: recommend borrowing against a home or retirement funds as a default; promise a business size the buyer "can afford" without lender input.
