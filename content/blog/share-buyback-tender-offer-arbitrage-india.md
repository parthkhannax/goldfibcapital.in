---
slug: share-buyback-tender-offer-arbitrage-india
title: "Tender-Offer Share Buybacks in India: Acceptance Ratio Math & 2026 Tax Impact"
seo_title: "Share Buyback Tender Offer Arbitrage & 2026 Tax Rules"
short: "Buyback arbitrage & 2026 tax"
description: "Indian tender-offer share buybacks after Budget 2026: 15% retail quota, acceptance ratio math, capital gains tax reversal, and promoter 22%/30% levy."
cluster: ipo
level: intermediate
order: 36
date: '2026-12-23'
keywords: [share buyback tender offer India, buyback acceptance ratio math, buyback tax 2026 India, Budget 2026 buyback capital gains, promoter buyback tax 22 30 percent, small shareholder 15 percent buyback]
answer: "Effective April 1, 2026 under Union Budget 2026 (Income-tax Act 2025 framework), India reversed the short-lived deemed-dividend buyback tax back to capital gains for general shareholders—taxing only net profit (buyback price minus cost). Promoters face an anti-arbitrage effective tax of 22% (corporate) or 30% (non-corporate). Tender arbitrage still hinges on the 15% small-shareholder quota and actual acceptance ratio."
takeaways:
  - "April 2026 tax reversal: retail and non-promoter shareholders pay standard capital gains tax (consideration minus cost), ending the harsh gross-proceeds deemed-dividend regime."
  - "Promoter anti-arbitrage levy: corporate promoters face 22% effective tax and non-corporate promoters face 30% effective tax on buyback gains to curb dividend-tax avoidance."
  - "Small-shareholder edge: holdings valued ≤₹2 lakh on the record date enter a reserved 15% pool, historically yielding higher acceptance ratios than general-category institutions."
  - "True profit = blended exit: never value a buyback solely at the tender price—model the unaccepted shares selling back into post-record-date spot price."
faq:
  - q: "How are share buybacks taxed for retail investors in India after April 1, 2026?"
    a: "Under Budget 2026 changes effective April 1, 2026, buyback proceeds received by retail and non-promoter shareholders are taxed as Capital Gains—meaning you pay tax strictly on the net gain (buyback price minus purchase cost), not the entire gross payout. Standard STCG/LTCG holding-period rules apply."
  - q: "Why did Budget 2026 impose 22% and 30% effective tax rates exclusively on promoters?"
    a: "To close tax arbitrage where promoters could extract company cash via buybacks at lower capital-gains rates instead of paying regular dividends taxable at slab rates. Corporate promoters now face 22% effective tax and non-corporate promoters (individuals, HUFs, trusts) face 30% effective tax on buyback gains."
  - q: "Who qualifies as a 'small shareholder' for the 15% reserved buyback quota?"
    a: "Under SEBI (Buy-back of Securities) Regulations, any shareholder whose total equity holding in the company has a market value of ₹2 lakh or less on the record date qualifies for the reserved category (15% of total buyback size, or higher if small shareholders' entitlement exceeds 15%)."
  - q: "What is the difference between Entitlement Ratio and Acceptance Ratio?"
    a: "The Entitlement Ratio is the minimum guaranteed fraction of your shares the company promises to accept based on all eligible holdings on the record date. The Acceptance Ratio is the final actual percentage accepted—almost always higher than entitlement because many eligible investors forget or choose not to tender their shares."
cta:
  heading: "Modelling net post-tax returns on an upcoming tender buyback?"
  body: "Goldfib computes record-date retail crowding, historical non-tender rates, and break-even unaccepted share prices for HNW and family office desks."
  subject: "Buyback arbitrage modelling memo"
sources:
  - title: "PIB — Union Budget 2026 Key Direct Tax Proposals (Share Buyback Taxation)"
    url: "https://www.pib.gov.in/"
  - title: "SEBI (Buy-back of Securities) Regulations, 2018 — Tender Offer Route"
    url: "https://www.sebi.gov.in/legal/regulations/sep-2018/securities-and-exchange-board-of-india-buy-back-of-securities-regulations-2018_40301.html"
  - title: "Income Tax Department of India — Capital Gains & Buyback Framework"
    url: "https://www.incometaxindia.gov.in/"
