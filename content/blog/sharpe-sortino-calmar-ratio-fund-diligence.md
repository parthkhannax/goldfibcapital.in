---
slug: sharpe-sortino-calmar-ratio-fund-diligence
title: "Sharpe, Sortino & Calmar Ratios: Risk-Adjusted Fund Diligence in India"
seo_title: "Sharpe, Sortino & Calmar Ratios for Fund Diligence"
short: "Sharpe, Sortino & Calmar ratio math"
description: "Learn how to compare Indian mutual funds, PMS, and SIFs using Sharpe, Sortino, and Calmar ratios with worked illustrative examples and key pitfalls."
cluster: funds-aif
level: beginner
order: 25
date: '2026-12-23'
keywords:
  - "sharpe vs sortino vs calmar ratio"
  - "risk adjusted returns fund diligence india"
  - "sortino ratio mutual fund pms"
  - "calmar ratio drawdown india"
  - "how to compare pms performance"
  - "standard deviation vs downside deviation"
answer: "Sharpe, Sortino, and Calmar ratios measure how much return a fund earns per unit of risk. Sharpe penalises all volatility above the risk-free rate, Sortino penalises only downside volatility below a target, and Calmar divides annualised return by maximum drawdown. Using all three together prevents mistaking concentrated luck for repeatable skill."
takeaways:
  - "Sharpe ratio uses total standard deviation, so sharp upside rallies can paradoxically lower a fund's score."
  - "Sortino ratio isolates downside deviation, making it better for asymmetric strategies such as long-short SIFs or option-overlay funds."
  - "Calmar ratio directly links compounding to worst peak-to-trough pain, which matters most for HNI capital preservation."
  - "Always compare ratios over identical date windows, net of fees, against the same risk-free benchmark."
faq:
  - q: "What risk-free rate should Indian investors use for Sharpe ratio calculations?"
    a: "Practitioners in India typically use the 91-day Treasury Bill yield or the FBIL overnight MIBOR rate as the risk-free proxy, matched to the return window. Using a fixed rate from a different interest-rate cycle distorts comparisons across funds."
  - q: "Why can a fund have a higher Sortino ratio than Sharpe ratio?"
    a: "Sortino only counts returns that fall below the minimum acceptable return (often 0% or the risk-free rate) in its denominator. Because downside deviation is usually smaller than total standard deviation for positively skewed strategies, Sortino is typically higher."
  - q: "Is a Calmar ratio above 1.0 always considered good?"
    a: "Over a full five-to-seven-year market cycle including a major drawdown, a Calmar above 1.0 indicates annualised return exceeded the worst peak-to-trough loss. Over a short bull run with no meaningful correction, a high Calmar is largely meaningless."
  - q: "Can these ratios be compared across PMS, SIF, and mutual funds?"
    a: "Yes, provided you use net-of-fee time-weighted returns on identical monthly frequency and the same period. Remember that SEBI regulates SIFs (₹10 lakh PAN-level minimum) and PMS (₹50 lakh minimum, updated 2026 regulations effective April 2027) differently, which affects reporting granularity."
cta:
  heading: "Comparing managers on net risk-adjusted terms?"
  body: "Goldfib Capital builds apples-to-apples diligence packs across mutual funds, PMS, and AIFs using standardised return, volatility, and drawdown windows. Educational research only—not SEBI-registered investment advice."
  subject: "Risk-adjusted fund diligence enquiry"
sources:
  - title: "CFA Institute: Risk-Adjusted Performance Measures (Sharpe, Sortino, and Drawdown Metrics)"
    url: "https://www.cfainstitute.org/en/membership/professional-development/refresher-readings/evaluating-portfolio-performance"
  - title: "AMFI India: Mutual Fund Risk-o-Meter and Performance Disclosures"
    url: "https://www.amfiindia.com/investor-corner/knowledge-center/risk-o-meter.html"
  - title: "SEBI: Portfolio Managers Regulatory Framework"
    url: "https://www.sebi.gov.in/legal/regulations.html"
