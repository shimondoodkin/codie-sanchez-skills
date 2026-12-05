# Review Checklist and Data Catalog

Used by `cs-review`. Each check tests one P against data; each data item says who usually has it and how often it should be refreshed. Thresholds are labeled `book benchmark` (a rule of thumb from *Own or Be Owned*, paraphrased) or `library default` (our choice where the book gives no number). Neither is a fact about any market; the owner may override any threshold, and the override is recorded in the ledger.

Cadence: **W** weekly · **M** monthly · **Q** quarterly. Timing rules (due, current, stale) are defined in `cs-review`. A part of a pass rule marked **(trend)** compares with the previous review; a rule that reads a series already inside its data (e.g., three months of D01) is not a trend rule.

Check results: **pass** · **fail** · **watch** · **baseline** (first reading of a trend rule — recorded, judged next time) · **unknown** (data missing, stale, partial without a decisive part, or not tracked). Exact definitions are in `cs-review`.

## Benchmarks

| Metric | Weak | Healthy | Label |
|---|---|---|---|
| Email open rate | under 20% | 30–40% | book benchmark |
| Email click-through rate | under 1.5% | 3–5% | book benchmark |
| Active-subscriber rate (opened in 90 days) | under 30% | 50–70% | book benchmark |
| Revenue per active subscriber per month | under $1 | $5–15 | book benchmark |
| Unsubscribes per send | over 1% | 0.1–0.3% | book benchmark |
| Cash flow ratio (collected before/at the work) | under 40% | 70% or more | book benchmark |
| Receivables over 60 days, as share of monthly revenue | over 10% | 5% or less | library default |
| Share of deals given any discount | over 25% | 10% or less | library default |

## Data Catalog

| ID | Data item | Usually from | Cadence |
|---|---|---|---|
| D01 | Revenue by month, last 12 months (at least the last 3) | bookkeeper / accounting system | M |
| D02 | Gross margin (or cost of goods/delivery) by month | bookkeeper | M |
| D03 | Owner pay taken this month; market replacement salary for the owner's role; whether that salary is booked as an expense in the P&L | owner | M |
| D04 | Cash balance this week; 13-week cash forecast (weeks of runway) and the date it was last updated | finance lead | W |
| D05 | Receivables aging: total over 60 days; average days to collect | finance lead | W |
| D06 | Vendor list with spend, payment terms and last renegotiation date | finance lead | Q |
| D07 | Revenue collected before or at the work vs after it, last 90 days | finance lead | M |
| D08 | Subscriptions and recurring software with last-used date | finance lead | Q |
| D09 | Refunds and credits issued this quarter, with reasons | finance lead | Q |
| D10 | Price list of core offers; share of sales (deals or jobs) discounted, average discount and largest discount | sales lead | M |
| D11 | Customer acquisition cost, overall, by channel and per core offer | marketing lead | M |
| D12 | Delivery cost per job or per core offer | operations lead | Q |
| D13 | Annual value a typical 10x customer gets (money made or saved) | customer conversations | Q |
| D14 | Revenue share, time share and gross margin per product line | owner / bookkeeper | Q |
| D15 | Days from "yes" to the customer's first relief | delivery lead | Q |
| D16 | Top 10 customers by profit, with referral asks made and referrals received this quarter | sales lead | Q |
| D17 | Largest customer's share of revenue | bookkeeper | M |
| D18 | Red-flag list; customers released or declined this quarter | owner | Q |
| D19 | Recent customer words about the problem (emails, call notes, reviews) | sales lead | Q |
| D20 | Average sales cycle length in days | sales lead | M |
| D21 | Weekly leads, proposals, close rate and revenue | sales lead | W |
| D22 | Share of deals closed with the owner involved | sales lead | M |
| D23 | Proof vault inventory: count by grade and by customer type | sales lead | Q |
| D24 | Team list: role, tenure, keeper-test status, departures | owner / HR | Q |
| D25 | Open roles: candidates, matrix scores, named lineholder | recruiter / owner | M |
| D26 | Staff turnover, last 12 months | HR | Q |
| D27 | Revenue by source: paid ads, organic, referral, partners | marketing lead | M |
| D28 | Ad spend by month | marketing lead | M |
| D29 | Email list: active subscribers, open, click, unsubscribe rates, email-attributed revenue | marketing lead | M |
| D30 | Owned assets published this week (posts, videos, emails) | marketing lead | W |
| D31 | Workflow inventory: recorded standard, named owner, gate, scoreboard number | operations lead | Q |
| D32 | Owner time log (7 days, 30-minute blocks) and weekly hours | owner | Q |
| D33 | Owner's days fully off in the last 12 months and longest continuous absence; last absence test, what broke and whether each gap was assigned to someone; next scheduled test date | owner | Q |
| D34 | Named second-in-command; list of owner-only decisions | owner | Q |
| D35 | Single points of failure: largest supplier share, one-person knowledge areas (with or without a trained backup), largest channel share | owner | Q |
| D36 | Chosen path (lifestyle / scale / sell) and initiatives with keep / pause / kill status | owner | Q |
| D37 | Personal guarantees and top-ups; owner distributions; contracts, insurance and will in place | owner (private) | Q |
| D38 | Non-negotiables blocked in the calendar and how many were kept this quarter | owner | Q |
| D39 | Wallet share: typical customer's spend with us ÷ their total spend in our category | customer conversations | Q |
| D40 | Share of new customers who had already paid someone for this problem ("receipts") | sales lead | Q |
| D41 | Average customer lifetime value (gross profit per customer over the relationship) | bookkeeper / sales lead | Q |
| D42 | Books closed and reconciled each month (yes/no, date of last close) | bookkeeper | M |

