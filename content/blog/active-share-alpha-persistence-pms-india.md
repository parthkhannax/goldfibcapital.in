---
slug: active-share-alpha-persistence-pms-india
title: "Active Share & Alpha Persistence in Indian PMS: Separating Skill from Closet Indexing"
seo_title: "Active Share & Alpha Persistence in Indian PMS"
short: "Active share & PMS alpha persistence"
description: "How active share detects closet indexing in Indian PMS and equity funds, why alpha rarely persists across cycles, and how to test manager skill."
cluster: funds-aif
level: intermediate
order: 27
date: '2026-12-23'
keywords:
  - "active share indian pms mutual funds"
  - "closet indexing india equity funds"
  - "alpha persistence pms india"
  - "how to evaluate pms manager skill"
  - "information ratio vs active share"
  - "spiva india active vs passive"
answer: "Active share measures the percentage of a portfolio's holdings that differ from its benchmark index—0% means an exact index clone, while 100% means zero overlap. High active share is necessary to beat an index after fees, especially in expensive Indian PMS mandates, but it does not guarantee positive alpha. Testing alpha persistence requires multi-cycle rolling returns net of fees and taxes."
takeaways:
  - "Active share below 60% in a high-fee fund often signals closet indexing, where clients pay active fees for benchmark-like returns."
  - "High active share expands both upside alpha potential and downside tracking error—it measures difference, not skill."
  - "Historical alpha in Indian equities decays quickly when AUM scales past a strategy's liquidity sweet spot."
  - "Combine active share with net-of-fee rolling excess returns, information ratio, and portfolio churn before hiring a PMS."
faq:
  - q: "What is the exact formula for Active Share?"
    a: "Active share equals one-half the sum of the absolute differences between a portfolio's stock weights and the benchmark's stock weights: 0.5 × Σ |w_portfolio − w_benchmark|. Because overweight and underweight positions offset each other, dividing by two keeps the score between 0% and 100%."
  - q: "Is an active share of 90% automatically better than 65%?"
    a: "No. A high-active-share manager can underperform just as dramatically as they can outperform. High active share only confirms the manager is making differentiated bets that could theoretically justify an active fee."
  - q: "Why does PMS alpha often fade after a strong 3-year streak?"
    a: "Mean reversion in style factors (like small-cap momentum or quality), rapid AUM growth reducing agility, and higher market impact costs frequently compress excess returns after peak marketing periods."
  - q: "How do SEBI's 2026 PMS regulations affect fee and performance transparency?"
    a: "SEBI's Portfolio Managers Regulations, 2026 (effective April 2027) tighten standardised reporting and disclosure of time-weighted returns, making it easier for ₹50 lakh+ investors to verify whether managers earn excess returns net of fees relative to prescribed benchmarks."
cta:
  heading: "Auditing whether your active fees buy real differentiation?"
  body: "Goldfib Capital runs holdings-level overlap, active share, and rolling excess-return audits across PMS and mutual fund books. Research only—not investment advice."
  subject: "PMS active share audit"
sources:
  - title: "CFA Institute: Active Share and Closet Indexing Research"
    url: "https://www.cfainstitute.org/en/research/foundation/2017/active-share-and-mutual-fund-performance"
  - title: "SEBI: Portfolio Managers Regulatory Framework & Disclosures"
    url: "https://www.sebi.gov.in/legal/regulations.html"
  - title: "NSE India: Broad Market Indices (Benchmark Weight Methodology)"
    url: "https://www.nseindia.com/products-services/indices-nifty50-index"
---

## Why high fees fail without differentiation

If a manager charges 2.0%–2.5% annually on a ₹50 lakh PMS account while holding 70% of the same stocks in the same weights as the Nifty 50 or BSE 500, the remaining 30% of active bets must beat the index by roughly **7% to 8% per year** just to break even on fees. Economists call this trap **closet indexing**. **Active share**—introduced by Cremers and Petajisto—quantifies how differently a portfolio is actually positioned compared to its benchmark.

For Indian HNI allocators comparing [PMS vs AIF vs direct equity](/blog/pms-vs-aif-vs-direct-equity-india/), active share is the fastest opening filter. A low-cost index fund should aim for near-0% active share; an expensive discretionary PMS should prove it is taking deliberate, high-conviction positions that cannot be replicated for 10–20 basis points.

## Calculating active share and interpreting zones

Active share is computed as `0.5 × Σ |w_fund − w_index|` across every stock in the portfolio and benchmark combined. Dividing by two ensures that shifting 10% out of HDFC Bank and 10% into a mid-cap industrial counts as 10% active share, not 20%.

| Active Share Band | Typical Vehicle Profile | Tracking Error Expectation | What It Means for Fee Justification |
|---|---|---|---|
| **0% – 20%** | Index funds & ETFs | Very low (<0.5%–1%) | Justifies ultra-low passive fees only |
| **20% – 60%** | Closet indexers / large-cap core | Low to moderate (2%–4%) | Hard to justify 2%+ PMS fees net of costs |
| **60% – 80%** | Moderately active flexi-cap funds | Moderate (4%–7%) | Viable if paired with strong risk control |
| **80% – 100%** | Concentrated PMS / thematic / small-cap | High (7%–12%+) | Truly differentiated; demands deep diligence |

