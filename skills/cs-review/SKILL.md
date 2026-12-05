---
name: cs-review
description: Run a data-driven checklist review of the business across one P, several P's or all twelve — evaluate each check as pass, fail, watch or unknown, report exactly which data is missing or stale and who should supply it, and remember open issues between cycles in a ledger. Use when someone says "review the business", "run the weekly / monthly / quarterly review", "check our numbers", "what data do you need", "audit pricing and profit", "what's due this week", or when run on a schedule. Draws up data requests and a watchlist so each cycle asks for what is still missing — outputs REVIEW.md.
---

# Skill: Review — Checklist, Data and Memory (Operate the loop)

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

Turn the twelve P's into a recurring checkup that runs on data, not opinions. Each run evaluates the checks that are in scope, says plainly which data is missing, and keeps a ledger so the next run remembers what failed, what was promised and what still needs to be collected. The book's rhythm — weekly cash and sales numbers, a monthly scoreboard, a quarterly rescore — becomes a repeatable process an agent or a person can run.

## When to Use

- A weekly, monthly or quarterly review (manual or scheduled).
- "Check pricing and profit" or any subset of P's.
- "What data do you need from us?"
- Before `cs-owner-score` on a rescore, to base answers on numbers.

## Inputs

- `<plugin_root>/references/checklist.md` — benchmarks, the data catalog (D01–D42) and the checks per P.
- `<workspace_root>/input/DATA.md` — the owner's data sheet (created from `<plugin_root>/skills/cs-review/references/data-sheet-template.md` if missing). Other files in `input/` (P&L exports, reports) may also hold data.
- The latest P outputs in `output/` (e.g., PROFIT.md, PROBLEM.md, OWNER_PLAN.md) for commitments, due dates and statements some checks accept as evidence.
- The ledger in `<workspace_root>/output/ledger/` from earlier runs.

## Definitions

Apply these exactly; they make two runs on the same data give the same answer.

**Review date.** Today's date, unless the owner names another. "Last 7 days" means the 7 days ending on the review date; a value as-of any day in that span counts. "This quarter" means the 90 days ending on the review date.

