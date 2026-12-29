---
slug: magic-formula-roce-earnings-yield-india
title: "Greenblatt's Magic Formula in India: Adapting ROCE and Earnings Yield for NSE Equities"
seo_title: "Magic Formula in India: ROCE & Earnings Yield Guide"
short: "Magic Formula investing in India"
description: "Adapt Joel Greenblatt's Magic Formula (ROC + Earnings Yield) to Indian stocks: compute true EBIT/EV, adjust net working capital, and avoid cyclical traps."
cluster: research
level: beginner
order: 53
date: '2026-12-23'
keywords:
  - Magic Formula India stocks
  - ROCE earnings yield Greenblatt India
  - EBIT to Enterprise Value India
  - quantitative value investing NSE
  - Return on Capital Employed formula
  - Indian equity quality value screen
answer: "Joel Greenblatt's Magic Formula ranks non-financial stocks simultaneously by Return on Capital (EBIT / [Net Working Capital + Net Fixed Assets]) and Earnings Yield (EBIT / Enterprise Value), selecting businesses with the lowest combined rank. In India, the screen excels at surfacing cash-rich, capital-light compounders at reasonable prices, but needs adjustments for Ind AS 116 leases, CWIP, cyclical peaks, and promoter governance."
takeaways:
  - "Using EBIT / EV instead of P/E neutralises differences in corporate debt levels and effective Indian tax rates across sectors."
  - "Greenblatt's denominator uses tangible invested operating capital (Net Working Capital + Net Fixed Assets), stripping out excess cash and goodwill distortions."
  - "Raw Magic Formula screens overweight PSU miners, sugar, and commodity cyclicals at peak margins—apply 5-year average EBIT before ranking."
  - "Add mandatory forensic gates (OCF conversion > 70%, low promoter pledge, clean RPTs) because the formula cannot detect governance risk on its own."
faq:
  - q: "What are the exact two formulas in Greenblatt's Magic Formula?"
    a: "Return on Capital (ROC) = EBIT / (Net Working Capital + Net Fixed Assets), measuring operating return on tangible business assets. Earnings Yield = EBIT / Enterprise Value, measuring pre-tax operating earnings paid per rupee spent acquiring the entire company (debt plus equity minus free cash)."
  - q: "Why does the Magic Formula exclude banks, NBFCs, and utilities?"
    a: "Financial institutions treat debt and cash as core operating inventory, making Enterprise Value and traditional Net Working Capital meaningless. Regulated Indian utilities earn capped returns on equity set by CERC/SERC tariffs, distorting capital-efficiency rankings relative to unregulated competitive businesses."
  - q: "How does Greenblatt's ROC differ from standard Indian screener ROCE?"
    a: "Standard screeners often define Capital Employed as Total Assets minus Current Liabilities (which includes goodwill, CWIP, and idle treasury cash/mutual funds). Greenblatt strips out excess cash and goodwill to measure pure tangible operating efficiency, preventing cash-hoarding companies from looking artificially mediocre."
  - q: "Why does the Magic Formula underperform for multi-year stretches in India?"
    a: "Because it buys cheap, temporarily out-of-favour businesses alongside high-ROCE names, the strategy frequently lags momentum-driven growth rallies—such as high-multiple Indian consumer or defence bull runs. Historically, it requires strict diversification (20–30 stocks) and a 3-to-5-year holding horizon."
cta:
  heading: "Want a cycle-adjusted Magic Formula leaderboard for NSE 500?"
  body: "Goldfib Capital ranks Indian listed equities on normalised ROC, EV/EBIT earnings yield, Ind AS 116 adjustments, and mandatory governance filters."
  subject: "Magic Formula NSE screen enquiry"
sources:
  - title: "CFA Institute — Active Equity Investing and Factor Strategies"
    url: "https://www.cfainstitute.org/"
  - title: "NSE India — Nifty Indices Fundamentals and Fact Sheets"
    url: "https://www.nseindia.com/"
  - title: "Ministry of Corporate Affairs — Indian Accounting Standards (Ind AS)"
    url: "https://www.mca.gov.in/"
---

Buying "good companies at cheap prices" sounds effortless until you attempt to quantify both terms simultaneously. In *The Little Book That Beats the Market*, Joel Greenblatt distilled that philosophy into two complementary metrics—**Return on Capital** and **Earnings Yield**—ranked together to remove emotional bias.

