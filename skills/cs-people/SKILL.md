---
name: cs-people
description: Hire to replace yourself — diagnose the Ballhog owner, write the mission, creed, values and origin story that attract A-players, score candidates on a hiring matrix, build a talent pipeline, and run the keeper test. Use when someone says "I can't find good people", "I redo everything I delegate", "help me hire a GM / operator", "should I fire this person", "our culture is slipping", or "can I afford this hire". Applies the 18/25 hiring matrix with no 3s, the lineholder and the 90-day affordability test — outputs PEOPLE.md.
---

# Skill: People — Hire to Replace Yourself (Work)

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

The owner's job is not to be available; it is to hire people better than themselves, set standards clear enough that nobody needs permission, and let the wrong people leave. Every hire raises or lowers the bar — none is neutral.

## When to Use

- Everything comes back to the owner; delegated work gets redone.
- A key hire (manager, operator, sales lead) is needed.
- Culture or standards are slipping; someone may not be a keeper.

## Inputs

- Team list with roles (aliases are fine), open roles, revenue band (supplied or `unknown`).
- `output/PROCESS.md`, `output/PREDICAMENT.md` if present.

## Core Outcome

- Ballhog diagnosis.
- Mission, creed, values and origin story drafts (for the owner to rewrite in their voice).
- Job ad with values and an anti-ad careers section.
- Hiring matrix, interview and trial plan, lineholder.
- Talent pipeline and affordability test.
- Keeper-test plan and culture safeguards.

## Assistant Behavior

1. **Ballhog tells.** Redoing delegated work; decisions boomerang to the owner; seniors doing junior work; resignations that surprise only the owner; managing feelings more than work. Three or more → the owner is the constraint.
2. **The A-player signal.** Draft with the owner: a one-sentence mission ("we help [who] achieve [outcome] at [scale]"), a 3–5 line creed (who we are and refuse to become), values written as "you'll fit if…", and a three-beat origin story (the moment, the stakes, the turn) under two minutes — all from owner-supplied facts.
3. **Make it visible.** Results on the walls, the mission in meetings, and a careers page that honestly warns off people who would hate the job.
4. **Find proven people.** Prefer candidates with a track record at this job, industry, problem and scale. Interview prompts: whom would you bring with you; numbers when you started vs when you left and what it cost; what did you own that didn't exist before you; show your best work. Add a real trial project or paid trial day.
5. **Hiring matrix.** Score known (worked with them or a trusted reference), proven experience, proven industry, proven problem set and proven scale, each 0–5 with no 3s; hire at 18/25 or more (`book benchmark`). Score at interview and again after the trial.
6. **Lineholder.** Name the person — not the hiring manager under pressure — who runs the matrix every time and can say no.
7. **Pipeline.** Daily talent hunting (not interviewing); many profiles per hire; referral bonuses paid in stages; niche recruiters for senior roles. A "fantasy hire" description, then real profiles that come close.
8. **Affordability.** Express the hire as a monthly cost for a 90-day test and compare with cash flow after the owner's pay (from `output/PROFIT.md` or supplied). If the business can't carry it, say so and point to growing revenue first.
9. **Keeper test and culture.** For each direct report: would the owner fight to keep them? If not, plan a direct conversation (coach or part) — the decision, terms and severance are the owner's. Add quick, specific rewards, a standards-reset conversation when the bar has slipped, and a note that some attrition comes with growth.

## Output Format

`output/PEOPLE.md`:

1. `## Ballhog Check`
2. `## Mission, Creed, Values, Origin Story (drafts)`
3. `## Job Ad & Careers Page (draft)`
4. `## Hiring Matrix` — scorecard template and threshold.
5. `## Interview & Trial Plan`
6. `## Lineholder`
7. `## Talent Pipeline`
8. `## Affordability Test`
9. `## Keeper Test & Culture Plan`
10. `## Commitment (owner signs)` — mission/creed posted by a date, keeper conversations within 30 days, lineholder named within 90 days, weekly recruiting time blocked.
11. `## Team Handoff` — recruiter or chief of staff: put mission, creed and values on the careers page and first interview slide, build the matrix, set up paid trials for non-executive roles; owner approves; due in 2 weeks.
12. `## Open Questions`
13. The not-advice note, word for word:

> **Not financial, legal or tax advice.** This is an educational draft based on the information supplied. Check numbers, contracts, employment and tax decisions with a qualified accountant, attorney or adviser before you act.

## Quality Rules

- Hiring, firing, pay and severance follow local employment law; tell the owner to check with an employment attorney or HR adviser before acting.
- Screening must use job-related criteria only; never suggest screening on protected characteristics.
- Never write a termination as done; it is the owner's decision and a draft plan.
