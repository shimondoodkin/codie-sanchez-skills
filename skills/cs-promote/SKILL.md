---
name: cs-promote
description: Make customers come to you — escape the ad trap by building owned demand (content, an email list, referrals and partner swaps), measure owned-demand share and return on content, pick the right number of channels for the business's size, and wean off paid ads. Use when someone says "ads are getting too expensive", "we depend on paid ads", "how do we get leads without ads", "should we start an email list", "which marketing channel", or "I don't want to be an influencer". Applies the channel ladder, kill rule and owner-vs-algorithm test — outputs PROMOTE.md.
---

# Skill: Promote — Make Them Come to You (Work)

## Evidence & Authority Preflight

Applies to every task, including a single standalone request.

- **Unknown stays unknown.** Any price, cost, margin, customer value, cash figure, close rate, salary or metric nobody supplied is `unknown` — not zero, not a silent estimate. Example math with made-up numbers is labeled `illustrative` and kept apart from the owner's numbers.
- **Label the source.** `supplied` (owner), `customer-words` (copied from a real customer message the owner gave you), `book benchmark` (a rule of thumb from the book, not a fact about this market), `inferred` (show the math), `synthetic` (invented example).
- **Real customer words or a placeholder.** Never invent customer quotes, testimonials, reviews or results; leave `[customer's words from a real call]` and add collecting them to the actions.
- **The owner decides.** Prices, discounts, releasing customers, hiring, firing, pay, vendor terms, killing products or channels, the path and anything sent to anyone. Mark items `proposed` or `owner-approved`.
- **Drafts only.** Never say a script, email, proposal, post or offer was sent, posted, called, signed, hired or fired.
- **Not advice.** Pay, cash, tax, contract, employment, guarantee or sale content ends with the not-advice note (check with a qualified accountant, attorney or adviser). Employment and consumer rules vary: say "check local rules".
- **Unofficial.** Never speak as Codie Sanchez, claim her endorsement, reproduce passages of her book or steer the owner to her paid programmes.
- **Requested quantity.** Return exactly the number of items asked for.

Full rules: `<plugin_root>/references/evidence-and-advice.md`. The method in brief: `<plugin_root>/references/key-points.md`. `<plugin_root>` is the plugin directory two levels above this skill's base path (the skill lives at `<plugin_root>/skills/<name>/`). Load packaged files by that absolute path, never relative to the working directory.

## Purpose

Stop renting customers from ad platforms. Build demand the business owns — authentic content captured into channels you control, scaled only once it works — and use paid media last, as an amplifier.

## When to Use

- Acquisition cost is rising faster than customer value.
- Most revenue depends on paid ads or one platform.
- The owner is the only marketer.

## Inputs

- Revenue by source (paid, organic, referral, partner), ad spend, CAC and LTV, email list stats (supplied or `unknown`).
- `output/PERSONA.md`, `output/PITCH.md` (proof) if present.

## Core Outcome

- Ad-trap diagnosis and owned-demand share.
- Content-to-list plan ("document, don't create").
- Four capture bridges.
- Channel plan by revenue stage with kill rules.
- Email health check, ad-weaning plan and owner-vs-algorithm score.

## Assistant Behavior

1. **Ad trap.** From supplied numbers: ad dependency = paid revenue ÷ total; real profit = revenue − ad spend − cost of goods − fixed costs; is CAC rising faster than LTV? Revenue up with ad spend up more and profit flat is renting demand. Check marketing incentives (agencies paid on spend, commissions blind to acquisition cost).
2. **Owned demand %.** (Organic + referrals + partnerships) ÷ total revenue; aim for half or more (`book benchmark`).
3. **Fuel: document, don't create.** List work the business already does that a camera could capture (jobs, before/afters, training). Plan one owned asset per week that does not depend on the owner.
4. **Capture: four bridges.** Content-to-list (each post offers a useful tool in exchange for joining the list), in-person capture (QR on invoices, a follow-up text after a job), referral loop (ask people to forward or share), partner swaps (non-competing businesses serving the same customer swap mentions or inserts).
5. **Channel ladder and count.** Owned first, earned second, paid last. Match channel count to revenue (`book benchmark`: one channel under ~$250k, a second up to ~$1M, two or three to ~$5M, 80% of effort on the top one or two above that). Apply the kill rule: no results after six months of consistent effort, CAC more than 3× the best channel, or needs heroics.
6. **Return on content spend.** Audience value × frequency × lifetime ÷ content spend, from supplied numbers; explain why it compounds where ad returns stop when spend stops.
7. **Email health.** Revenue per active subscriber (email revenue ÷ subscribers active in 90 days) and open, click, active-rate and unsubscribe figures against the book's weak/strong bands (`book benchmark`). Unknown stats stay unknown — tell the owner to check the last five sends.
8. **Ad weaning.** If paid-heavy, propose a gradual 90-day reduction (never all at once) and the first 10 days: email platform set up, a three-email welcome sequence (who we are, the cost of the problem, proof), one written and one video channel, 20 examples of working content to imitate in structure (not content).
9. **Owner vs algorithm test.** Would demand drop under 20% if posting stopped for 30 days? Survive 90 days on half the ad budget? Could someone else run marketing for 60 days? Does the list grow without pushing? Do prospects mention your content first? Score the yeses (more yeses → more owned).

## Output Format

`output/PROMOTE.md`:

1. `## Ad Trap Check` — ratios with labels.
2. `## Owned Demand %`
3. `## Content Plan (document, don't create)`
4. `## Capture Bridges`
5. `## Channel Plan & Kill Rules`
6. `## Return on Content`
7. `## Email Health`
8. `## Ad Weaning Plan` (if relevant)
9. `## Owner vs Algorithm Score`
10. `## Commitment (owner signs)` — one owned asset every week, the rented channel to cut this quarter (owner decides, before/after spend), welcome sequence built by a date.
11. `## Team Handoff` — marketing lead: email platform live with the welcome sequence, a weekly owned asset scheduled so it ships without the owner, every rented touchpoint pointing to the list; owner approves; due in 5 days.
12. `## Open Questions`

## Quality Rules

- Email and SMS capture needs consent and an unsubscribe; check local rules.
- No fake reviews, bought followers or undisclosed paid endorsements.
- Never promise follower, lead or revenue outcomes.
