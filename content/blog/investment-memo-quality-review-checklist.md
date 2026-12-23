---
slug: investment-memo-quality-review-checklist
title: "25-Point IC Memo Quality Review Checklist Before Committee Sign-Off"
seo_title: "25-Point IC Memo Quality Review Checklist | Buy-Side Gate"
short: "25-point IC memo review checklist"
description: "25-point pre-committee quality review checklist for Indian investment memos covering numbers, Ind AS checks, governance, valuation and risk triggers."
cluster: talent
level: intermediate
order: 12
date: '2026-12-23'
keywords:
  - investment memo quality review checklist
  - IC memo checklist before committee
  - buy side equity research QA checklist
  - family office investment committee review
  - financial model audit checklist India
  - stock pitch error checklist
answer: "Before any investment memo reaches an Investment Committee (IC), run a 25-point quality review across five gates: (1) decision clarity & variant view, (2) data integrity & standalone-vs-consolidated consistency, (3) Ind AS & governance forensics, (4) valuation & scenario math, and (5) sizing, liquidity & exit triggers. Any single critical red-flag failure sends the memo back before wasting committee time."
takeaways:
  - "Never ask senior committee members to debug broken formulas, mismatched years, or standalone-versus-consolidated errors during a decision meeting."
  - "Separate factual QA (checking every cell, quote, and source) from thesis debate—a second pair of eyes catches 80% of avoidable mistakes in 20 minutes."
  - "In India, three silent killers top every review: Ind AS 116 lease debt omissions, unadjusted exceptional income, and ignored promoter/RPT disclosures."
  - "Score each memo Pass / Conditional / Reject upfront so poor-quality drafts never clog the weekly IC agenda."
faq:
  - q: "Who should run the 25-point IC memo quality review?"
    a: "Ideally a peer analyst, research associate lead, or VP who did NOT author the memo—fresh eyes spot hidden assumptions and hard-coded errors the author mentally glosses over. For solo PMs, running the checklist 24 hours after drafting catches most mechanical slips."
  - q: "What counts as an automatic 'stop' failure before an IC meeting?"
    a: "Any broken balance sheet check, mismatched standalone vs consolidated numerator/denominator (e.g. Market Cap vs standalone EBITDA), missing promoter-pledge or auditor-qualification disclosure, or valuation claims lacking traceable primary-source citations."
  - q: "How long should a pre-IC quality audit take?"
    a: "For a standard 6–8 page listed equity memo with a clean model, a disciplined reviewer completes all 25 checks in 20–30 minutes—far faster than spending an hour of partner meeting time unravelling a single flawed table."
  - q: "Does this checklist apply to private deals and AIF allocations too?"
    a: "Yes—with slight adaptation. Swap BSE/NSE filing items (e.g. share pledges, Ind AS 116 quotes) for data-room DD items (cap-table waterfall, SHA rights, audited MIS reconciliation, fund PPM terms, and fee/tax-drag disclosure)."
cta:
  heading: "Want every memo pre-audited before it reaches your IC?"
  body: "Goldfib pairs analyst drafting with an independent QA review pass—so every memo lands on your desk sourced, checked, and ready for real judgement."
  subject: "IC memo QA & research support"
sources:
  - title: "CFA Institute — Research Report Standards & Integrity"
    url: "https://www.cfainstitute.org"
  - title: "SEBI — Listing Obligations & Disclosure Requirements (LODR)"
    url: "https://www.sebi.gov.in"
  - title: "ICA India — Ind AS Presentation & Disclosures"
    url: "https://www.icai.org"
---

Nothing derails a family office or PMS investment committee faster than discovering on slide 9 that the analyst divided **consolidated Enterprise Value** by **standalone EBITDA**—or forgot ₹380 crore of Ind AS 116 lease liabilities. Twenty minutes of committee debate evaporates into spreadsheet debugging.

Install this **25-point pre-IC quality gate** at least 24 hours before every meeting. If a memo fails any **Critical** item, it bounces back to the author automatically.

## The 5-gate pre-IC review flow

```viz
type: flow
title: "24-hour pre-IC quality review workflow"
steps:
  - title: "Gate 1 — Thesis & Variant View (Checks 1–5)"
    sub: "Is the decision on page one? Is there a falsifiable edge versus market pricing?"
    tag: "4 min"
  - title: "Gate 2 — Data & Source Integrity (Checks 6–10)"
    sub: "Consolidated vs standalone consistency, exact filing citations, date stamps, zero orphaned numbers."
    tag: "6 min"
  - title: "Gate 3 — India Forensics & Governance (Checks 11–15)"
    sub: "CFO/EBITDA, RPTs, pledges, CARO, contingent liabilities, and Ind AS adjustments."
    tag: "5 min"
  - title: "Gate 4 — Valuation & Model Audit (Checks 16–20)"
    sub: "BS check = 0, EV bridge exact, bear/base/bull driven by operational levers, terminal realism."
    tag: "7 min"
  - title: "Gate 5 — Risks, Liquidity & Sign-Off (Checks 21–25)"
    sub: "Quantified kill criteria, ADV exit math, position cap, tax/regulatory drag, and pre-mortem."
    tag: "3 min"
caption: "Total review time: ~25 minutes by an independent peer—saving hours of partner meeting bandwidth."
```

## The complete 25-point IC memo checklist

Print or embed this table inside every memo template header before distribution.

