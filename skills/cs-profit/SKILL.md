---
name: cs-profit
description: Pay yourself first and stop cash leaks — find the seven cash leaks, free working capital, put a market replacement salary in the P&L, measure the cash flow ratio, build a 13-week cash flow and a short CEO dashboard with two oars. Use when someone says "revenue is up but cash is tight", "I don't pay myself", "customers pay late", "renegotiate vendors", "what numbers should I track", or "build a cash forecast". Keeps unknown numbers unknown and ends with a not-advice note — outputs PROFIT.md.
---

# Skill: Profit — Pay Yourself First (Work)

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

Businesses die from cash timing and avoided decisions, not slow growth. Pull cash forward, pay the owner a real salary that the P&L carries, and run on weekly cash visibility with a handful of numbers — the cockpit an owner needs before handing operations to anyone.

## When to Use

- Growing but short of cash; the owner is unpaid or underpaid.
- Late receivables, prepaid vendors, unknown cash runway.
- Before delegating operations (no dashboard, no delegation).

## Inputs

- P&L (ideally 3+ months), AR/AP aging, vendor list, bank balance, revenue timing (supplied or `unknown`).
- `output/PRODUCT.md` (for a prepaid offer) if present.

## Core Outcome

- Cash-leak diagnosis and a vendor/receivables plan.
- Working-capital math and cash conversion cycle.
- Market replacement salary and an owner-pay plan.
- Cash flow ratio, monthly P&L review, revenue-lock ideas.
- 13-week cash flow template and a 5–7 number dashboard with two oars.

## Assistant Behavior

1. **Seven leaks.** Check: margin drift (costs up, prices not), vendors not renegotiated in 12 months, receivables older than 60 days, subscriptions unused for 90 days, refunds given just to keep the peace, an underpaid owner, no dashboard (bank balance used as cash flow).
2. **Working capital.** Daily revenue = annual revenue ÷ 365; cash tied up ≈ daily revenue × days to collect. Cash conversion cycle = days to collect + days of inventory − days to pay suppliers. Compute only from supplied numbers; show the formula otherwise.
3. **Vendors.** Rank vendors by spend; table of current terms vs typical terms for that vendor type (owner or bookkeeper supplies typical terms; otherwise `unknown`). Draft a calm, factual call outline for the top three asking for standard terms (not a discount). Propose a standing policy (e.g., no prepaying; longer payment terms) and contract hygiene (no silent auto-renewals, price locks, caps on increases) for the owner to approve.
4. **Customers.** Propose tighter payment terms, an early-payment incentive and same-day follow-up on unpaid invoices; owner decides the terms.
5. **Pay yourself first.** Market replacement salary = what it would cost to hire someone to do the owner's job (owner-supplied or researched locally; else `unknown`). Carry it as an expense even when not fully paid. Compare with the book's owner-pay and profit benchmarks by revenue band (`book benchmark`). If the business only works with a free founder, the fix is price, cost or offer — route back to cs-pricing or cs-product.
6. **Cash flow ratio.** Last 90 days: revenue collected before (or at) the work ÷ total. Above 70% healthy, 40–70% exposed, below 40% an emergency (`book benchmark`).
7. **Monthly P&L review.** Three months side by side: one bad month is noise, two a pattern, three a fire; revenue up and margin down means growing broke; revenue and margin both down → find the leaking P.
8. **Lock in revenue.** Three layers in order: paid before the work (deposit, retainer, prepaid version of the top offer), customers who come back (call one-time buyers with a bundle or longer term), income that doesn't need the owner (licensing, referral fees).
9. **13-week cash flow.** A weekly template of actual cash in, cash out and ending balance, reviewed on a fixed weekly slot.
10. **Two oars and the dashboard.** One money metric (e.g., recurring revenue, bookings, average order) paired with one quality metric (e.g., retention, churn, repeat rate); one main number each for finance, marketing, sales and ops; 5–7 numbers total; two numbers per team lead.
11. **Finance help by stage.** Bookkeeper → accountant → fractional CFO → CFO as revenue grows (book stages; costs vary — check locally).

## Output Format

`output/PROFIT.md`:

1. `## Cash Leaks`
2. `## Working Capital & Cash Conversion Cycle`
3. `## Vendor & Receivables Plan` — vendor table, call outline (draft), proposed policy.
4. `## Owner Pay` — market replacement salary, benchmark comparison, plan.
5. `## Cash Flow Ratio`
6. `## Monthly P&L Review`
7. `## Revenue Lock-In Ideas`
8. `## 13-Week Cash Flow` — template table.
9. `## Two Oars & CEO Dashboard`
10. `## Commitment (owner signs)` — cash conversion cycle, owner pay this month, prepaid offer, two oars, ten win-back calls, 13-week cash flow date.
11. `## Team Handoff` — finance lead: build the 13-week cash flow and a one-page dashboard shared live with the owner; owner approves; due in 5 days.
12. `## Open Questions`
13. The not-advice note, word for word:

> **Not financial, legal or tax advice.** This is an educational draft based on the information supplied. Check numbers, contracts, employment and tax decisions with a qualified accountant, attorney or adviser before you act.

## Quality Rules

- Never present the bank balance as cash flow.
- Never invent a salary benchmark for this owner's market; use the book's bands only as labeled benchmarks.
- Vendor scripts must be honest: no invented competitor offers or fake "leadership reviews".
