---
slug: piotroski-f-score-indian-stock-screening
title: "Piotroski F-Score for Indian Stock Screening: All 9 Signals, Modifications and Traps"
seo_title: "Piotroski F-Score in India: 9-Point Quality Screen"
short: "Piotroski F-Score stock screening"
description: "Apply the 9-point Piotroski F-Score to Indian value stocks. Covers all formulas, worked rupee scoring, Ind AS adjustments, and NSE screening traps."
cluster: research
level: intermediate
order: 52
date: '2026-12-23'
keywords:
  - Piotroski F score Indian stocks
  - 9 point financial strength score
  - value trap filter NSE screening
  - Piotroski F score profitability cash
  - Indian equity quantitative screening
  - F score vs Magic Formula India
answer: "The Piotroski F-Score awards 0 or 1 point across nine binary accounting checks covering profitability (4 points), leverage and liquidity (3 points), and operating efficiency (2 points), totalling 0 to 9. In Indian equity screening, scores of 7 to 9 filter out distressed value traps inside low-P/B or low-P/E baskets, whereas scores of 0 to 3 warn of eroding fundamentals."
takeaways:
  - "Piotroski built the F-Score specifically to separate improving turnaround stocks from deteriorating value traps inside *already cheap* high book-to-market universes."
  - "Two checks—CFO > 0 and CFO > Net Income—directly penalise paper earnings, protecting Indian investors from aggressive accrual accounting."
  - "Adapt the share-dilution test carefully in India to catch bonus issues, splits, and rights/QIP allotments separately rather than flagging stock splits as dilution."
  - "F-Score is backward-looking (year-on-year changes); pair it with valuation discipline such as EV/FCF yield or Magic Formula rankings before sizing positions."
faq:
  - q: "What are the nine signals in the Piotroski F-Score?"
    a: "Profitability: (1) Positive ROA, (2) Positive Operating Cash Flow, (3) Rising ROA YoY, (4) Accrual quality (OCF > Net Income). Leverage/Liquidity: (5) Lower long-term debt/assets YoY, (6) Higher current ratio YoY, (7) No new equity shares issued. Efficiency: (8) Higher gross margin YoY, (9) Higher asset turnover YoY."
  - q: "What F-Score is considered strong for Indian stocks?"
    a: "Scores of 8 or 9 indicate broad-based fundamental improvement across profits, cash conversion, balance sheet, and margins. Scores of 7 remain constructive. Scores between 4 and 6 sit in neutral territory, while scores of 0 to 3 inside low-valuation Indian mid- and small-caps historically suffer sharp value-trap drawdowns."
  - q: "Should you buy high F-Score Indian stocks regardless of valuation?"
    a: "No. High-quality consumer or monopoly stocks regularly score 8 or 9 while trading at 60x to 80x P/E, leaving minimal valuation margin of safety. Piotroski originally designed the score strictly as a quality overlay on top of cheap, out-of-favour equities—not as a standalone buy signal at peak multiples."
  - q: "How does Ind AS 116 affect the Indian Piotroski F-Score?"
    a: "Under Ind AS 116, recognising lease liabilities inflates long-term debt and right-of-use assets while boosting OCF (moving rent to financing cash flow). Adjust OCF by deducting lease principal repayments and measure leverage consistently pre- or post-Ind AS 116 year-on-year so expanding retailers do not gain false cash-flow points."
cta:
  heading: "Want quarterly F-Score + valuation screening across NSE 500?"
  body: "Goldfib Capital combines split-adjusted Piotroski F-Scores with Beneish M-Score filters and EV/FCF yields to surface clean Indian turnaround ideas."
  subject: "Piotroski F-Score screening enquiry"
sources:
  - title: "CFA Institute — Quantitative Value and Quality Factors"
    url: "https://www.cfainstitute.org/"
  - title: "NSE India — Corporate Actions, Splits and Shareholding Data"
    url: "https://www.nseindia.com/"
  - title: "Ministry of Corporate Affairs — Indian Accounting Standards (Ind AS)"
    url: "https://www.mca.gov.in/"
---

Cheap stocks are frequently cheap for a reason. In Indian mid- and small-cap indices, screening purely on low P/B or low P/E fills portfolios with structurally declining businesses, over-leveraged balance sheets, and accrual-inflated profits.