---

For Indian IT majors, PSUs, and cash-rich industrial firms, **tender-offer share buybacks** have long offered retail investors one of the most structured special-situations trades in public equities. Between October 2024 and March 2026, however, the punitive "deemed dividend" rule (taxing 100% of gross buyback cash at slab rates!) temporarily killed retail tender arbitrage.

**Union Budget 2026 (effective April 1, 2026)** brought the strategy roaring back—restoring **capital gains taxation** for public shareholders while ring-fencing promoters with steep anti-arbitrage rates. That makes understanding **record-date math, acceptance ratios, and post-tax break-even** essential again.

## Three Tax Regimes Compared: 2019–2024 vs 2024–2026 vs Post-April 2026

| Regime Period | Who Pays Tax | Tax Base | General / Retail Effective Tax | Promoter Effective Tax |
|---|---|---|---|---|
| Jul 2019 – Sep 2024 | **Company** (Sec 115QA) | Buyback price − issue price | 0% in hands (~23.3% corp drag) | Same (paid by company) |
| Oct 2024 – Mar 2026 | **Shareholder** (Deemed Div.) | **100% of gross proceeds** | Slab rate (up to 30%+) + cap loss | Slab rate + cap loss |
| **Apr 1, 2026 onward (Budget 2026)** | **Shareholder** (Capital Gains) | **Net gain** (Buyback − Cost) | Standard **STCG / LTCG** rates | **22%** corp / **30%** non-corp |

::: note Why the April 2026 Shift Rescues Retail Arbitrage
Suppose you buy a stock at **₹900** and tender it into a **₹1,000** buyback (profit = **₹100**). Under the Oct 2024–Mar 2026 deemed-dividend trap, a 30%-slab investor paid **₹300 tax on ₹1,000 gross cash**—turning a ₹100 profit into a **-₹200 cash loss** (while carrying a separate ₹900 capital loss!). Post-April 2026, tax applies *only* to the **₹100 net gain**—making short-term tender arbitrage economically viable again.
:::

## Small-Shareholder Quota: Entitlement vs Acceptance Math

SEBI mandates that **15% of every tender-offer buyback** be reserved for **small shareholders**—investors holding shares worth **₹2,00,000 or less** on the record date (based on closing price on the stock exchange with highest volume).

Arbitrageurs exploit two structural inefficiencies:
1. **Retail crowding vs non-tender apathy**: Even in headline IT buybacks, 25%–50% of eligible retail shareholders ignore broker emails and fail to tender—boosting the **final Acceptance Ratio** significantly above the published **Entitlement Ratio**.
2. **Sizing just below ₹2 lakh**: Buying ₹1,90,000 worth of shares pre-record-date (leaving a cushion in case the stock rallies 5% on record date!) lands you inside the **15% reserved bucket** instead of the fiercely contested **85% general bucket** dominated by institutions.

::: example Illustrative Buyback Arbitrage & Break-Even Calculation
Assume CashTech trades at **₹1,000/share** and announces a tender buyback at **₹1,200/share** (20% premium).
- You buy **180 shares at ₹1,000** (`₹1,80,000`, comfortably ≤₹2 lakh on record date).
- Published small-shareholder Entitlement Ratio: **25%** (45 shares guaranteed).
- Suppose non-tendering raises actual **Acceptance Ratio to 40%** (**72 shares accepted** at ₹1,200; **108 shares returned**).
- You sell the **108 unaccepted shares** post-buyback at **₹960** (4% post-record-date dip).

**Gross P&L check:**
- Accepted shares gain: `72 × (₹1,200 − ₹1,000) = +₹14,400`.
- Unaccepted shares loss: `108 × (₹960 − ₹1,000) = -₹4,320`.
- **Net pre-tax profit**: `+₹10,080` on `₹1,80,000` capital = **+5.6% absolute** (~28%–35% annualised over a 6–10 week cycle, before brokerage/STT/tax).
- **Break-even exit price** on unaccepted 108 shares: `₹1,000 − (₹14,400 ÷ 108) = ₹866.67` (**-13.3%** cushion below entry!).
:::

