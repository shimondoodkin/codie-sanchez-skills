---
name: cs-negotiation
description: Prepare a negotiation plan with a small-business seller — motivation map, walk-away number, best alternative, tradeable terms, concession plan and talk tracks — and renegotiation after diligence surprises. Use when someone asks "how do I negotiate with the owner", "they want more than it's worth", "how do I get seller financing accepted", "the numbers changed in diligence — how do I re-trade", or "what do I say when they counter". Trades on terms, not just price — outputs NEGOTIATION.md.
---

# Skill: Negotiation (Deal layer)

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

Reach terms both sides can live with by understanding what the seller really wants and trading on more than price. Clear outcomes and a known walk-away make agreement easier.

## When to Use

- Before the first price conversation or the LOI.
- The seller countered or rejected an offer.
- Diligence found something that changes the value or risk.

## Inputs

- `output/VALUATION.md`, `output/DEAL_STRUCTURE.md`, `output/OWNER_OUTREACH.md`, `output/DUE_DILIGENCE.md` if present.
- What the seller has said (labeled `seller-stated`).

## Core Outcome

- Seller motivation map and buyer's priorities.
- Walk-away number and best alternative (buyer decides).
- A tradeables table and concession plan.
- Talk tracks for the key moments.

## Assistant Behavior

1. **What the seller wants.** From supplied information, list the seller's likely priorities: price, cash at close, speed, certainty, staff, legacy, role after sale, tax outcome, discretion. Mark each as `seller-stated` or `inferred`.
2. **What the buyer needs.** Maximum price, minimum coverage, cash limit, transition support, non-compete, working capital — from earlier outputs or `unknown`.
3. **Walk-away and alternative.** Propose a walk-away number and terms tied to the valuation logic; name the buyer's best alternative (next target, keep searching). The buyer sets the final number.
4. **Tradeables.** Table of terms that cost one side little and give the other a lot: seller note size and rate, standby, earn-out, transition period and pay, closing date, keeping staff, the seller's title or role, real estate lease or purchase, inventory and working capital, non-compete.
5. **Concession plan.** First position, planned moves (each in exchange for something), and the line not to cross. Never concede without getting something back.
6. **Talk tracks.** Short scripts in the buyer's voice for: opening on price with the valuation logic, proposing seller financing as a vote of confidence, responding to "I have another buyer", a re-trade after diligence (fact → impact → proposed fix), and walking away respectfully.
7. **Re-trade mode.** When diligence findings exist, quantify each finding's impact (only from labeled numbers), propose a fix (price change, escrow or holdback, bigger seller note, earn-out, specific indemnity) and keep goodwill.

## Output Format

`output/NEGOTIATION.md`:

1. `## Seller Priorities`
2. `## Buyer Priorities`
3. `## Walk-Away & Best Alternative (buyer decides)`
4. `## Tradeables` — table: term | value to seller | cost to buyer | proposed position.
5. `## Concession Plan`
6. `## Talk Tracks`
7. `## Re-Trade Items` (if diligence findings exist)
8. `## Open Questions`
9. The not-advice note, word for word:

> **Not financial or legal advice.** This is an educational draft based on the information supplied. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

## Quality Rules

- No bluffing advice: never suggest inventing competing offers, deadlines or facts.
- Respect builds deals: talk tracks stay courteous even when walking away.
- Never: set the walk-away number for the buyer as final; it is `proposed` until the buyer approves it.