When adapted thoughtfully to **NSE/BSE equities**, the Magic Formula cuts straight through leverage tricks and tax distortions. Yet running it blindly on Indian screener exports traps investors inside peak-cycle PSUs and governance landmines.

## The two Magic Formula ratios and clean Ind AS definitions

Greenblatt deliberately chose **EBIT** (Earnings Before Interest and Taxes) in both numerators so heavily indebted companies and zero-debt companies compete on an apples-to-apples operating basis. Stripping out financing choices and temporary tax holidays exposes core economic returns on tangible capital directly.

- `Return on Capital (ROC) = EBIT / (Net Working Capital + Net Fixed Assets)`
- `Earnings Yield = EBIT / Enterprise Value`
- `Combined Rank = Rank(ROC) + Rank(Earnings Yield)` *(lower sum = stronger candidate)*

| Component | Raw Screener Shortcut | Clean Indian Institutional Adjustment |
| --- | --- | --- |
| EBIT | Operating Profit incl. Other Inc. | Core EBIT (strip treasury MTM & one-offs) |
| Net Working Capital | Current Assets − Current Liab. | Excl. cash, ST debt, & restricted deposits |
| Net Fixed Assets | Gross Block − Accum. Depr. | Excl. land revaluations; watch CWIP |
| Enterprise Value | Market Cap + Debt − Cash | Add leases (Ind AS 116) & minority int. |

For detailed adjustments to the EV denominator, revisit our [EV/EBITDA multiple traps guide](/blog/ev-ebitda-multiple-traps-indian-equities/), and compare operating returns against [ROIC vs ROE DuPont decomposition](/blog/roic-vs-roe-dupont-decomposition-india/).

## Visualising the Magic Formula sweet spot on Indian equities

Plotting normalised ROC against Earnings Yield splits the NSE non-financial universe cleanly into four distinct economic buckets. The Magic Formula systematically hunts inside the upper-right quadrant: durable, capital-light businesses temporarily priced below historical averages due to sentiment dips or short-term macro headwinds.

```viz
type: quadrant
title: "Illustrative Magic Formula map: Indian non-financial mid-caps"
x_label: "Return on Capital — ROC (%)"
y_label: "Earnings Yield — EBIT/EV (%)"
quadrants: ["CHEAP / LOW QUALITY", "MAGIC FORMULA SWEET SPOT", "EXPENSIVE / WEAK", "QUALITY AT FULL PRICE"]
points:
  - label: "IT Exporter A (42% ROC, 8.8% EY)"
    x: 0.84
    y: 0.72
    hl: true
  - label: "Auto Parts B (28% ROC, 9.6% EY)"
    x: 0.62
    y: 0.80
    hl: true
  - label: "FMCG Giant C (46% ROC, 2.8% EY)"
    x: 0.90
    y: 0.16
  - label: "PSU Miner D (18% ROC, 13.5% EY)"
    x: 0.36
    y: 0.90
  - label: "Specialty Chem E (14% ROC, 4.1% EY)"
    x: 0.28
    y: 0.28
  - label: "Pharma Lab F (31% ROC, 7.2% EY)"
    x: 0.68
    y: 0.56
    hl: true
caption: "Illustrative NSE mid-cap positioning. The formula avoids both expensive FMCG giants (low EY) and weak low-ROC cyclicals, concentrating in the top-right sweet spot."
```

:::example Illustrative rupee worked example: ranking two Indian mid-caps
Compare two illustrative NSE manufacturers with identical **₹1,000 crore** Enterprise Value:

- **Company X (Precision Fasteners):** Core EBIT **₹110 crore**, Net Working Capital **₹150 crore**, Net Fixed Assets **₹210 crore**.
  - `ROC = 110 / (150 + 210) = 30.6%` *(strong rank)*
  - `Earnings Yield = 110 / 1,000 = 11.0%` *(strong rank)*
- **Company Y (Commodity Cable Maker):** Core EBIT **₹130 crore**, Net Working Capital **₹380 crore**, Net Fixed Assets **₹520 crore**.
  - `ROC = 130 / (380 + 520) = 14.4%` *(mediocre rank)*
  - `Earnings Yield = 130 / 1,000 = 13.0%` *(top rank)*

Even though Company Y prints a higher raw Earnings Yield (13% vs 11%), Company X earns more than double the operating return per rupee tied up in working capital and machinery—making Company X the superior combined Magic Formula rank with far lower reinvestment burden.
:::