```viz
type: quadrant
title: "Illustrative mapping: Active share vs annualised fee drag"
x_label: "Active Share (portfolio differentiation %)"
y_label: "Total Annual Fee Drag (higher = costlier)"
quadrants: ["Closet Index Trap · Overpaying", "High-Conviction Active · Earn the fee", "Efficient Passive · Core beta", "Concentrated Bargain · Rare"]
points:
  - {label: "Nifty 50 Index Fund", x: 0.08, y: 0.12}
  - {label: "Smart-Beta Factor ETF", x: 0.45, y: 0.18}
  - {label: "Large-Cap Closet PMS", x: 0.48, y: 0.78}
  - {label: "Flexi-Cap Direct MF", x: 0.68, y: 0.34}
  - {label: "Concentrated PMS (Fixed Fee)", x: 0.88, y: 0.72, hl: true}
  - {label: "Focused Mid-Cap SIF", x: 0.82, y: 0.56}
caption: "Illustrative conceptual map. Active share measures differentiation, not guaranteed outperformance."
```

Remember: if a portfolio invests heavily in off-benchmark small-caps simply because it tracks the Nifty 50 instead of the Nifty Smallcap 250, its active share will look artificially huge. **Always benchmark a manager against its true style universe**, not an easy large-cap index.

## Alpha persistence: why last year's winner rarely repeats

Finding high active share is easy; confirming **alpha persistence**—whether positive excess return repeats across changing market regimes—is far harder. Most Indian PMS pitchbooks highlight a trailing 3-year or since-inception window that coincides with a single favourable factor cycle (such as post-2020 small-cap momentum or PSU rerating).

When allocators test rolling 3-year excess returns net of fees, three structural forces erode persistence:

1. **Factor crowding and mean reversion:** A manager who won by owning rich-multiple quality or cyclical value sees alpha reverse once valuations compress.
2. **AUM bloat and capacity drag:** Moving ₹300 crore into mid-caps is effortless; deploying ₹8,000 crore creates market impact cost, widens entry prices, and pushes the manager toward larger, lower-alpha names.
3. **Churn and tax drag:** High portfolio turnover in PMS accounts triggers realised capital gains inside the client's PAN each year, shrinking compounding speed—a dynamic we unpack in [PMS vs mutual fund tax drag and churn math](/blog/pms-vs-mutual-fund-tax-drag-churn-math/).

```viz
type: bars
title: "Illustrative share of top-quartile active strategies staying top-quartile"
data:
  - ["Year 1 → Year 2", 42]
  - ["Year 1 → Year 3", 28]
  - ["Year 1 → Year 4", 19]
  - ["Year 1 → Year 5", 14]
unit: "%"
decimals: 0
highlight: ["Year 1 → Year 5"]
caption: "Illustrative persistence decay pattern reflecting global empirical research (not specific to one Indian fund)."
```

## Separating skill from style luck in PMS diligence

To judge whether a manager's past outperformance reflects repeatable research edge rather than lucky sector or cap-size tilts, combine active share with **rolling Information Ratio** (`Excess Return ÷ Tracking Error`) and attribution breakdowns. Under SEBI's updated Portfolio Managers Regulations, 2026 (taking effect April 2027), investors should demand standardised net-of-fee [TWRR](/blog/twrr-vs-xirr-pms-returns/) versus the exact strategy benchmark, plus annual turnover ratios.

In institutional diligence, active share serves as the opening question and alpha attribution provides the answer. Walk through the manager's last three calendar years across three distinct buckets:

- **Allocation effect:** Did the manager gain by holding more mid-caps, IT, or PSU banks than the benchmark during a favourable macro wave? Style bets can look brilliant briefly and reverse sharply when valuations normalise.
- **Selection effect:** Within identical sectors and market-cap bands, did the specific companies chosen consistently beat their peer median on earnings delivery and share-price performance? True stock-picking skill lives here.
- **Fee and churn drag:** After subtracting fixed fees, performance carry, brokerage, STT, and realised capital gains tax triggered inside your demat account, how much net alpha actually survived?

For example, suppose an illustrative ₹50 lakh PMS claims 4% annualised outperformance over a broad benchmark during a strong small-cap cycle. If 2.5% came simply from owning smaller-cap stocks, 0.8% came from a single overweight sector, and 1.8% went to higher fees and tax leakage, the investor effectively paid active fees for **negative net idiosyncratic alpha**. Compare that result directly against a low-cost market-cap index fund or factor ETF carrying minimal tracking drag.

::: note
**Diligence rule of thumb:** Before signing a PMS agreement, examine the top 10 holdings and sector weights against the benchmark *and* against your existing mutual funds. Many HNIs inadvertently pay PMS performance fees on portfolios that overlap 45% with low-cost mutual funds they already own. See [PMS fixed fee vs performance fee](/blog/pms-fixed-fee-vs-performance-fee-india/) to model how fee structures interact with active alpha.
:::

Finally, monitor **team stability and capacity discipline**. When a star fund manager departs or a mid-cap strategy doubles AUM within 18 months, historical active share and alpha persistence often change abruptly. Ask every prospective manager in writing what AUM cap closes the strategy to fresh inflows, how much personal capital the investment team holds inside the same strategy, and how client-level returns disperse between the oldest and newest accounts on the exact same start dates.

::: warn
**Educational disclaimer:** Numerical examples and persistence bands are illustrative frameworks for institutional diligence only. Goldfib Capital does not recommend specific funds or provide SEBI-registered investment advice.
:::