---

## Why raw returns mislead fund allocators

Headline CAGR tells you where a fund ended up, not how violently it threw investors around along the way. Two equity schemes can both deliver 16% annualised over five years—one through steady compounding and another through dizzying 35% swings—leaving investors with very different emotional and liquidity outcomes. Risk-adjusted ratios put return and discomfort on the same scale so committees can compare managers objectively.

When evaluating pooled Indian vehicles—whether a ₹50 lakh discretionary PMS, a [SEBI Specialized Investment Fund (SIF)](/blog/sebi-specialized-investment-fund-sif-guide/) with a ₹10 lakh PAN-level minimum, or a diversified mutual fund—you should first confirm you are reading net-of-fee time-weighted returns. Our guide on [TWRR vs XIRR for PMS returns](/blog/twrr-vs-xirr-pms-returns/) explains why cash-flow timing must be stripped out before computing any ratio.

## Defining Sharpe, Sortino, and Calmar side by side

Each ratio keeps excess or annualised return in the numerator and changes how it defines "risk" in the denominator. Knowing what each denominator punishes—and ignores—stops you from picking the wrong metric for a strategy with asymmetric payoffs such as long-short equity or covered calls.

| Metric | Formula | Denominator (Risk Definition) | Best Suited For | Main Blind Spot |
|---|---|---|---|---|
| **Sharpe Ratio** | `(Rp − Rf) / σ` | Total standard deviation of returns | Symmetric, long-only diversified funds | Penalises upside surges equally with crashes |
| **Sortino Ratio** | `(Rp − MAR) / σd` | Downside deviation below target (`MAR`) | Asymmetric funds, SIFs, tactical debt | Sensitive to chosen `MAR` and small sample size |
| **Calmar Ratio** | `CAGR / |Max Drawdown|` | Worst historical peak-to-trough fall | Capital-preservation & PMS/AIF mandates | Ignores frequency and duration of smaller dips |

In Indian practice, `Rf` is commonly set to the 91-day T-bill yield (say 6.5% in an illustrative normal cycle). Note that annualising monthly volatility by multiplying by `√12` assumes returns are independent—an assumption that breaks down for illiquid credit funds and [Category I, II, and III AIFs](/blog/aif-category-1-2-3-comparison-india/) whose NAVs are smoothed.

```viz
type: radar
title: "Illustrative strategy profile across risk-adjusted lenses"
max: 10
axes: ["Sharpe Score", "Sortino Score", "Calmar Score", "Upside Capture", "Liquidity", "Fee Efficiency"]
series:
  - name: "Core Flexi-Cap MF"
    values: [7.5, 7.2, 6.4, 7.8, 9.5, 8.8]
  - name: "Long-Short Equity SIF"
    values: [7.8, 8.8, 8.4, 5.8, 8.2, 6.8]
  - name: "Concentrated Small-Cap PMS"
    values: [6.4, 6.0, 4.8, 9.2, 5.5, 5.2]
caption: "Illustrative scores (0–10, higher is better) showing how each ratio favours different strategy shapes."
```

## Worked example: three managers, one 15% CAGR

Suppose an investment committee evaluates three hypothetical Indian equity strategies over the same five-year window. All three charge fees already deducted from NAV, all three compound at roughly 15% to 16% annually, and the illustrative risk-free rate is 6.5%. Notice how the ranking flips depending on the ratio you inspect.

- **Fund A (Steady Large-Cap Blend):** 15.0% CAGR, 12.0% volatility, 7.5% downside deviation, −18.0% max drawdown.
- **Fund B (High-Beta Small-Cap PMS):** 16.5% CAGR, 22.0% volatility, 15.5% downside deviation, −36.0% max drawdown.
- **Fund C (Tactical Long-Short SIF):** 14.2% CAGR, 10.5% volatility, 5.5% downside deviation, −11.0% max drawdown.

