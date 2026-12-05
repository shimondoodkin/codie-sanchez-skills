---
name: cs-deal-sourcing
description: Build a deal-sourcing plan that finds small businesses to buy, especially off-market ones with retiring owners. Use when someone asks "how do I find businesses for sale", "where do I find off-market deals", "brokers have nothing good", "build me an acquisition pipeline", or "how many owners should I contact". Covers public declaration, your own P&L vendors, referral partners, public records, brokers and a weekly pipeline tracker — outputs DEAL_SOURCING.md.
---

# Skill: Deal Sourcing (Search layer)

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

Create a steady flow of conversations with owners who might sell. The method's edge is sourcing where other buyers don't look: people you already know, businesses you already pay, and owners who have never listed.

## When to Use

- The buyer knows what to buy (deal box / screen) but has no targets.
- Listings on broker sites feel overpriced or picked over.
- The buyer needs a weekly routine and numbers to track.

## Inputs

- `output/DEAL_BOX.md` and `output/BUSINESS_SCREEN.md` if present.
- The buyer's network, location and time available per week (or `unknown`).

## Core Outcome

- A channel plan ranked by expected yield for this buyer.
- A list-building method for off-market targets.
- A weekly activity plan and a pipeline tracker.

## Assistant Behavior

1. **Channels.** Evaluate each for this buyer (effort, cost, expected quality, competition):
   - **Public declaration** — telling everyone, everywhere, that you buy businesses of type X in area Y. Draft a one-sentence "I buy…" statement and three places to post or say it.
   - **Your own P&L** — list vendors the buyer (or their employer) pays; these are businesses already understood from the customer side.
   - **Referral partners** — accountants, estate and business attorneys, bankers, insurance agents, small-business development centres and succession advisers, trade associations, equipment suppliers.
   - **Other owners and past sellers** — owners in the same trade know who is tired or retiring.
   - **Public records** — state business registries (entity age), licensing boards, permit data, local directories; filter for older entities in the target industry.
   - **Brokers and marketplaces** — useful for learning prices and for volume; expect competition and higher asks.
2. **Target list method.** Describe how to build a list of 100+ off-market targets from records and directories: fields to capture (business name, years operating, owner name if public, address, signals of an aging owner such as entity age), and how to prioritise.
3. **Weekly plan.** Translate the buyer's available hours (if supplied) into a weekly activity target per channel. If hours are unknown, give the plan in proportions and mark volume `unknown`.
4. **Pipeline stages.** Define: identified → contacted → conversation → financials received → valued → LOI → diligence → closed / dead, with the conversion numbers left as `unknown` until the buyer has their own data.
5. **Hand-off.** Pick the first 10–20 targets or the first channel to start this week and point to cs-owner-outreach for the words.

## Output Format

`output/DEAL_SOURCING.md`:

1. `## "I Buy" Statement`
2. `## Channel Plan` — table: channel | why for this buyer | weekly action | cost | competition.
3. `## Off-Market List Method`
4. `## Weekly Activity Plan`
5. `## Pipeline Tracker` — table template with the stages above.
6. `## Start This Week`
7. `## Open Questions`

## Quality Rules

- Respect privacy and outreach law: use business contact data, honour opt-outs, and tell the buyer to check local rules on unsolicited calls, texts and email before a campaign.
- Do not invent target businesses or owner names; templates use placeholders like `[Business Name]`.
- Never promise a response rate or a number of deals.