Joseph Piotroski's **9-point F-Score** (2000) solves that filtering problem using simple binary checks derived straight from annual financial statements—separating recovering balance sheets from collapsing value traps.

## The nine binary signals of the Piotroski F-Score

Each criterion scores `1` if passed and `0` if failed, using audited year-on-year comparisons (`t` vs `t − 1`). Because every test relies on objective direction rather than arbitrary industry thresholds, the F-Score scales cleanly across thousands of NSE and BSE non-financial filings.

| Pillar | # | Signal Formula | Pass (`= 1`) | Indian Implementation Note |
| --- | --- | --- | --- | --- |
| Profitability | 1 | `ROA = PAT / Avg. Total Assets` | `> 0` | Use PAT excl. exceptional gains |
| Profitability | 2 | `CFO` (Operating Cash Flow) | `> 0` | Deduct Ind AS 116 lease principal |
| Profitability | 3 | `ΔROA` (`ROA_t − ROA_t-1`) | `> 0` | Check post-tax core operating trend |
| Profitability | 4 | Accruals (`CFO > PAT`) | `CFO > PAT` | Catches aggressive revenue booking |
| Leverage / Liq. | 5 | `Δ(LT Debt / Avg. Assets)` | `< 0` | Compare incl. leases on both years |
| Leverage / Liq. | 6 | `ΔCurrent Ratio` | `> 0` | Verify receivables aren't stale |
| Leverage / Liq. | 7 | Equity Dilution | `No new shares` | Adjust for bonus/splits; catch QIPs |
| Efficiency | 8 | `ΔGross Margin` | `> 0` | Check raw-material pass-through |
| Efficiency | 9 | `ΔAsset Turnover` (`Sales/Assets`) | `> 0` | CWIP launches temporarily depress |

For deeper forensic context on the cash-quality signal (`CFO > PAT`), pair this checklist with our [OCF-to-EBITDA conversion guide](/blog/ocf-to-ebitda-conversion-quality-indian-stocks/) and [accruals anomaly analysis](/blog/accruals-anomaly-earnings-quality-india/).

## Filtering an NSE value universe with the F-Score funnel

In institutional workflows, Piotroski's F-Score works best as a **Stage-2 quality filter** applied *after* screening for cheap valuations (such as lowest-quintile P/B or highest EV/EBITDA yield) and *before* launching deep-dive annual report reading. That sequence slashes wasted analyst hours while preserving asymmetric turnaround upside.

```viz
type: funnel
title: "Illustrative NSE 500 value-and-quality F-Score screening funnel"
decimals: 0
stages:
  - ["NSE 500 universe", 500, "all listed constituents"]
  - ["Ex-banks & NBFCs", 415, "non-financial corporates"]
  - ["Cheap valuation (bottom 40% P/B or EV/EBIT)", 166, "value candidate pool"]
  - ["F-Score ≥ 7 (strong momentum)", 42, "passes ≥7 of 9 checks"]
  - ["Clean M-Score & governance gate", 24, "ready for IC deep dive"]
caption: "Illustrative institutional screening funnel showing how combining valuation screening with Piotroski F-Score ≥ 7 and forensic gates narrows 500 stocks to 24 high-conviction candidates."
```

:::example Illustrative rupee worked example: scoring an Indian auto-component firm (8/9)
Consider an illustrative Indian auto-component exporter with **₹1,000 crore** average assets in FY26 (FY25: ₹950 crore), Revenue rising from **₹1,140 crore to ₹1,320 crore**, Gross Margin expanding from **38.0% to 40.5%**, Core PAT rising from **₹76 crore to ₹110 crore**, Operating Cash Flow (net of leases) of **₹138 crore**, Long-Term Debt cut from **₹285 crore to ₹210 crore**, Current Ratio moving from **1.45x to 1.62x**, and share count unchanged at **5.0 crore** (no QIP or warrant conversion).

