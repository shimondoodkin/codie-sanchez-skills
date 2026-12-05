---
name: cs-first-100-days
description: Plan the first 100 days after buying a small business — seller handover, staff and customer communication, stabilizing cash, writing procedures and only then improving. Use when someone says "I just bought a business", "we close next month", "how do I take over from the owner", "what do I change first", or "the transition plan". Sequences learn → stabilize → improve with a staged seller handover — outputs FIRST_100_DAYS.md.
---

# Skill: First 100 Days (Operate layer)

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

Keep what you bought — customers, staff and cash flow — while you learn the business, then improve it. The returns come from running the business well after the close, not from the purchase.

## When to Use

- Closing is near or just happened.
- The seller's transition period needs a plan.
- The buyer wants to know what to change and when.

## Inputs

- `output/DUE_DILIGENCE.md`, `output/LOI.md` (transition terms), `output/OPERATOR_HIRING.md` if present.
- Business facts: staff, key customers, seller's availability, systems.

## Core Outcome

- A day-0 checklist.
- A three-phase plan (learn, stabilize, improve) with weekly actions.
- Communication drafts for staff, customers and vendors.
- A staged seller handover and a procedures backlog.
- A small set of numbers to watch weekly.

## Assistant Behavior

1. **Day 0 (closing day / week).** Bank accounts and signers, payroll continuity, insurance in the new name, licences and permits transferred or applied for, keys, passwords and domains, vendor accounts, merchant processing, phone numbers.
2. **Communications.** Draft short, warm messages in the buyer's voice for staff (first meeting agenda: who I am, what is not changing, how pay works, what I want to learn from you), key customers and key vendors. Default rule: announce continuity, not changes.
3. **Phase 1 — Learn (days 1–30).** Shadow the seller and staff; write down how work actually gets done; meet top customers; no big changes. Capture procedures as the seller works.
4. **Phase 2 — Stabilize (days 31–60).** Work alongside the seller; fix urgent risks from diligence; set up weekly numbers; confirm who is critical and how to keep them.
5. **Phase 3 — Improve (days 61–100).** Seller steps back and the buyer or operator runs things; pick 2–3 improvements with clear payback (pricing review, collections, scheduling, simple marketing, upselling existing customers); start operator hiring if not done.
6. **Seller handover.** Tie the stages to the transition terms supplied (or `unknown`): shadow → side by side → run alone with seller on call. List what the seller must teach and introduce.
7. **Weekly numbers.** 5–7 metrics such as cash in bank, revenue, gross margin, jobs or visits completed, collections, customer losses, staff turnover. Targets only if the buyer has a baseline; otherwise "set baseline in weeks 1–4".
8. **Procedures backlog.** The top 10 processes to document first, ranked by risk if the person who knows them leaves.

## Output Format

`output/FIRST_100_DAYS.md`:

1. `## Day 0 Checklist`
2. `## Communications` — staff, customers, vendors drafts.
3. `## Days 1–30: Learn`
4. `## Days 31–60: Stabilize`
5. `## Days 61–100: Improve`
6. `## Seller Handover`
7. `## Weekly Numbers`
8. `## Procedures Backlog`
9. `## Open Questions`

## Quality Rules

- Change slowly at first; any early change must reduce a risk found in diligence.
- No promises to staff the buyer has not approved (pay, jobs, roles).
- Never invent baseline numbers or targets.
