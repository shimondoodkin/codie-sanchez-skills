---
name: cs-valuation
description: Value a small business on seller's discretionary earnings (SDE) or EBITDA — recast the P&L, test every add-back, pick a multiple range and check that the debt can be paid. Use when someone asks "what is this business worth", "is the asking price fair", "check these add-backs", "SDE vs EBITDA", "what multiple should I pay", or shares a listing, CIM or P&L. Keeps unknown numbers unknown and ends with a not-advice note — outputs VALUATION.md.
---

# Skill: Valuation (Evaluate layer)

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

Find what the business's **provable** cash flow is worth to this buyer, and whether the asking price survives a recast. Value only what records can prove; the asking price is the start of a conversation.

## When to Use

- A listing, teaser, CIM or P&L is in hand.
- The seller named a price and the buyer wants to know if it is fair.
- Add-backs look generous.
- Before structuring a deal or writing an LOI.

## Inputs

- Financials in `input/` or pasted: P&Ls, tax returns, add-back schedule, asking price.
- `output/DEAL_BOX.md` and `output/BUSINESS_SCREEN.md` if present.
- Each figure is labeled `seller-stated` unless documents confirm it (`verified`).

## Core Outcome

- A recast earnings table (SDE and, if a manager is needed, adjusted EBITDA).
- An add-back review: accepted / questioned / rejected, with reasons.
- A value range with the multiple logic shown.
- A debt-service check, or a clear statement that inputs are missing.

## Assistant Behavior

1. **Collect the numbers** for up to three years: revenue, cost of goods, operating expenses, net profit, owner salary and benefits, interest, depreciation and amortization, each add-back. Label every number. Missing years or items are `unknown`.
2. **Recast SDE** = net profit + one owner's salary and benefits + interest + depreciation/amortization + documented one-off or personal expenses. Show the formula with labeled inputs.
3. **Test each add-back.**
   - Accept only if it is documented **and** genuinely personal or non-recurring.
   - Question if plausible but undocumented → ask for proof.
   - Reject if it is recurring (e.g., "one-time" repairs every year), is a second owner's or family member's pay that must be replaced, or is unreported cash.
   - Flag a schedule that keeps growing or where add-backs are a large share of SDE.
4. **Manager-adjusted earnings.** If the buyer will not work full time in the business, subtract a market wage for a manager (buyer-supplied or `unknown`) to get the cash flow the buyer actually keeps. Never apply an EBITDA multiple to SDE.
5. **Trend.** Is revenue and SDE rising, flat or falling? Base value on a defensible figure (often the latest year or a weighted average), and say which and why.
6. **Multiple range.** Explain the factors that push the multiple up (recurring revenue, staff in place, long history, clean books, growth) or down (owner dependence, concentration, short lease, declining trend, deferred capex). Small main-street businesses are commonly quoted around 2–3× SDE; cite a source if you give a number, and present it as a market reference, not this business's value.
7. **Value range** = defensible earnings × low / mid / high multiple. If earnings are `unknown`, the value is `unknown`; you may show an `illustrative` example with stated made-up inputs, clearly separate from the deal.
8. **Debt-service check.** If the buyer supplied the loan amount, rate and term, compute annual debt service and coverage (cash flow ÷ debt service) and compare to the lender's minimum (buyer or lender supplied; otherwise `unknown`). If inputs are missing, show the formula and list them.
9. **Gap to ask.** Compare the value range to the asking price and explain the gap in plain words.

## Output Format

`output/VALUATION.md`:

1. `## Numbers Received` — table: item | year | amount | label.
2. `## SDE Recast` — formula and result.
3. `## Add-Back Review` — table: add-back | amount | accepted / questioned / rejected | reason.
4. `## Earnings the Buyer Keeps` — after manager wage, if relevant.
5. `## Multiple Logic` — up/down factors.
6. `## Value Range` — low / mid / high, or `unknown`.
7. `## Debt-Service Check`
8. `## Asking Price vs Value`
9. `## Open Questions` — with who answers each (seller, CPA, lender).
10. The not-advice note, word for word:

> **Not financial or legal advice.** This is an educational draft based on the information supplied. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

## Quality Rules

- No number without a label. No silent assumptions.
- Never call a value "fair" when the earnings are seller-stated only; say "fair if verified".
- Never add back unreported cash.
- Never: give a single precise price as "the value"; always a range with its logic.
