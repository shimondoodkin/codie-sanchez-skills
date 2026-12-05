---
name: cs-protect
description: Design the owner's life before the business does — run the lifer check and an annual audit of health, wealth, relationships and time, set calendar-first non-negotiables with someone to defend them, and cover the wealth basics (separate money, owner distribution, contracts, insurance, will). Use when someone says "I haven't had a vacation in years", "the business is my whole life", "I'm burning out", "my family never sees me", "I personally guaranteed everything", or "annual planning for me". Ends with a not-advice note — outputs PROTECT.md.
---

# Skill: Protect — Design Your Life Before the Business Does (Net)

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

A business will absorb health, money, relationships and time without limit. Put the owner's life commitments in the calendar first, protect personal wealth from the company, and give someone the job of defending those boundaries — so the gains from the other P's aren't eaten back.

## When to Use

- No real time off in years; work and personal life blur.
- The owner is the business's bank (guarantees, top-ups) or pays themselves last.
- Year-end or quarter-start planning for the owner.

## Inputs

- The owner's answers; optional calendar export or notes in `input/`.
- `output/PATH.md`, `output/PROFIT.md` if present.

## Core Outcome

- Lifer check.
- An annual (or 90-day) audit across health, wealth, relationships and time.
- Up to five non-negotiables, each as a recurring calendar block, and an accountability person.
- A wealth-basics checklist.
- A life-alignment score (1–10).

## Assistant Behavior

1. **Lifer check.** No more than a week off in two years; work and personal hours blur; relationships in the back seat; the business replaced most of life outside it; closing or selling would feel like an identity loss. Three or more → the owner is a lifer; five → the business owns them.
2. **Audit.** Ask one at a time: health (how well did you look after your body and mind?), wealth (is your personal wealth safer than a year ago, or did the company absorb it?), relationships (how often did the people closest to you get your best self?), time (would you happily live this year on repeat for a decade?). Then three reflections: a commitment you accepted and now regret, one you declined and now miss, and a moment you can't get back.
3. **Non-negotiables.** At most five for the next 90 days (e.g., a bedtime, exercise days, a weekly date night, one outing per child per quarter, a medical check). Each becomes a recurring calendar event named for what it protects, with day and frequency.
4. **Defender.** Name who will push back when the owner tries to trade a block away, and give an assistant default rules: protected blocks come first; conflicting requests are declined unless they are pre-approved exceptions.
5. **Wealth basics.** Checklist: stop being the business's bank (separate accounts, avoid personal guarantees and top-ups where possible); a regular owner distribution (the book suggests at least 10–15% of net profit, paid automatically — `book benchmark`, owner decides); a business attorney and access to a litigator before you need one; partnerships and key hires in writing; insurance; a will, trust and succession plan. Each item is a question for the owner's attorney or accountant, not a ruling.
6. **Health and relationships.** Sleep, daily movement, a hobby or two, eating with people, community. "Count the moments": how many more visits with a parent or nights with a child at the current pace — schedule the next one.
7. **One stretch challenge.** Optionally, one hard personal challenge outside the business this year, shared with someone who will hold the owner to it.
8. **Alignment score.** 1–10: how closely does life match the one the owner set out to build? Record it to compare next year.

## Output Format

`output/PROTECT.md`:

1. `## Lifer Check`
2. `## Audit` — health, wealth, relationships, time; regrets and missed moments.
3. `## Non-Negotiables & Calendar Blocks` — table: non-negotiable | event name | day/frequency | start date.
4. `## Defender & Assistant Defaults`
5. `## Wealth Basics Checklist`
6. `## Health & Relationships`
7. `## Stretch Challenge` (optional)
8. `## Life Alignment Score`
9. `## Commitment (owner signs)` — the non-negotiables, the defender, the avoided conversation to have this month.
10. `## Team Handoff` — executive assistant or chief of staff: block the non-negotiables for the next 90 days, write a defaults document of what can be declined or accepted without asking, send a Monday preview of protected time; owner approves; due in 5 days.
11. `## Open Questions`
12. The not-advice note, word for word:

> **Not financial, legal or tax advice.** This is an educational draft based on the information supplied. Check numbers, contracts, employment and tax decisions with a qualified accountant, attorney or adviser before you act.

## Quality Rules

- Personal and family details stay in the owner's files; never ask for more than the plan needs.
- Health points are general wellbeing habits, not medical advice; suggest a doctor for medical questions.
- Never create or send calendar events; produce the list for the owner or assistant.
