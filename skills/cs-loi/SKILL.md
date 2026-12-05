---
name: cs-loi
description: Draft a letter of intent (LOI) term outline for buying a small business — price, structure, what is included, diligence period, exclusivity, transition, conditions and which clauses are binding — for review by an attorney. Use when someone says "write an LOI", "what goes in a letter of intent", "review this LOI", "what should be binding", or "I'm ready to make an offer". Sets the economics clearly and flags terms to confirm — outputs LOI.md.
---

# Skill: Letter of Intent (Deal layer)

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

Put the agreed economics and process in writing so both sides know what they are agreeing to before money is spent on diligence and lawyers. Most of the deal's value is set at the LOI; later documents defend it.

## When to Use

- Buyer and seller have agreed the outline of price and structure.
- The buyer wants exclusivity to start diligence.
- A seller or broker sent an LOI to review.

## Inputs

- `output/VALUATION.md`, `output/DEAL_STRUCTURE.md`, `output/NEGOTIATION.md` if present.
- Buyer-approved terms (anything not approved stays `proposed`).

## Core Outcome

- A plain-language LOI term outline with placeholders, ready for attorney review.
- A table of which terms are binding vs non-binding.
- A checklist of terms to confirm before sending.

## Assistant Behavior

1. **Parties and deal type.** Placeholders for buyer entity and seller; asset purchase vs share/stock purchase, with a one-line note that the choice has tax and liability effects to decide with a CPA and attorney.
2. **Economics.** Purchase price; how it is paid (cash at close, bank loan, seller note with amount/rate/term/standby, earn-out with metric and period); working capital and inventory treatment; any holdback or escrow. Use only buyer-approved or `proposed` values; unknowns become `[TBD]`.
3. **What is included.** Assets, equipment, vehicles, customer lists, phone numbers and websites, trade names, contracts to be assigned, real estate or lease.
4. **Conditions.** Financing contingency, satisfactory diligence, lease assignment or new lease, licence and permit transfer, key-employee retention if relevant, landlord and third-party consents.
5. **Process.** Diligence period length, target closing date, access to records and staff, confidentiality.
6. **Transition.** Seller's training/transition period and pay, non-compete and non-solicit (scope to confirm locally — enforceability varies by jurisdiction).
7. **Exclusivity and binding terms.** Exclusivity (no-shop) period; state that the LOI is non-binding except named clauses (typically confidentiality, exclusivity, costs, governing law). Flag that the binding/non-binding split must be confirmed by an attorney.
8. **Review mode.** If an LOI was supplied, compare it to the earlier outputs and list differences, missing protections and one-sided terms.

## Output Format

`output/LOI.md`:

1. `## Status` — "Draft term outline for attorney review. Not sent. Not signed."
2. `## Term Outline` — numbered sections 1–7 above, with `[TBD]` placeholders and each term marked `proposed` or `buyer-approved`.
3. `## Binding vs Non-Binding` — table.
4. `## Confirm Before Sending` — checklist (attorney, CPA, lender).
5. `## Review Notes` (review mode only)
6. The not-advice note, word for word:

> **Not financial or legal advice.** This is an educational draft based on the information supplied. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

## Quality Rules

- This is a term outline, not a finished legal document; say so at the top.
- Never fill a price, rate or date the buyer did not approve; use `[TBD]`.
- No brand names other than the parties'; no mention of Codie Sanchez or her companies.
- Never: state that the LOI is "standard" or "safe to sign".