```viz
type: waterfall
title: "Illustrative tender-offer buyback P&L walk on ₹1,80,000 small-shareholder trade (₹)"
steps:
  - ["Accepted (72 sh × +₹200)", 14400]
  - ["Unaccepted (108 sh × -₹40)", -4320]
  - ["=Gross Trade Profit", 10080]
  - ["Est. STT, Fees & STCG", -2250]
  - ["=Net Post-Tax Profit", 7830]
prefix: "₹"
caption: "Illustrative post-April 2026 STCG math (20% STCG + est. fees). Assumes 40% acceptance and ₹960 exit on returned shares."
```

## Five Risk Checks Before Entering a Buyback Trade

```viz
type: bars
title: "Key sensitivity: net return (%) across acceptance ratios (entry ₹1,000, exit ₹960, buyback ₹1,200)"
data:
  - ["20% Acceptance (Worst Case)", 1.1]
  - ["30% Acceptance (Conservative)", 3.4]
  - ["40% Acceptance (Base Case)", 5.6]
  - ["55% Acceptance (High Apathy)", 9.0]
  - ["70% Acceptance (Low Retail Base)", 12.4]
highlight: ["40% Acceptance (Base Case)"]
unit: "%"
label_width: 245
caption: "Illustrative pre-tax return sensitivity. Below ~16.7% acceptance at a ₹960 exit price, the trade turns negative."
```

1. **Watch the record-date breach**: If your pre-record-date purchase costs ₹1,96,000 and the stock pops 3% on record date to ₹2,01,880, you get bumped out of the 15% small-shareholder pool into the general pool! Leave a **7%–10% buffer** below ₹2 lakh.
2. **Avoid heavy-retail fan favourites when premiums shrink**: Popular retail stocks draw huge pre-record-date arb crowds, crushing acceptance ratios to 10%–18%.
3. **Check whether promoters participate**: Promoters facing the new **22% / 30% Budget 2026 tax** may *skip* tendering—dramatically shrinking the denominator in the general pool, though small-shareholder math depends strictly on ≤₹2L holders.
4. **Separate buyback cash from operational decay**: Always verify that the buyback is funded from genuine free cash flow—not fresh debt or asset sales masking falling EBITDA or hidden [contingent liabilities](/blog/analyzing-contingent-liabilities-notes-accounts/). Companies shrinking equity while margins erode often hand back a 5% tender gain only to drop 20% post-record-date.
5. **Respect T+1 settlement before record date**: Because Indian equities settle on **T+1**, you must buy at least one trading day *before* the record date so shares sit in your demat account at closing snapshot. Always confirm broker tender-window cutoffs—missing the bidding portal deadline leaves you holding unaccepted shares past the post-buyback dip.
6. **Compare against alternative special situations**: Keep dry powder flexible across tender buybacks and [fixed-price delisting offers](/blog/sebi-fixed-price-delisting-rules-floor-price/), which carry higher spreads yet binary 90%-threshold risk.

## Portfolio Role: Cash-Management Alpha for Family Offices

Used selectively on high-ROCE, debt-free cash generators—where the company itself wants to retire undervalued shares rather than merely manufacture temporary support—tender buybacks offer **equity-light, short-duration returns** uncorrelated with macro headlines. Model your unaccepted-share break-even price conservatively, leave a comfortable ₹2 lakh buffer on record date, and track post-April 2026 capital-gains holding periods (STCG vs LTCG) so taxes never erase the tender spread. Remember also to verify the exact announcement-to-settlement calendar inside the Letter of Offer: tying up capital for 10 weeks versus 5 weeks halves annualised IRR even when the gross rupee payout looks identical on paper. Keep a disciplined position cap per issuer so one unexpected earnings warning during the tender window never damages portfolio-level liquidity.