## Checks

### Pricing

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PRC-1 | Margin leaves room to pay someone else | for each core offer, per sale (convert per-job costs when one sale is one job; otherwise unknown): profit ≥ 50% of price after acquisition and delivery cost (4:1:1, book benchmark) | D10, D11, D12 | Q |
| PRC-2 | No habit of deep discounts | fail if discounts of 30%+ are routine (book benchmark) or more than 25% of deals are discounted; pass at 10% or less (library default) | D10 | M |
| PRC-3 | Deals close without the owner | owner involved in under 50% of closed deals | D22 | M |
| PRC-4 | Price follows value | core price ≈ 10–20% of annual customer value (book benchmark) | D10, D13 | Q |

### Persona

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PER-1 | Best customers are known by profit | a current top-10 by profit exists | D16 | Q |
| PER-2 | Best customers refer | referral asks made to the top 10 this quarter and at least one referral received | D16 | Q |
| PER-3 | Red flags are applied | red-flag list exists; declined/released customers recorded | D18 | Q |
| PER-4 | Enough wallet share | wallet share ≥ 20% (book benchmark) | D39 | Q |

### Problem

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PRB-1 | Pain is urgent and priced | an oxygen statement with a dollar cost of delay, based on real customer words (the statement may come from `output/PROBLEM.md`) | D13, D19 | Q |
| PRB-2 | Sales cycle is not stretching | cycle length flat or shorter and share of discounted deals not rising (trend) | D20, D10 | M |
| PRB-3 | Buyers have receipts | more than half of new customers had already paid to fix the problem | D40 | Q |

### Product

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PRD-1 | No zombie lines | every line growing or stable (trend) with positive margin; no line with time share ≥ 3× its revenue share (book: ~30% of time for ~10% of revenue) | D14 | Q |
| PRD-2 | Fast relief | days to first relief known and within the target (onboarding progress in 48–72 hours, book benchmark) | D15 | Q |
| PRD-3 | Small menu | number of offers, variants and discount codes not growing (trend) | D10, D14 | Q |

