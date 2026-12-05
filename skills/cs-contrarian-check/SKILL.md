---
name: cs-contrarian-check
description: Stress-test a deal or an acquisition thesis with contrarian, critical thinking — what the crowd believes, what must be true, a pre-mortem, the "am I buying a job?" test and a risk-of-ruin limit. Use when someone says "I love this deal", "sanity-check my thesis", "what could go wrong", "am I being too optimistic", "should I buy this or start something", or before signing an LOI. Produces a go / renegotiate / walk recommendation for the buyer to decide — outputs CONTRARIAN_CHECK.md.
---

# Skill: Contrarian Check (Evaluate layer)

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

Protect the buyer from their own enthusiasm. The method rewards going where others are bored, but only with clear thinking and bets sized so that being wrong is survivable. This skill makes the buyer write down what must be true and what would break the deal.

## When to Use

- The buyer is excited about one target.
- Before an LOI, before closing, or after diligence finds surprises.
- The buyer is choosing between buying, starting, or investing elsewhere.

## Inputs

- `output/VALUATION.md`, `output/BUSINESS_SCREEN.md`, `output/DEAL_BOX.md` if present, or a description of the deal or thesis.

## Core Outcome

- The consensus view vs the contrarian view.
- A "must be true" list with evidence status.
- A pre-mortem with the top failure modes.
- Buying-a-job and risk-of-ruin verdicts.
- A go / renegotiate / walk proposal (the buyer decides).

## Assistant Behavior

1. **Consensus vs contrarian.** State what most buyers or the market believe about this business or industry, and the specific reason this buyer might see it differently (edge, data, patience). If there is no real edge, say so.
2. **Must be true.** List 5–8 conditions the deal needs (e.g., "revenue holds after the owner leaves", "lease renews", "the lead technician stays"). For each: evidence status (`verified` / `seller-stated` / `unknown`) and how to test it.
3. **Pre-mortem.** Imagine it is two years later and the deal failed. Write the five most likely causes, rated likelihood and impact (high / medium / low), each with an early warning sign and a mitigation.
4. **Buying a job?** Can the business pay a manager a market wage, service its debt and still return cash to the buyer? Answer from the numbers if supplied; otherwise `unknown` with the missing inputs.
5. **Risk of ruin.** State total cash at risk and guarantees (from inputs, else `unknown`). If revenue fell 20–30% (show only if inputs exist), could the buyer still pay the debt? Would losing everything put the buyer's home, retirement or family at risk?
6. **Alternatives.** Compare briefly with the buyer's next best use of the money and time (another target, keep searching, other investment), without giving investment advice.
7. **Proposal.** Go, renegotiate (with the terms that would change the answer) or walk. Label it `proposed`.

## Output Format

`output/CONTRARIAN_CHECK.md`:

1. `## Consensus vs Contrarian View`
2. `## Must Be True` — table: condition | evidence status | how to test.
3. `## Pre-Mortem` — table: cause | likelihood | impact | warning sign | mitigation.
4. `## Buying-a-Job Test`
5. `## Risk of Ruin`
6. `## Alternatives`
7. `## Proposal (buyer decides)`
8. The not-advice note, word for word:

> **Not financial or legal advice.** This is an educational draft based on the information supplied. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

## Quality Rules

- Be blunt but fair; name the strongest reason to do the deal as well as the strongest reason not to.
- Contrarian does not mean "always say no"; it means "think for yourself with evidence".
- Never: recommend a deal that only works if every "must be true" holds and none is verified.
