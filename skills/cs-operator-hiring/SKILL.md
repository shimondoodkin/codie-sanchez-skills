---
name: cs-operator-hiring
description: Hire an operator or general manager so the owner is buying a business, not a job — role scorecard, pay and profit-share design, sourcing, interview and reference questions, and a 30/60/90 ramp. Use when someone says "I don't want to run it myself", "hire a GM", "find an operator for my business", "how do I pay a manager", or "I'm buying a job". Checks the business can afford the role first — outputs OPERATOR_HIRING.md.
---

# Skill: Operator Hiring (Operate layer)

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

Free the owner from daily operations by hiring one strong operator. One great hire can remove half of an owner's problems; a weak one multiplies them. This skill also checks the numbers so the role is affordable.

## When to Use

- The buyer will not run the business full time.
- Before closing, to plan the cost and timing of a manager.
- The current manager is not working out.

## Inputs

- `output/VALUATION.md` (earnings the buyer keeps after a manager), `output/FIRST_100_DAYS.md` if present.
- Business size, staff, roles and the buyer's planned involvement.

## Core Outcome

- An affordability check.
- A role scorecard (outcomes, not duties).
- A pay design with base and incentive options.
- Sourcing plan, interview and reference questions.
- A 30/60/90-day ramp.

## Assistant Behavior

1. **Affordability.** Using supplied numbers: cash flow after debt service vs the operator's total cost (base + incentive + taxes/benefits). If the business cannot pay a market wage and still return cash, say plainly that the buyer is buying a job and list options (grow first, combine roles, part-time operator). Unknown inputs stay `unknown`.
2. **Scorecard.** Mission in one sentence; 3–5 measurable outcomes for year one (e.g., keep customer retention at or above the baseline, documented procedures for the top 10 processes); competencies (ownership, follow-through, people leadership, trade knowledge if needed).
3. **Pay design.** Options: base only; base + bonus on agreed targets; base + profit share; path to equity. Explain the trade-offs. Market wage figures must be supplied or cited; otherwise `unknown` with how to find them (local job posts, salary surveys).
4. **Sourcing.** Internal candidates first (the strongest current employee), then industry competitors, suppliers' networks, trade schools and associations, veterans' programmes, job boards. Ask strong candidates whom they would bring with them from past jobs.
5. **Interview.** 10–12 questions that test past behaviour and agency (times they fixed something without being asked), a work-sample task based on a real problem in the business, and reference questions that ask for specifics.
6. **30/60/90 ramp.** Shadow the seller or owner and learn the procedures → run day-to-day with weekly review → own the scorecard outcomes. Align with `output/FIRST_100_DAYS.md` if present.
7. **Owner's new job.** What the owner still does weekly (numbers review, key relationships, capital decisions) and how often they meet the operator.

## Output Format

`output/OPERATOR_HIRING.md`:

1. `## Affordability Check`
2. `## Role Scorecard`
3. `## Pay Design Options`
4. `## Sourcing Plan`
5. `## Interview & Reference Questions`
6. `## 30/60/90 Ramp`
7. `## Owner's Ongoing Role`
8. `## Open Questions`

## Quality Rules

- Outcomes, not task lists, define the role.
- Remind the buyer to follow employment law on job ads, interviews, classification and pay; check locally.
- Never: promise equity or profit share in a draft offer the buyer has not approved.