```viz
type: columns
title: "Illustrative risk-adjusted ratios for three hypothetical funds"
data:
  - ["Fund A Sharpe", 0.71]
  - ["Fund B Sharpe", 0.45]
  - ["Fund C Sharpe", 0.73]
  - ["Fund A Sortino", 1.13]
  - ["Fund B Sortino", 0.65]
  - ["Fund C Sortino", 1.40]
  - ["Fund A Calmar", 0.83]
  - ["Fund B Calmar", 0.46]
  - ["Fund C Calmar", 1.29]
highlight: ["Fund C Sharpe", "Fund C Sortino", "Fund C Calmar"]
decimals: 2
caption: "Illustrative calculation using 6.5% risk-free rate (MAR = 6.5% for Sortino). Educational example only."
```

Fund B looks strongest on raw CAGR (16.5%), yet trails both peers sharply once volatility and drawdown are priced in. Fund C posts the lowest headline return (14.2%), yet delivers **more than twice the Sortino and Calmar efficiency** of Fund B because its downside deviation (5.5%) and worst drawdown (−11%) stay tightly contained. For understanding how severe drawdowns erode compounding speed, see our companion note on [max drawdown and recovery time math](/blog/max-drawdown-recovery-time-risk-math/).

::: example
**Illustrative fee check:** Before trusting a PMS's ratios, verify whether the reported series reflects performance fees and brokerage. Under SEBI's updated Portfolio Managers Regulations, 2026 (taking effect from April 2027), standardised net-of-fee disclosures help align comparisons, but investors should still verify exact calculation dates.
:::

## Five pitfalls that break ratio comparisons

Ratios look scientific, which makes them easy to misuse in sales decks. A committee reviewing factsheets or pitchbooks should run a quick five-point sanity check before accepting any Sharpe, Sortino, or Calmar figure at face value.

1. **Mismatched time windows:** Comparing a 3-year ratio of a newly launched PMS (measured during a bull market) against a 10-year ratio of an older mutual fund (which includes 2020) rewards youth rather than discipline.
2. **Short-term annualisation:** Computing Sharpe on six months of daily data amplifies statistical noise. Aim for at least 36 monthly observations—ideally spanning a full draw-down and recovery.
3. **Smoothed private NAVs:** Quarterly marks in unlisted funds artificially crush standard deviation, inflating Sharpe and Calmar ratios above true economic risk.
4. **Gross-of-fee marketing:** High-fee strategies often quote pre-fee ratios, masking the drag created by fixed and hurdle-based performance fees.
5. **Hidden tail risk:** Option-selling strategies can print extraordinary Sharpe ratios for years by collecting small steady premiums, only to experience a sudden cliff loss that wipes out prior gains.

::: warn
**Educational disclaimer:** All figures, fund profiles, and ratio outputs above are illustrative and intended strictly for educational diligence frameworks. Goldfib Capital does not provide investment advice or act as a SEBI-registered investment adviser.
:::

## Building a practical diligence scorecard

Rather than relying on one magic number, pair Sharpe, Sortino, and Calmar with absolute drawdown depth and calendar-year consistency. In your quarterly review table, place every fund on the same start date, deduct all management and performance fees, and record the **difference** between Sharpe and Sortino: a wide gap signals positive skewness (upside spikes without matching crashes), while a collapsing Calmar signals regime fragility.

An institutional committee should also inspect rolling three-year Sharpe and Sortino windows rather than a single trailing snapshot. Rolling charts reveal whether a manager earned steady risk-adjusted returns across rising rates, sideways markets, and sharp sell-offs—or depended on one extraordinary rally to flatter the entire decade. When reviewing discretionary PMS decks, cross-check those figures against how hurdle-rate resets and fee structures alter net downside efficiency.

Finally, document the exact risk-free benchmark and observation frequency inside your investment policy memo. Using monthly returns against the 91-day Treasury Bill keeps mutual funds, SIFs, and PMS books comparable on a single spreadsheet without introducing artificial annualisation bias. Remember that risk-adjusted ratios illuminate past behaviour under realised regimes—they never guarantee future downside protection when liquidity freezes simultaneously across asset classes.