### Profit

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PFT-1 | Cash comes before the work | cash flow ratio ≥ 70%; 40–70% is watch; under 40% fails (book benchmark) | D07 | M |
| PFT-2 | Receivables collected | receivables over 60 days ≤ 5% of the latest month's revenue (fail above 10%, library default); days to collect not rising (trend) | D05, D01 | W |
| PFT-3 | Owner paid first | owner pay ≥ market replacement salary and that salary is booked in the P&L (pay of 0 fails whatever the salary) | D03 | M |
| PFT-4 | Cash is visible | 13-week forecast updated within the last 7 days; runway in weeks known | D04 | W |
| PFT-5 | Not growing broke | over the latest three months in D01/D02, revenue rising does not come with gross margin falling | D01, D02 | M |
| PFT-6 | No silent leaks | vendors renegotiated within 12 months; no subscription unused for 90+ days; every refund has a reason | D06, D08, D09 | Q |

### Pitch

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PIT-1 | Four numbers tracked | leads, proposals, close rate and revenue recorded for the last 7 days | D21 | W |
| PIT-2 | Owner leaving sales | owner-involved share of closed deals falling (trend) | D22 | M |
| PIT-3 | Proof ready | at least 10 proof pieces, sorted by customer type | D23 | Q |

### People

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PPL-1 | Keepers | every direct report passes the keeper test or has a conversation scheduled | D24 | Q |
| PPL-2 | Hiring bar held | open roles have candidates scored ≥ 18/25 with no 3s and a named lineholder (book benchmark) | D25 | M |
| PPL-3 | Turnover matches growth | no surprise departures (anyone leaving who had passed the keeper test); turnover ≤ 30% if revenue doubled in 12 months, otherwise ≤ 20% (book: about 30% when the business doubles; 20% is a library default) | D26, D01 | Q |

### Promote

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PRM-1 | Demand is owned | owned + earned revenue (organic, repeat, referral, partners — everything except paid ads) ≥ 50% of total (book benchmark) | D27 | M |
| PRM-2 | Acquisition cost under control | acquisition cost not rising faster than lifetime value (trend); no channel above 3× the best channel's cost (book benchmark) | D11, D27, D28, D41 | M |
| PRM-3 | Weekly owned asset | at least one owned asset published in the last 7 days without the owner | D30 | W |
| PRM-4 | List is healthy | no email metric in the weak band of the Benchmarks table; watch if any is between weak and healthy | D29 | M |

### Process

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PRO-1 | Standards installed | each key workflow has a recorded standard, a named owner, a gate and a scoreboard number | D31 | Q |
| PRO-2 | Owner-dependent workflows shrinking | fewer workflows depend on the owner than last quarter (trend) | D31, D32 | Q |

### Predicament

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PRE-1 | No single point of failure | largest customer ≤ 25% of revenue (book benchmark); no supplier or channel over 50% of its category, no one-person knowledge area without a trained backup, owner involved in under 90% of closed deals (library default) | D17, D35, D22 | M |
| PRE-2 | Absence tested | an absence test happened by its scheduled date (or one is scheduled within 90 days) and every gap it found was assigned | D33 | Q |
| PRE-3 | Number two named | a second-in-command exists and owner-only decisions are listed; the list is shrinking (trend) | D34 | Q |
| PRE-4 | Owner time on high-leverage work | owner hours falling or shifting to high-ROI work (trend) | D32 | Q |

### Path

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PTH-1 | One path chosen | one path recorded; every initiative marked keep, pause or kill | D36 | Q |
| PTH-2 | Behaviour matches the path | for the path in D36 — lifestyle: profit per owner hour rising (trend); scale: revenue growing with acquisition cost not rising faster (trend); sell: books closed monthly and owner hours falling (trend) | D36, D01, D32, D42 | Q |

### Protect

| ID | Check | Pass rule | Data | Cadence |
|---|---|---|---|---|
| PRT-1 | Real time off | a continuous absence of at least 7 days in the last 12 months | D33 | Q |
| PRT-2 | Owner's wealth protected | no unplanned top-ups; regular owner distribution; contracts, insurance and will in place | D37 | Q |
| PRT-3 | Non-negotiables kept | at least 75% of calendar non-negotiables kept this quarter (library default) | D38 | Q |
