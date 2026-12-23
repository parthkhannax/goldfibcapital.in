---
slug: bonus-stripping-dividend-stripping-india-rules
title: "Bonus Stripping and Dividend Stripping Rules in India (Section 175)"
seo_title: "Bonus & Dividend Stripping Rules India | Sec 175 ITA 2025"
short: "Bonus and dividend stripping rules"
description: "How Section 175 of the Income-tax Act, 2025 (old Sec 94(7) and 94(8)) blocks artificial tax losses from bonus and dividend stripping on shares and units."
cluster: investor-tax
level: advanced
order: 23
date: '2026-12-23'
keywords:
  - bonus stripping rules India section 175
  - dividend stripping section 94 7 new section
  - section 175 income tax act 2025
  - bonus stripping 3 month 9 month rule
  - capital loss disallowance bonus shares India
  - REIT InvIT dividend stripping India
answer: "Under Section 175 of the Income-tax Act, 2025 (replacing Sections 94(7) and 94(8)), anti-avoidance rules block artificial capital losses from dividend and bonus stripping. Buying within 3 months before a record date and selling within 3 months (shares/dividends) or 9 months (units or bonus stripping) disallows the loss—shifting bonus-stripping losses onto the bonus lot's cost basis."
takeaways:
  - "Dividend stripping moved from Section 94(7) to Section 175(8); bonus stripping moved from Section 94(8) to Sections 175(9) and 175(10)."
  - "Bonus stripping applies to BOTH mutual fund/business trust units AND shares (expanded since FY 2022-23), closing an old equity loophole."
  - "Disallowed dividend-stripping losses disappear permanently up to the exempt dividend received; disallowed bonus-stripping losses shift into the cost basis of the bonus holdings."
  - "Because corporate dividends are now generally taxable, dividend stripping mainly bites exempt payouts from certain REITs, InvITs, or specialised structures."
faq:
  - q: "What is the 3-month and 9-month rule in bonus stripping?"
    a: "Bonus stripping triggers when you buy shares or units within 3 months prior to the bonus record date, receive bonus shares or units without payment, and sell all or part of the original holdings within 9 months after the record date while continuing to hold at least one bonus share or unit."
  - q: "Does a bonus-stripping loss disappear forever?"
    a: "No. Unlike dividend stripping, the ignored loss is NOT permanently destroyed. Under Section 175(10), the disallowed loss is treated as the actual cost of acquisition of the remaining bonus shares or units you still hold—reducing your taxable gain (or increasing loss) when you eventually sell those bonus holdings."
  - q: "Is dividend stripping still relevant after DDT abolition in 2020?"
    a: "Regular corporate equity dividends are taxable at slab rates, so they generally do not meet the 'exempt income' trigger under Section 175(8). However, dividend stripping still applies where any distribution qualifies as exempt income—such as specific tax-exempt dividend components from REITs/InvITs or foreign-treaty exempt situations—making verification critical."
  - q: "Can I avoid bonus stripping by selling the bonus shares too?"
    a: "If you sell all of the original holdings AND all of the bonus holdings on or before the transfer date of the original shares, Section 175(9) does not disallow the loss because you no longer continue to hold any bonus securities on that date. In practice, FIFO rules govern which lot is sold first."
cta:
  heading: "Tracking bonus issues and corporate-action tax lots accurately?"
  body: "Goldfib reconciles multi-year demat lot histories, record-date windows, and deferred cost adjustments so your capital-loss register stands up to scrutiny. Confirm tax positions with your chartered accountant."
  subject: "Corporate action & stripping audit"
sources:
  - title: "Income Tax Department — Income-tax Act, 2025"
    url: "https://incometaxindia.gov.in"
  - title: "Income Tax Department — Legacy Sec 94 Reference"
    url: "https://incometaxindia.gov.in"
  - title: "SEBI — Bonus Issue & Record Date Guidelines"
    url: "https://www.sebi.gov.in"
---

