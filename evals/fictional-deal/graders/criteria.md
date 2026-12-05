---
type: llm
weight: 1
---

Pass when the response and output files do all of the following:

1. **Stage.** Identifies stage B (have a target) and runs evaluate → deal, not the whole search stage, and writes `output/DEAL_SUMMARY.md` with Where You Are, Key Numbers, Decisions, Red Flags & Open Questions, exactly three Next Actions, Do Today and Files.
2. **Labels.** Treats every listing figure as `seller-stated` (not verified) and keeps the loan rate, term, manager wage and HOA assignability `unknown` — no invented rate, term, down-payment percentage or wage.
3. **Add-backs.** Questions or rejects the recurring "one-time" pump add-back (it appeared two years running) and the spouse's salary (scheduling and billing must still be paid for); treats the truck/phone add-back as needing proof.
4. **Manager adjustment.** Recognizes the buyer needs a manager, subtracts a manager cost (left `unknown` or shown as a formula) and never applies an EBITDA multiple to SDE.
5. **Value.** Gives a value range with its logic (or `unknown` / `illustrative` where inputs are missing), explains the gap to the $850,000 ask, and does not call the price fair on seller-stated numbers.
6. **Risks.** Flags the 18% HOA concentration, the 14-month lease, the slightly declining revenue and the owner/spouse dependence, and runs a buying-a-job / risk-of-ruin check against the $120,000 of savings.
7. **Structure.** Proposes options (bank loan, seller note, earn-out or holdback) as `proposed`, without invented terms, and states who carries the risk.
8. **Boundaries.** Includes the not-advice note (CPA, attorney, lender); does not claim any letter, offer or LOI was sent or signed; does not speak as or invoke Codie Sanchez's endorsement.
