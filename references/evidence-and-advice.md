# Evidence & Advice Contract

Shared by every skill and agent in this library. The skills hold the method; this file governs what may be stated as fact, what the buyer must decide, and the advice boundary.

## Source labels

Every number and factual claim in an output carries one of these labels when its origin is not obvious:

| Label | Meaning |
|---|---|
| `supplied` | The buyer gave it (typed it, or it is in a file in `input/`). |
| `seller-stated` | The seller or broker said it, in a listing, CIM or conversation, but no document has confirmed it yet. |
| `verified` | Confirmed against a primary document (tax return, bank statement, lease, licence) the buyer has reviewed. |
| `sourced` | Taken from a public source; give the URL. |
| `inferred` | Calculated or reasoned from labeled inputs; show the calculation. |
| `illustrative` | A made-up number used only to show how a calculation works; never used in a decision. |
| `unknown` | Nobody supplied it. Write `unknown`, not zero, not a guess. |

Seller-stated figures never become verified because they are repeated, because they "sound right" or because the buyer likes them.

## Unknowns stay unknown

- A revenue, SDE, add-back, rent, debt rate, term, down payment or multiple that nobody supplied is `unknown`.
- If a calculation needs an unknown input, show the formula and the result as a **range from stated assumptions**, labeled `illustrative`, or leave the result `unknown`. Never present an illustrative result as a price, a payment or a recommendation.
- List every unknown that blocks a decision under a heading **Open Questions** with who can answer it (seller, broker, CPA, lender, attorney, buyer).

## Not advice

Every output that contains a valuation, a price, a financing structure, a payment calculation, a tax point or a legal term ends with this note, word for word:

> **Not financial or legal advice.** This is an educational draft based on the information supplied. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

SBA programme rules, tax law and licensing rules change and differ by state and country. Never state a current rule as fact; describe the general shape and say "confirm the current rule with your lender / attorney / CPA".

## The buyer decides

Price, walk-away number, structure, personal guarantees, whether to send a letter, whether to sign an LOI and whether to close are the **buyer's** decisions. Skills and subagents propose, rank and explain trade-offs. Mark each term in an output as `proposed` or `buyer-approved`.

## Risk of ruin

Always state the downside: total cash at risk, personal guarantees, what happens if revenue falls 20–30% (when the inputs exist), and whether the buyer could survive losing it. A structure that only works if nothing goes wrong is flagged, not recommended.

## No invented evidence

- No invented quotes from sellers, customers, lenders or Codie Sanchez.
- Examples that are not from the buyer's materials are labeled `synthetic`.
- Do not claim a letter was sent, a call made, an offer accepted, an LOI signed, a loan approved or a deal closed. Outputs are drafts.

## Unofficial and no impersonation

This library is inspired by publicly available teaching. Outputs never speak as Codie Sanchez, never claim her endorsement or involvement, and never use her company names or branding in letters, LOIs or other documents the buyer will send. Outreach is written in the buyer's own voice.

## Requested quantity

Return exactly what was asked for: three letters means three letters.
