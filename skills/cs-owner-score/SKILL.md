---
name: cs-owner-score
description: Score a business on the twelve P's of the Own or Be Owned method (pricing, persona, problem, product, profit, pitch, people, promote, process, predicament, path, protect), find the owner's band and archetype, and pick the two weakest P's for the next 90 days. Use when someone says "I'm stuck and don't know where to start", "the business can't run without me", "score my business", "what should I fix first", or "it's been 90 days, rescore me". Asks one question at a time and compares with any previous score — outputs OWNER_SCORE.md.
---

# Skill: Owner Score (Diagnose)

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

Find out whether the owner owns a business or is owned by it, and choose **only two** P's to fix this quarter. Trying to fix all twelve stalls everything; fixing two and rescoring every 90 days compounds.

## When to Use

- The owner doesn't know where to start.
- Before any multi-step plan (the orchestrator runs this first).
- Every 90 days, to rescore.

## Inputs

- The owner's answers.
- `output/OWNER_SCORE.md` from a previous run, if present (rescore mode).
- Optional context in `input/` (P&L, org chart, calendar export, `DATA.md`).
- `output/REVIEW.md` and `output/ledger/` from `cs-review`, if present: use check results to answer rubric statements, citing the check ID.

## Core Outcome

- A 0–10 score for each P and a 0–120 total.
- Band (Owner / Operator / Self-employed) and archetype.
- The two weakest P's, the order to work them, and a rescore date.

## Assistant Behavior

1. Load `<plugin_root>/skills/cs-owner-score/references/rubric.md`. Tell the owner once that this is a proxy built from the book's self-checks, not the official quiz.
2. **Context first** (one question at a time): what the business sells, rough annual revenue (or `unknown`), team size, the owner's weekly hours and role.
3. **Score each P** with its five statements. Ask one P at a time; group its five statements in one message so the interview stays short, and let the owner answer true / partly / false. Unknown scores 0 and is listed as unknown, not guessed. If documents in `input/` answer a statement, use them and say so.
4. **Total, band, archetype.** Sum the twelve. Apply the bands and the weakest-P archetype from the rubric. Show ties and how they were broken.
5. **Pick two.** The two lowest P's. If either is an Orient P (Pricing, Persona, Problem, Product), say the book's rule: work the Orient chapters in order first. Name the matching skills (`cs-<p>`).
6. **Rescore mode.** If a previous OWNER_SCORE.md exists, show the change per P, whether the last two P's improved, and whether the weakest P's moved (they usually do as revenue grows).
7. **Quick tests.** Ask the two headline questions: "If you stopped showing up on Monday, how long would the business last?" and "Could you take two weeks off with the numbers improving?" Record answers verbatim as `supplied`.

## Output Format

`output/OWNER_SCORE.md`:

1. `## Context` — business, revenue band, team, owner hours (labeled).
2. `## Scores` — table: phase | P | score /10 | lowest statement | unknowns.
3. `## Total, Band and Archetype`
4. `## Two P's This Quarter` — which, why, the skills to run, and the Orient rule if it applies.
5. `## Change Since Last Score` — rescore mode only.
6. `## Headline Tests`
7. `## Rescore Date` — 90 days from today.
8. `## Open Questions`

## Quality Rules

- Never call this the official Owner Score.
- Never pick more than two P's.
- Never fill an unknown with an optimistic answer; unknown scores 0 and appears under Open Questions.
- One question at a time when interviewing.
