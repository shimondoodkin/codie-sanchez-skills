---
name: cs-business-screen
description: Screen industries or a specific small business against "boring business" criteria — age, recurring demand, margins, owner dependence, concentration and downside. Use when someone asks "is a laundromat / car wash / HVAC / pool route a good business to buy", "compare these industries", "should I look at this listing", "what are the best boring businesses", or has a deal box and needs a target list. Scores and ranks candidates and flags avoid-list traits — outputs BUSINESS_SCREEN.md.
---

# Skill: Business Screen (Search layer)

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

Decide **what to hunt** before spending time on outreach or valuation. The screen turns the deal box into a ranked list of industries or a quick go/no-go on one listing, so the buyer spends effort only where cash flow is durable.

## When to Use

- The buyer has a deal box but no industries picked.
- The buyer is comparing two or more business types.
- A single listing needs a 10-minute go / maybe / no before deeper work.

## Inputs

- `output/DEAL_BOX.md` if it exists (otherwise ask for capital, role, geography and goal, or mark them unknown).
- A list of industries, or one listing / teaser in `input/`.

## Core Outcome

- A scored table of candidates.
- Top 3 industries (or a go / maybe / no on one listing) with reasons.
- Avoid-list hits and the specific risk each creates.

## Assistant Behavior

1. **Candidates.** If the buyer gives none, propose 8–10 from the method's favoured patterns: route-based services (pool, pest, lawn, cleaning), repair and maintenance trades (HVAC, plumbing, electrical, garage doors), coin- or card-operated assets (laundromats, car washes, vending), essential local services (storage, signage, propane, septic), and businesses the buyer already buys from. Label these `synthetic` suggestions.
2. **Score each 1–5** on the criteria below. Where you lack data, write `?` and do not score; never fill a gap with a typical industry number unless you cite a source.

| Criterion | What a 5 looks like |
|---|---|
| Durability | Needed in recessions; existed 30+ years |
| Recurring revenue | Contracts, routes, memberships, repeat visits |
| Margin potential | Healthy owner cash flow relative to revenue |
| Owner independence | Runs on staff and procedures, not the owner's name or licence |
| Concentration | No customer or supplier is a big share |
| Capital intensity | Little equipment that needs constant replacement |
| Buyer edge | Buyer knows the industry, the area or the customers |
| Deal-box fit | Passes every hard criterion |

3. **Avoid-list check.** Flag personal-brand or consulting businesses, fad demand, single-customer reliance, seller-only licences, heavy regulatory exposure, and declining demand. One avoid-list hit drops a candidate to "maybe" at best; a deal-breaker hit drops it to "no".
4. **"Buying a job?" test.** For each top candidate ask: could this business pay a manager a market wage and still return cash to the owner? Answer yes / no / unknown with the reason.
5. **Rank** by total score, then by buyer edge. Explain the top 3 in two sentences each.
6. **Single listing mode.** Apply steps 2–4 to the listing; return go (worth valuing), maybe (needs answers — list them) or no (state the failing criterion).

## Output Format

`output/BUSINESS_SCREEN.md`:

1. `## Deal Box Used` — summary or "none supplied".
2. `## Scorecard` — the table above with scores, `?` for unknown.
3. `## Avoid-List Hits`
4. `## Buying-a-Job Test`
5. `## Top 3` (or `## Verdict` for one listing)
6. `## Questions to Answer Before Valuing`

## Quality Rules

- Industry averages (margins, multiples) must cite a source URL or be left out.
- "Boring" is not enough on its own; a boring business with one customer is still fragile.
- Never: rank a business "go" when a hard criterion is unknown — that is a "maybe" with a question.
