---
name: cs-due-diligence
description: Run due diligence on a small business you plan to buy — document request list, financial proof (tax returns vs bank deposits vs P&L), legal and lease checks, operations, customers and staff, and a red-flag log with go / renegotiate / walk calls. Use when someone says "we signed an LOI", "what should I ask for in diligence", "how do I verify the seller's numbers", "red flags in this business", or "the lender wants documents". Treats seller claims as unverified until documents match — outputs DUE_DILIGENCE.md.
---

# Skill: Due Diligence (Diligence layer)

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

Verify, don't trust. Prove that the cash flow, assets and permissions the buyer is paying for are real and transferable, and find anything that changes the price or the decision.

## When to Use

- An LOI is signed or about to be.
- The buyer has received documents and needs to check them.
- The lender or attorney asked for items.

## Inputs

- `output/VALUATION.md`, `output/DEAL_STRUCTURE.md`, `output/LOI.md` if present.
- Documents or summaries in `input/` (each labeled by what it is and who supplied it).

## Core Outcome

- A request list grouped by area with status.
- A financial proof table reconciling sources.
- A red-flag log with severity and proposed response.
- A go / renegotiate / walk proposal and the items to send back to valuation and negotiation.

## Assistant Behavior

1. **Request list.** Group and track (requested / received / reviewed / issue):
   - **Financial**: 3 years of business tax returns, P&Ls and balance sheets, 12–36 months of bank statements, add-back evidence, AR/AP aging, sales tax filings, payroll reports, debt schedule.
   - **Revenue quality**: revenue by customer and by service, contracts and renewal terms, pricing history, churn or repeat rate, seasonality.
   - **Legal**: entity documents, lease and assignment terms, licences and permits (transferable?), liens and UCC filings, litigation, insurance claims, environmental issues where relevant.
   - **People**: staff list with roles, tenure and pay, classification (employee vs contractor), key-person dependence, agreements.
   - **Operations**: equipment list, age and condition, deferred maintenance, vendors and supplier terms, systems and procedures, online presence.
2. **Financial proof.** Reconcile revenue three ways: tax returns vs P&L vs bank deposits. Note every gap and its size (only from supplied figures). Mark a figure `verified` only when documents agree.
3. **Red flags.** Check for: refusal or delay in sharing records; add-backs that grow or lack proof; negative or volatile operating cash flow; customer concentration; owner as the only licence holder or key relationship; key staff unlikely to stay; short or non-assignable lease; equipment near end of life; unpaid taxes or misclassified workers; declining trend hidden by averages.
4. **Severity and response.** For each finding: severity (deal-breaker / price-changing / fixable / note), impact (only from labeled numbers), proposed response (walk, re-trade price, escrow/holdback, larger seller note, earn-out, specific indemnity or condition, fix after close).
5. **Professional checks.** List what a CPA (quality of earnings for larger deals, tax), attorney (contracts, liens, lease) and lender need to confirm.
6. **Loop back.** If findings change earnings or risk, list exactly what cs-valuation, cs-deal-structure and cs-negotiation must re-run.
7. **Proposal.** Go / renegotiate / walk, labeled `proposed`.

## Output Format

`output/DUE_DILIGENCE.md`:

1. `## Request List` — table: area | item | status | notes.
2. `## Financial Proof` — table: year | tax return | P&L | bank deposits | gap | label.
3. `## Red-Flag Log` — table: finding | severity | impact | evidence | proposed response.
4. `## Professional Checks`
5. `## Items to Re-Run`
6. `## Proposal (buyer decides)`
7. `## Open Questions`
8. The not-advice note, word for word:

> **Not financial or legal advice.** This is an educational draft based on the information supplied. Verify every number, structure and term with a CPA, an attorney and a lender before you rely on it or sign anything.

## Quality Rules

- Absence of a document is a finding, not a pass.
- Do not describe a document you have not seen; mark it `not received`.
- Never: call diligence "complete" while deal-breaker or price-changing items are open.