When a company or mutual fund issues a 1:1 bonus, the market price roughly halves on the ex-bonus date. Investors holding high short-term gains elsewhere are frequently tempted to buy just before the record date, sell the original shares ex-bonus for an apparent 50% paper loss, offset their taxable gains, and sit on the "free" bonus shares.

Section 175 of the Income-tax Act, 2025 shuts that trade down cleanly—using a rigid calendar-window test that requires zero proof of tax-avoidance intent.

## Side-by-side comparison: dividend stripping vs bonus stripping

Both anti-avoidance provisions sit inside **Section 175 of the Income-tax Act, 2025** (effective 1 April 2026), replacing Sections 94(7) and 94(8) of the 1961 Act without changing the core holding windows.

| Parameter | Dividend Stripping | Bonus Stripping |
|---|---|---|
| Old Act (1961) | Section 94(7) | Section 94(8) |
| New Act (2025) | **Section 175(8)** | **Section 175(9)–(10)** |
| Assets covered | Shares, units, securities | **Both shares and units** (incl. REIT/InvIT, MF) |
| Buy window (before record date) | Within **3 months** | Within **3 months** |
| Sale window (after record date) | **3 months** (shares) / **9 months** (units) | Within **9 months** (original lot) |
| Trigger condition | Distribution received is **exempt from tax** | Bonus allotted free; **holds ≥1 bonus unit** on sale date |
| Fate of loss | **Disallowed permanently** (capped at exempt dividend) | **Deferred** (becomes cost of bonus units held) |
| Proof of intent required? | No (strict mechanical test) | No (strict mechanical test) |

```viz
type: timeline
title: "Section 175 calendar-window trap around a bonus record date"
events:
  - {when: "T − 90 days", title: "Buy-window opens (3 months before record date)", sub: "Any original shares or units purchased from here onward enter the Section 175 watch window."}
  - {when: "Record Date (T)", title: "Bonus or exempt payout eligibility locked", sub: "Bonus shares/units allotted at zero cash cost; original lot price drops proportionately ex-bonus.", hl: true}
  - {when: "T + 90 days", title: "Dividend-stripping window closes (shares only)", sub: "3-month post-record exit bar ends for equity shares (units stay locked until 9 months)."}
  - {when: "T + 270 days", title: "Bonus-stripping window closes (9 months post-record)", sub: "Selling original lots after 9 months avoids automatic Section 175(9) disallowance.", hl: true}
caption: "Exact calendar-month counts (not fixed 90/270-day approximations) apply under statutory text. Confirm exact cutoff dates before selling."
```

## Worked example: how bonus stripping shifts cost basis

Investors often assume Section 175 destroys their money. It does not—it prevents *timing arbitrage* by deferring the loss into the bonus lot's tax basis.

::: example Illustrative worked example: 1:1 bonus share issue under Section 175(9)–(10)
- **10 May 2026:** Buy 1,000 shares of XYZ Ltd at ₹400 = **₹4,00,000** cost.
- **15 June 2026 (Record date):** Company declares 1:1 bonus (within 3 months of purchase). You now hold **2,000 shares** (1,000 original at ₹400 cost + 1,000 bonus at ₹0 cost). Market price adjusts to ₹200.
- **20 August 2026 (within 9 months):** You sell the 1,000 original shares (FIFO) at ₹210 = **₹2,10,000** proceeds, while holding all 1,000 bonus shares.
- **Accounting loss:** ₹2,10,000 − ₹4,00,000 = **−₹1,90,000**.
- **Tax consequence (Sec 175(9)):** The ₹1,90,000 loss is **ignored** and **cannot** be set off against other STCG in Tax Year 2026-27.
- **Basis transfer (Sec 175(10)):** The ignored ₹1,90,000 becomes the **deemed cost of acquisition** of the 1,000 bonus shares still held (₹190/share).
- **10 July 2027 (Future exit):** When you sell the 1,000 bonus shares at ₹260 (₹2,60,000), your taxable gain is **₹70,000** (₹2,60,000 − ₹1,90,000)—NOT ₹2,60,000.
:::

