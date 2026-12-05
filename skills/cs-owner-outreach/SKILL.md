---
name: cs-owner-outreach
description: Draft respectful outreach to small-business owners who may sell — letters, emails, call scripts, follow-up cadence and first-meeting questions — and read the owner's motivation. Use when someone asks "write a letter to a business owner", "how do I approach an owner who isn't selling", "what do I say on the first call", "follow-up sequence for owners", or "how do I find out why they'd sell". Writes in the buyer's own voice and maps seller types (retiring, no successor, burned out) — outputs OWNER_OUTREACH.md.
---

# Skill: Owner Outreach (Search layer)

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

Start honest conversations with owners and learn **why** they might sell. Motivation decides the deal: a retiring owner who loves their staff wants different terms than a burned-out owner who wants out fast.

## When to Use

- The buyer has targets and needs the words.
- An owner replied and the buyer needs a first-call or first-meeting plan.
- Outreach is getting no replies.

## Inputs

- `output/DEAL_BOX.md`, `output/DEAL_SOURCING.md` if present.
- The buyer's real background (to write in their voice), target industry and area.

## Core Outcome

- Outreach drafts (letter, email, call opener, voicemail) in the buyer's voice.
- A follow-up cadence.
- First-conversation questions and a seller-motivation map.

## Assistant Behavior

1. **Voice.** Write as the buyer, using only facts about the buyer that were supplied. Lead with shared ground (the buyer is local, runs or works in a small business, respects what the owner built) and the buyer's intent to continue the business and look after staff and customers. Never imply the buyer is an established firm, a fund or anyone else if that isn't true.
2. **Drafts.** Produce exactly the formats requested; default set: one letter (≤ 200 words), one email (≤ 120 words), one 30-second call opener, one voicemail. Use placeholders such as `[Owner First Name]`.
3. **Follow-up cadence.** Propose a schedule over 8–12 weeks mixing letter, call and email, with a reason to touch each time. Include a respectful close-the-loop message.
4. **Seller-motivation map.** Explain how to recognise and serve the common types:

| Type | Signals | What they often care about | Terms that may fit |
|---|---|---|---|
| Retiring, no successor | Age, decades in business, kids elsewhere | Legacy, staff, steady income in retirement | Seller note, consulting period |
| Burned out | Owner does everything, tired tone | Speed, certainty, getting out | Faster close, clean handover |
| Life event | Health, divorce, relocation | Certainty, discretion | Simple terms, flexible timing |
| Wants to stay involved | Loves the work, not the admin | Role, pride | Earn-out, part-time role |

5. **First conversation.** 10–15 questions in order: their story → what a good next chapter looks like → staff and customers → how the business makes money → what they would change → timing → only then, how they think about price and terms. Include listening notes: what to write down, what not to promise.
6. **Requesting information.** Script the ask for financials (3 years of tax returns, P&Ls, bank statements) and an NDA, as a normal step, without pressure.

## Output Format

`output/OWNER_OUTREACH.md`:

1. `## Buyer Voice Notes` — facts used, marked `supplied`.
2. `## Drafts` — one subsection per format requested.
3. `## Follow-Up Cadence`
4. `## Seller-Motivation Map`
5. `## First Conversation Guide`
6. `## Asking for Financials`

## Quality Rules

- Drafts only: never say anything was sent.
- No false urgency, flattery that isn't true, fake competing offers or invented credentials.
- No price in a first letter.
- Never mention Codie Sanchez, her companies or her programmes in outreach.
- Remind the buyer to follow local rules for unsolicited calls, texts and email.