| # | Gate | Check Item | Severity | Status |
|---|---|---|---|---|
| 1 | Thesis | Exact action (Buy/Add/Hold/Trim/Pass), price range & position size on page 1? | **Critical** | `[ ]` |
| 2 | Thesis | Thesis stated in ≤4 lines so an outsider can prove it wrong? | Major | `[ ]` |
| 3 | Thesis | Variant view contrasts explicitly against consensus / current multiple? | **Critical** | `[ ]` |
| 4 | Thesis | Key upcoming catalysts dated over next 2–4 quarters? | Minor | `[ ]` |
| 5 | Thesis | Distinguishes business quality from stock price (no "great company = Buy")? | Major | `[ ]` |
| 6 | Data | **Standalone vs consolidated** matched consistently across every ratio & chart? | **Critical** | `[ ]` |
| 7 | Data | Units labelled uniformly (₹ Cr vs ₹ lakh vs \$ mn) with zero silent switches? | Major | `[ ]` |
| 8 | Data | Market cap, share count (fully diluted incl. ESOPs), and CMP date-stamped? | **Critical** | `[ ]` |
| 9 | Data | Every table/chart cites exact primary filing, note number, or concall date? | **Critical** | `[ ]` |
| 10 | Data | No stale numbers recycled from old quarters or sell-side blog screenshots? | Major | `[ ]` |
| 11 | Forensics | 5-year cumulative **CFO vs EBITDA** and FCF reconciled cleanly? | **Critical** | `[ ]` |
| 12 | Forensics | Related-party transactions, promoter pledges & remuneration reviewed? | **Critical** | `[ ]` |
| 13 | Forensics | Contingent liabilities, tax disputes & auditor CARO/resignations checked? | **Critical** | `[ ]` |
| 14 | Forensics | One-off/exceptional income & FX gains stripped out before growth claims? | Major | `[ ]` |
| 15 | Forensics | Ind AS 116 lease debt, CWIP ageing & equity dilution/warrants accounted for? | Major | `[ ]` |
| 16 | Valuation | 3-statement model balance sheet ties to ₹0.00 across every historical/forecast yr? | **Critical** | `[ ]` |
| 17 | Valuation | EV bridge exact (Mkt Cap + Gross Debt + Leases + Minority − Cash − Non-op Inv)? | **Critical** | `[ ]` |
| 18 | Valuation | Bear/Base/Bull driven by real business levers (not arbitrary ±2× multiple tweaks)? | Major | `[ ]` |
| 19 | Valuation | Terminal growth ≤ nominal GDP & terminal ROIC reconciled with WACC? | Major | `[ ]` |
| 20 | Valuation | DCF cross-checked against 5-yr historical band & direct peer multiples? | Major | `[ ]` |
| 21 | Risk | Top 3 risks carry *quantified* monitoring triggers (not vague "competition")? | **Critical** | `[ ]` |
| 22 | Risk | Pre-mortem included ("down 40% in 2 years—3 most likely reasons why")? | Major | `[ ]` |
| 23 | Risk | **Liquidity test:** days to exit full position at 15% of 90-day ADV calculated? | Major | `[ ]` |
| 24 | Risk | Fits mandate concentration, sector cap & post-tax investor wrapper impact? | Major | `[ ]` |
| 25 | Risk | Explicit exit/add rules written down *before* buying (prevents thesis drift)? | Minor | `[ ]` |

## Where draft memos fail most often

Tracking pass/fail logs across junior analyst submissions reveals that mechanical mistakes—not bad industry logic—drive the majority of rejections.

```viz
type: columns
title: "Illustrative: share of rejected draft IC memos by failure gate"
data:
  - ["Standalone/Consol & Citations", 31]
  - ["EV Bridge & Model Errors", 26]
  - ["Missed Forensics / RPTs", 19]
  - ["Weak Variant View", 15]
  - ["Missing Exit / Sizing", 9]
unit: "%"
highlight: ["Standalone/Consol & Citations", "EV Bridge & Model Errors"]
caption: "Illustrative breakdown. Nearly 60% of draft rejections stem from fixable mechanical and sourcing errors caught in a 20-minute QA pass."
```

## Decision gate: Pass, Conditional, or Send Back

Do not blur review standards to protect an analyst's feelings. Attach one explicit disposition tag to the top of every reviewed draft so the committee knows how much weight to place on the pack:

- **PASS (Green — ready for IC):** Zero Critical failures, ≤2 Minor formatting items, reviewer initials and date attached at the bottom of page one. Distribute 48 hours ahead of meeting.
- **CONDITIONAL (Amber — fix before vote):** Thesis and sourcing are sound, but 1–2 Major items need clarification (e.g. updated peer multiple or liquidity days check). IC may discuss thesis conceptually, *no capital allocation vote* until cleared.
- **REJECT / SEND BACK (Red — pull from agenda):** Even **one Critical failure**—broken BS check, mismatched standalone/consolidated ratio, omitted pledge/RPT footnote, or unsourced table. Return privately to author and reschedule for next week's slot.

::: warn One habit that elevates every committee
Print the **reviewer's name and timestamp** at the bottom of page one alongside the author's name. Shared accountability raises memo standards overnight—nobody puts their initials beneath a broken EV bridge or an unverified RPT footnote.
:::

## Quarterly audit: keeping your QA bar from slipping

Once every quarter, pull three random approved memos from the past 12 months and compare what the checklist caught—and what slipped through into live ownership. Track two simple metrics: **draft bounce rate** (healthy desks bounce 20%–35% of first drafts early, then tighten below 10%) and **surprise ratio** (how often a post-investment negative event was *already* flagged inside Gate 3 or Gate 5 versus completely missed). Over a single year, that closed feedback loop compounds into noticeably sharper decision quality across the entire team.

Use this checklist directly alongside our [equity research case study template](/blog/equity-research-case-study-template-india/), our [family office investment memo format](/blog/investment-memo-template-family-office/), and the [90-day junior analyst curriculum](/blog/junior-equity-analyst-training-curriculum-90-days/) to turn ad-hoc stock notes into a repeatable institutional process.