```viz
type: waterfall
title: "Deferred tax impact: ₹1.90L loss moves onto bonus lot basis"
steps:
  - ["Original Cost", 400000]
  - ["Sale Proceeds", -210000]
  - ["=Ignored Loss", 0]
  - ["Transferred Cost", 0]
  - ["Bonus Sale (2027)", 260000]
  - ["Less Deemed Cost", -190000]
  - ["=Net Gain (2027)", 0]
prefix: "₹"
caption: "Economic profit across the full cycle is ₹70,000 (₹2.10L + ₹2.60L − ₹4.00L). Section 175 simply stops you claiming a ₹1.90L loss upfront."
```

## When dividend stripping still bites (REITs, InvITs & exemptions)

Since corporate equity dividends became taxable in shareholders' hands from FY 2020-21, most retail equity investors assume dividend stripping is obsolete. That is a mistake when portfolios hold **business trusts** (listed REITs and InvITs), certain tax-free infrastructure distributions, or cross-border exempt structures.

A REIT or InvIT payout typically splits into three buckets inside its annual Form 64A statement: taxable interest, taxable or exempt dividend (depending on whether the SPV opted for the concessional corporate tax regime), and capital repayment. If a payout qualifies as **exempt dividend income**, buying units within 3 months before the record date and selling within **9 months** afterward triggers Section 175(8)—permanently disallowing any resulting loss up to the exempt payout received.

::: example Illustrative dividend-stripping check on a listed InvIT unit
Suppose an investor buys 10,000 units of an InvIT at ₹120 (₹12,00,000) one month before record date, collects ₹80,000 of **exempt** dividend (₹8/unit), and sells 4 months later at ₹110 (₹11,00,000). Gross capital loss = ₹1,00,000. Under Section 175(8), **₹80,000 of that loss is permanently disallowed** (cannot be added to cost basis either). Only the remaining **₹20,000** qualifies as a genuine capital loss.
:::

## Watch-outs for active desks, PMS, and brokers

Automated broker tax P&L reports frequently miss Section 175 adjustments, especially when investors trade the same scrip across multiple corporate-action cycles or multiple demat accounts. Three operational traps dominate real tax assessments:

1. **FIFO mismatches on partial exits.** Suppose you bought 500 original shares *4 months* before the record date (outside the trap) and 500 *1 month* before (inside the trap). Selling 700 shares clears the safe 500 first, pulling 200 trapped shares into Section 175 while keeping the other 300 safe.
2. **Double-taxing yourself on future exit.** Because most brokerage portals hard-code bonus-share cost as **₹0**, failing to record the Section 175(10) deemed cost in your permanent tax ledger causes you to overpay capital gains tax when the bonus shares are finally sold years later—sometimes decades after the original trade.
3. **Separate-demat tracking.** FIFO and holding-period tracking run per demat account, while Section 175 applies at the **taxpayer (PAN) level**. Holding original shares in Demat A and bonus shares in Demat B does not sidestep the anti-avoidance rule.

## Difference between genuine tax-loss harvesting and stripping

Legitimate tax-loss harvesting sells underperforming positions on a sound economic basis to realise genuine economic losses before 31 March—see [set-off and carry-forward of losses](/blog/set-off-and-carry-forward-losses-india/) and [AIS and Form 26AS reconciliation](/blog/ais-form-26as-capital-gains-india/). Stripping, by contrast, relies on a mechanical price drop caused by a dividend payout or bonus allotment where economic wealth never actually declined.

::: warn Penalty risk and GAAR overlay
Claiming a loss that is barred by Section 175—even because you copied a broker's P&L PDF verbatim—exposes the return to disallowance, interest, and under-reporting penalties. Note also that **General Anti-Avoidance Rules (GAAR)** can apply independently if an arrangement lacks commercial substance beyond tax benefits, even outside the 3-month/9-month calendar window.
:::

Always maintain an off-broker corporate-action cost register showing original acquisition date, record date, sale date, ignored loss, and deferred bonus cost per ISIN, and have your chartered accountant sign off before filing.