**Due.** A check is due when it has never been evaluated, or when at least 7 days (W), 28 days (M) or 84 days (Q) have passed since its last evaluation. A check whose last result was **unknown** is due again after 7 days (W) or 28 days (M and Q), or at once when any of its data items has a newer as-of date than that evaluation. Scope `due` on a first run therefore means every check. An explicit scope (`all`, or named P's) evaluates those checks whether due or not.

**Data status.** Each data item a check needs is exactly one of:

| Status | Meaning |
|---|---|
| present | a value with an as-of date within its window: W 10 days, M 35 days, Q 100 days before the review date |
| partial | some of the item's parts are present, others missing (e.g., owner pay given, replacement salary not) |
| stale | a value whose as-of date is outside its window, or no as-of date at all |
| missing | no value anywhere |
| not tracked | the owner wrote `not tracked`; never requested again |

**Key value.** The first quantity the pass rule names (PFT-2: over-60 receivables as % of revenue; PFT-4: days since the forecast update). Other parts are shown beside it but do not drive watch.

**Check result.**

- **fail** — any part of the rule fails on present data. Present data can prove a fail even when other items are missing or partial (pay of 0 fails PFT-3 whatever the salary; a 40% largest customer fails PRE-1 whatever else is unknown). Say which part decided it.
- **pass** — every part of the rule is met on present data.
- **watch** — (a) the rule names a pass threshold and a separate fail threshold and the key value lies between them (PFT-1 40–70%, PFT-2 5–10%, PRC-2 10–25%, PRM-4); or (b) it passes but the key value is within 10% of the threshold, measured relative to the threshold (25% threshold → watch from 22.5%); or (c) it passes but the key value worsened versus the previous value in `CHECKS.md`. A qualitative rule is watch only under (c).
- **baseline** — a part marked (trend) has no previous reading and nothing else in the rule fails. Record the value; judge it next time.
- **unknown** — nothing present proves a fail, and a needed item is missing, stale, not tracked or partial.

**Who to ask.** The `Supplied by` column in `DATA.md` (the person who last supplied the item) first; otherwise the first role in `Usually from`. On the first run ask the owner once who holds each role and record the answer under `## People` in the watchlist; in a small firm one person often holds several roles. Group requests by person. For "customer conversations" ask the owner or sales lead to collect the answer from 3 customers.

**Missing counter.** Per data item: +1 on each run where an in-scope check needed it and it was missing, stale or partial; unchanged on a run that did not need it; reset to 0 whenever the item is present, needed or not. At 2 or more the item is **escalated**.

**Requests.** `DATA_REQUEST.md` lists the items needed by this run's checks that are missing, stale or partial, plus every escalated item. Mark each **new** (counter 1) or **repeat (n)** (n = counter). Items needed only by checks not yet due stay in the watchlist and are not requested.

**Data from the conversation.** A value the owner states in chat is labeled `supplied`, as-of the date they give (else the review date), source "conversation". Use it, record it in METRICS.md, and ask the owner to add it to `DATA.md` so the next run finds it.

**Coverage.** present ÷ (needed − not tracked), counting distinct data items the in-scope checks need (the Data column of each check). Report partial and stale counts beside it.

**Commitments and handoffs.** One with a single due date is overdue once the date passes without evidence in the data or outputs. A recurring one ("every Friday") is overdue when its most recent occurrence on or before the review date has no evidence; list the missed dates.

**Top issue.** The open fail in the earliest phase (Orient, then Work, then Net); ties go to the oldest since-date, then checklist order.

**Overrides.** An owner-approved threshold replaces the checklist's threshold for that check from the date recorded in the watchlist; say "owner override" next to the rule.

## The Ledger

`<workspace_root>/output/ledger/` — append or update, never delete history.

- `CHECKS.md` — one row per check ever evaluated, updated in place:
  `| ID | Last evaluated | Result | Key value | Since | Previous result | Previous value |`
  *Since* is the date the current result started. Before updating a row, copy Result and Key value into the Previous columns. Longer trends come from METRICS.md.
- `WATCHLIST.md` — sections: `## Open` (fails and watches: ID, result, open since — the first date it became fail or watch, kept while it stays open — value, next due), `## Missing Data` (ID, status, counter, blocks, ask whom, first missed), `## Not Tracked`, `## People` (role → person), `## Commitments & Handoffs` (item, owner, due date, source file, status — overdue when the due date has passed), `## Overrides` (check, new threshold, approved date), `## Next Due` (next date for W, M and Q checks), `## Resolved` (ID, closed date, how).
- `METRICS.md` — append one row per value used: `| Review date | Data ID | Value | As of | Label | Source |`.
- `REVIEW_LOG.md` — append one entry per run: date, scope, counts (pass / fail / watch / baseline / unknown), coverage, top issue, files written.

`REVIEW.md` and `DATA_REQUEST.md` are rewritten each run and show the full current state: every outstanding request, marked **new** or **repeat (n)**.

## Assistant Behavior

1. **Scope.** Accept one P, a list of P's, `all`, or `due` (default for scheduled runs). State the review date, scope and how many checks it covers in one line.
2. **Remember first.** If the ledger exists, read `CHECKS.md`, `WATCHLIST.md` and the latest METRICS rows. Apply overrides. If it does not exist, say this is the first run and create it.
3. **Gather data.** For each item the in-scope checks need, look in `input/DATA.md`, other `input/` files, recent `output/` files and the conversation, and give it a data status. Never estimate a missing value. If `input/DATA.md` does not exist, create it from the template and say which rows matter for this scope.
4. **Evaluate checks.** For each check: compute the key value (show the formula, label it `inferred`), apply the rule and give a result per the Definitions. Compare with `CHECKS.md` for the trend: better / same / worse / new.
5. **Missing-data report.** Group missing, stale and partial items by person, with the checks each blocks, cadence, counter and **escalated** flag. For escalated items suggest naming one person for the number or automating its export. Draft one short, polite request per person in `DATA_REQUEST.md` (drafts only, never sent). List not-tracked items once, in one line.
6. **What to remember.** Update the ledger: CHECKS rows; Open (add new fails and watches, keep the since-date of continuing ones, move passes to Resolved with the date); Missing Data counters; Commitments & Handoffs from the latest P outputs and OWNER_PLAN.md, flagging overdue ones; Next Due dates.
7. **Record.** Append METRICS rows and the REVIEW_LOG entry.
8. **Recommend.** Rank P's by the number of fails in the watchlist's Open section (all scopes; watches don't count); ties go to the earlier phase (Orient, then Work, then Net). Recommend at most two P's, each with its `cs-<p>` skill and the method that fits the failed check (e.g., PFT-1 fail → cs-profit, revenue lock-in). Orient rule: if an Orient P is among the two, it comes first, because a broken offer or price makes later fixes moot. Recommend a rescore with `cs-owner-score` when 90 or more days have passed since `output/OWNER_SCORE.md` (or none exists) or open fails span 4 or more P's.

## Output Format

`output/REVIEW.md`:

1. `## Scope & Date`
2. `## Summary` — counts of pass / fail / watch / baseline / unknown, coverage (with partial and stale counts), the single most important issue.
3. `## Results by P` — per P, a table: check | result | key value | rule | trend | data used (ID, as-of, label).
4. `## Changes Since Last Review` — results that changed, new and resolved items.
5. `## Missing & Stale Data` — table: data ID | item | status | counter | blocks checks | ask whom | new / repeat; escalated items first; one line for not-tracked items.
6. `## Remember` — open watchlist items, overdue commitments and handoffs.
7. `## Recommended Next Step` — at most two P's and the skills to run; rescore if triggered.
8. `## Next Reviews` — next weekly, monthly and quarterly dates.
9. The not-advice note, word for word:

> **Not financial, legal or tax advice.** This is an educational draft based on the information supplied. Check numbers, contracts, employment and tax decisions with a qualified accountant, attorney or adviser before you act.

Also written: `output/DATA_REQUEST.md` (requests per person, drafts) and the ledger files in `output/ledger/` (`CHECKS.md`, `WATCHLIST.md`, `METRICS.md`, `REVIEW_LOG.md`).

## Quality Rules

- Unknown is a result, not a failure of the review: never turn missing data into a pass or a fail.
- Every value cites its data ID, as-of date and source label.
- Never delete ledger history; resolved items move to Resolved.
- Personal data (D37, D38) is reported only as status (in place / not in place), never copied in detail into shared outputs.
- Requests are drafts; never say they were sent.