## Adapted 5-step Magic Formula workflow for Indian portfolios

Mechanical U.S.-style backtests break down quickly in India because of cyclical commodity swings, promoter pledges, and thin liquidity in sub-₹1,000 crore stocks. Running a five-step institutional pipeline prevents those classic leaks:

```viz
type: flow
title: "Adapted 5-step Magic Formula workflow for NSE/BSE equities"
steps:
  - title: "Universe & liquidity filter"
    tag: "STEP 01"
    sub: "Keep non-financial, non-utility listed stocks above ₹1,500 Cr market cap with adequate daily volume."
  - title: "Normalise EBIT & EV"
    tag: "STEP 02"
    sub: "Use 5-year median margins for cyclicals; strip other income; add Ind AS 116 leases and minority interest."
  - title: "Compute & sum ranks"
    tag: "STEP 03"
    sub: "Rank universe on ROC = EBIT/(NWC+NFA) and EY = EBIT/EV; select top 40–50 lowest combined ranks."
  - title: "Apply forensic & governance gates"
    tag: "STEP 04"
    sub: "Reject promoter pledge >10%, 3Y OCF/EBITDA <65%, Beneish M-Score >−1.78, or heavy related-party loans."
  - title: "Diversified hold & annual rebalance"
    tag: "STEP 05"
    sub: "Build 20–25 equal-weighted positions across sectors; rebalance annually after Q4 audited results."
caption: "Institutional Indian adaptation adding normalisation, Ind AS 116 alignment, and mandatory forensic filters on top of Greenblatt's core two-factor rank."
```

## Key limitations and Indian traps to avoid

Even with clean formulas, mechanical factor rankings inherit stubborn blind spots inside India's promoter-led, cyclical equity market. Inspect four recurring failure modes before allocating real capital to top-decile Magic Formula outputs—remembering that the cheapest high-ROC stocks often reflect unresolved regulatory, cycle, or governance discounts.

- **Peak-cycle mirage:** Metals, chemicals, sugar, and shipping dominate the top 20 every time product spreads hit 10-year highs. Always cross-check `Earnings Yield` using a five-to-seven-year average EBIT margin.
- **Asset-light working-capital negative bias:** Great consumer FMCG or digital platforms operate with *negative* Net Working Capital, pushing denominator `(NWC + NFA)` close to zero or negative and producing absurd 400% ROC figures. Cap ROC ranks or inspect FCF yield instead.
- **Wasting-asset PSU traps:** Companies with shrinking reserve life or structural regulatory risk (such as tobacco excise shocks or sunset fuel segments) often display high ROC and high EY indefinitely without ever re-rating.
- **Governance blind spot:** Remember that numerical screens cannot read Board minutes or promoter capital-allocation history—screen every finalist using our [management governance scorecard](/blog/management-governance-scorecard-india-equities/) and [Piotroski F-Score](/blog/piotroski-f-score-indian-stock-screening/).

:::note Tax-aware rebalancing and position sizing in India
In India, holding each Magic Formula tranche for slightly more than **12 months** qualifies realised gains for long-term capital gains tax rather than higher short-term rates, meaningfully improving compounding efficiency after friction. Stagger initial capital deployment over four quarterly tranches of 5–6 names each (building a 20–25 stock basket) so entry timing never hinges on a single market peak or mid-cap drawdown.
:::

## Comparing Magic Formula against pure low-P/E and quality screens

Understanding why the dual-rank approach beats single-factor screens helps investors stay disciplined during uncomfortable lag periods. Pure low-P/E strategies buy low-return capital destroyers, while pure high-ROCE strategies routinely overpay at 60x–80x multiples—leaving the combined rank as a balanced institutional middle ground across full Indian market cycles.

| Strategy | Valuation Anchor | Quality Filter | Typical Bull-Market Behavior | Main Drawdown Risk |
| --- | --- | --- | --- | --- |
| Pure Low P/E | Cheap headline earnings | None | Lags growth rallies | Value traps & high debt |
| Pure High ROCE | None (often 50x+ P/E) | Strong ROCE | Leads quality runs | Severe multiple compression |
| Magic Formula (India adj.) | High EBIT / EV yield | High tangible ROC | Balanced mid-cap capture | 1–3 yr style underperformance |

Pair this screen with annual report audits covering **SEBI LODR** disclosures, **Ind AS 116** lease capitalisation, and pending **CWIP** expansions before executing final portfolio trades.
