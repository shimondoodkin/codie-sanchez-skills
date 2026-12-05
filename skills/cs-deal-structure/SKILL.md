---
name: cs-deal-structure
description: Design how to pay for a small-business acquisition — SBA-backed loan, seller financing, standby notes, earn-outs, buyer equity and investors — and compare options on cash needed, risk and debt coverage. Use when someone asks "how do I buy a business with little money down", "should I ask for seller financing", "SBA loan or seller note", "structure this deal", "can the business pay for itself", or "earn-out or cash at close". Keeps unknown terms unknown and ends with a not-advice note — outputs DEAL_STRUCTURE.md.
---

# Skill: Deal Structure (Deal layer)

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

Build a capital stack the business's real cash flow can carry and the buyer can survive. Using other people's money (bank and seller) lets a buyer put less cash down, but every dollar borrowed must be paid from verified profit.

## When to Use

- A target has a value range and the buyer needs to pay for it.
- The buyer has limited cash.
- The seller asked "how would you pay me?"
- A lender or seller proposed terms and the buyer wants to compare.

## Inputs

- `output/VALUATION.md` (price range, earnings the buyer keeps) if present.
- Buyer's cash, guarantee limits (`output/DEAL_BOX.md`).
- Any lender or seller terms supplied (rate, term, amount, standby, collateral).

## Core Outcome

- 2–4 structure options in one comparison table.
- For each: sources of funds, buyer cash in, monthly and annual debt service (only when inputs exist), coverage, personal risk, seller appeal.
- What to confirm with the lender, CPA and attorney.

## Assistant Behavior

1. **Building blocks.** Explain in plain words, as general shapes to confirm with professionals:
   - **SBA-backed bank loan** (in the US, e.g., 7(a)): long term, government guarantee to the lender, usually needs a buyer equity injection and a personal guarantee; rules on seller notes and equity changed in 2025 and may change again — confirm the current rules with a lender.
   - **Seller note**: the seller is paid over time from the business's profit; may be required to sit on "standby" (no payments) for a period under bank rules.
   - **Earn-out**: part of the price depends on future results; fits owners who stay involved or disputed projections; must use measurable, controllable metrics.
   - **Buyer equity / investors**: cash from the buyer or partners, and what they get in return.
   - **Other tools**: assumption of existing leases or equipment loans, consulting or non-compete payments, revenue share. Mention tax treatment differs and needs a CPA.
2. **Options.** Draft 2–4 structures, e.g., A) bank-heavy, B) seller-heavy, C) blended with earn-out. Use only supplied price, rates and terms; any missing term is `unknown`. Where inputs are missing, show the structure in percentages and the payment formula, not invented payments.
3. **Debt-service coverage.** For each option with full inputs: annual debt service = sum of loan payments; coverage = cash flow the buyer keeps (after manager wage if applicable) ÷ debt service. Compare to the lender's minimum (supplied or `unknown`). Run a downside case (cash flow −20%) when inputs exist.
4. **Risk view.** Buyer cash at risk, personal guarantee, collateral (home?), what happens on default, and how much margin is left for the buyer's living costs.
5. **Seller view.** Cash at close, total paid over time, risk the seller carries, and why each option might appeal to this seller type (from `output/OWNER_OUTREACH.md` if present).
6. **Proposal.** Rank the options for this buyer and say which one to take into negotiation. Label it `proposed`.

## Output Format

`output/DEAL_STRUCTURE.md`:

1. `## Inputs` — table: item | value | label.
2. `## Building Blocks` — short plain-language glossary.
3. `## Options Compared` — table: option | sources of funds | buyer cash | annual debt service | coverage | downside coverage | personal risk | seller appeal.
4. `## Downside Case`
5. `## Proposed Structure (buyer decides)`
6. `## Confirm With Professionals` — lender, CPA, attorney questions.
7. `## Open Questions`
8. The not-advice note, word for word:

> **Not financial or legal advice.** This is an educational draft based on the information supplied. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

## Quality Rules

- No invented interest rates, terms, down-payment percentages or SBA limits; describe them as "confirm with lender".
- "No money down" is never presented as free: show who carries the risk.
- Never recommend a structure whose coverage is below the lender's minimum or unknown without saying so in bold.