- **Profitability (4/4):** `ROA = 11.0% > 0` (**+1**), `CFO = ₹138 Cr > 0` (**+1**), `ΔROA = 11.0% − 8.0% = +3.0%` (**+1**), `CFO ₹138 Cr > PAT ₹110 Cr` (**+1**).
- **Leverage & Liquidity (3/3):** `LT Debt/Assets = 21.0% < 30.0%` (**+1**), `Current Ratio 1.62x > 1.45x` (**+1**), `No dilution` (**+1**).
- **Efficiency (2/2):** `Gross Margin 40.5% > 38.0%` (**+1**), `Asset Turnover 1.32x > 1.20x` (**+1**).

**Total F-Score: 9/9.** (Wait—if management had funded a ₹40 crore preferential allotment for promoter warrants during the year, signal #7 would score `0`, dropping it to **8/9**.)
:::

## Watching F-Score trajectory rather than a single snapshot

Static F-Scores reward cyclical companies right after a sharp recovery year. Monitoring whether a stock sustains scores of **6 to 8 across multiple annual cycles** separates durable operational turnarounds from single-year commodity spikes.

```viz
type: line
title: "Illustrative 5-year F-Score trajectory: turnaround vs value trap (0–9)"
x: ["FY22", "FY23", "FY24", "FY25", "FY26"]
decimals: 0
ymin: 0
series:
  - name: "Turnaround co."
    values: [3, 4, 6, 8, 8]
  - name: "Value trap co."
    values: [6, 5, 4, 3, 2]
    dashed: true
caption: "Illustrative comparison of two low-P/B Indian industrials. Buying on low P/B alone misses the divergence; the turnaround climbs from 3 to 8 while the value trap slides steadily from 6 to 2."
```

## Indian accounting and corporate-action traps inside automated F-Scores

Off-the-shelf data screeners miscalculate Piotroski F-Scores on Indian equities surprisingly often because splits, lease transitions, and commodity pass-through swings corrupt raw binary flags. Before acting on any printed `8/9` or `9/9`, run four manual sanity checks against primary **NSE/BSE filings** and **Companies Act Schedule III** notes.

1. **Bonus issues and stock splits:** Unadjusted share-count scripts wrongly penalise shareholder-friendly `1:1` bonus issues or `10-to-2` splits as "new equity dilution" (`Signal 7 = 0`). Check **NSE corporate action logs** first.
2. **Warrants and ESOP overhangs:** Conversely, issued convertible warrants awaiting exercise may not appear in basic share counts until conversion—track [equity dilution and warrants](/blog/equity-dilution-warrants-convertibles-tracking/) explicitly.
3. **Asset-turnover drag from CWIP:** A quality Indian manufacturer commissioning a major greenfield plant adds assets *before* revenue ramps up, temporarily failing `Signal 9` even when underlying economics are strengthening.
4. **Gross-margin distortion in pass-through sectors:** Lower crude, polymer, or metal prices mathematically lift gross margin percentage without boosting rupee profit per unit—check EBITDA per tonne or gross profit per unit.

:::note Combine F-Score with capital-efficiency ranking
Once a stock clears an F-Score of 7+, pair it with Joel Greenblatt's Magic Formula (ROCE and Earnings Yield) and run a [Beneish M-Score](/blog/beneish-m-score-earnings-manipulation-india/) check to confirm improvements are organic and cash-backed.
:::

## Quarterly rebalance cadence and portfolio construction rules

Because Piotroski's original study relies on audited annual comparisons, rebalancing Indian F-Score portfolios **once a year after FY audited results (June–July)** avoids excessive turnover, brokerage friction, and short-term capital gains tax drag. Maintain a disciplined risk-management playbook across every vintage:

- **Diversify across 15 to 25 positions:** Even high-scoring cheap stocks face idiosyncratic sector shocks, policy tariffs, or export slowdowns; avoid concentrating more than 6%–8% into any single low-multiple turnaround.
- **Combine with trailing-twelve-month check-ins:** Between annual rebalances, review Regulation 33 quarterly results purely to catch sharp reversals in operating margin, debt spikes, or auditor resignations—never to chase short-term noise.
- **Exit mechanically on structural deterioration:** When a holding drops from `F-Score 8` down to `≤ 4` across full-year audited numbers while losing cash conversion (`CFO < PAT`), rotate capital into stronger-scoring peers regardless of sunk-cost bias.
