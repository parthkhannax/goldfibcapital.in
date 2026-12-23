---
slug: indian-banking-sector-analysis-nim-casa-slippage
title: "How to Analyse Indian Banks: NIM, CASA, Slippage, Credit Cost and P/B Valuation"
seo_title: "Indian Banking Analysis: NIM, CASA, Slippage & P/B"
short: "Indian Banks: NIM, CASA & P/B"
description: "Institutional framework for Indian banking sector analysis: Net Interest Margin, CASA ratio, fresh slippage, credit cost, PCR, and justified P/B multiples."
cluster: sectors
level: intermediate
order: 1
date: '2026-12-23'
pillar: true
keywords:
  - indian banking sector analysis
  - net interest margin nim banks india
  - casa ratio banking analysis
  - slippage ratio and credit cost banks
  - price to book valuation indian banks
  - bank equity research framework india
answer: "Indian banking sector analysis replaces EV/EBITDA and free cash flow with balance sheet spreads and asset quality metrics. Analysts track Net Interest Margin (NIM), Current and Savings Account (CASA) share, fresh slippage ratios, Provision Coverage Ratio (PCR), and credit cost as a share of advances, then value equity using Return on Equity relative to Cost of Equity via a justified P/B multiple."
takeaways:
  - "Because banks typically operate at 7x to 11x asset-to-equity leverage, a small swing in credit cost alters Return on Equity far more than minor fee income variance."
  - "CASA ratio and term-deposit repricing determine Net Interest Margin resilience across RBI repo rate cycles far more reliably than headline loan growth."
  - "Always decompose reported Net NPA using fresh slippages, recoveries, technical write-offs, and restructured book movements rather than reading closing GNPA alone."
  - "A bank's justified Price-to-Book multiple depends on sustainable Return on Equity minus perpetual growth divided by Cost of Equity minus growth."
faq:
  - q: "Why can analysts not use EV/EBITDA or P/E alone to value Indian banks?"
    a: "For a bank, cash and debt are raw inventory rather than financing items, so Enterprise Value is meaningless. Meanwhile, P/E ignores both balance sheet leverage and unrecognised loan losses. Price-to-Book (P/B) anchored to sustainable Return on Assets (RoA) and Return on Equity (RoE) links valuation directly to clean, loss-adjusted net worth."
  - q: "What is a healthy CASA ratio and Loan-to-Deposit Ratio for an Indian commercial bank?"
    a: "Large universal Indian private banks generally target a CASA ratio between 38% and 45%, while regional and mid-tier banks often operate between 25% and 35%. On the Credit-to-Deposit (CD) ratio, comfort typically sits near 75% to 85%; sustained ratios above 90% force aggressive bulk deposit bidding that compresses margins."
  - q: "How does a technical write-off affect a bank's slippage and GNPA ratios?"
    a: "A technical write-off removes a fully provisioned bad loan from the balance sheet and lowers headline Gross NPA, even though legal recovery efforts continue off-balance sheet. Analysts therefore add write-offs back to closing GNPA reductions to measure true organic recoveries and track the annualised fresh slippage ratio as the primary credit signal."
  - q: "How does banking analysis differ from NBFC balance sheet analysis?"
    a: "Banks collect retail deposits under RBI's SLR and CRR mandates, report under Indian GAAP (moving cautiously toward ECL timelines), and face lower funding costs with strict branch compliance. NBFCs rely on wholesale borrowings and securitisation, report under Ind AS Stage 1/2/3 Expected Credit Loss rules, and carry sharper Asset-Liability Management refinancing sensitivity."
cta:
  heading: "Need a repeatable Indian bank initiation model?"
  body: "Goldfib Capital prepares institutional sector primers, peer KPI trackers, and justified P/B sensitivity templates built from RBI disclosures and bank Pillar 3 filings."
  subject: "Indian banking sector research pack"
sources:
  - title: "Reserve Bank of India, Financial Stability Report (June 2026)"
    url: "https://www.rbi.org.in/"
  - title: "RBI Master Directions on Prudential Norms for Income Recognition and Asset Classification"
    url: "https://www.rbi.org.in/"
  - title: "NSE India Sector Indices and Banking Disclosures"
    url: "https://www.nseindia.com/"
---

Indian scheduled commercial banks enter late 2026 with historically clean headline balance sheets. According to the Reserve Bank of India's June 2026 Financial Stability Report, system-level Gross Non-Performing Assets (GNPA) reached a multi-decadal low of 1.8%, while aggregate Capital to Risk-Weighted Assets Ratio (CRAR) stood at 17.7% with Common Equity Tier 1 (CET1) at 15.3%. Yet benign headline averages often mask wide dispersion beneath the surface. Deposit competition, unsecured retail stress, and repo-linked loan repricing separate compounders from value traps. This pillar guide outlines the institutional framework for analysing Indian banks alongside sibling guides covering [NBFC asset quality](/blog/analyzing-indian-nbfc-asset-quality-npa/), [earnings call scrutiny](/blog/earnings-call-transcript-analysis-india/), and [equity research standards](/blog/institutional-grade-equity-research-india/).

## The Banking Profit Engine: From Assets to RoE

A bank's income statement functions as a leveraged spread machine where Net Interest Income, fee streams, operating costs, and credit provisions cascade into Return on Assets (RoA) and Return on Equity (RoE). Analysts start with average interest-earning assets, apply yield minus funding cost to isolate Net Interest Margin (NIM), add non-interest fee income, deduct cost-to-income expenses, and subtract credit cost provisions before tax.

In plain terms, **Return on Assets (RoA)** is the cleanest cross-cycle measure of banking quality because it strips out leverage. A bank generating 1.8% RoA at 8x assets-to-equity earns a 14.4% RoE, whereas a weaker lender earning 0.9% RoA needs 16x leverage (well beyond regulatory comfort) to match it. Because Indian banks carry high balance sheet leverage, a 40 basis point (bps) jump in credit cost on average advances wipes out roughly ₹400 crore of pre-tax profit on a ₹1,00,000 crore loan book.

```viz
type: waterfall
title: "Illustrative RoA bridge for a universal Indian private bank (% of average assets)"
unit: "%"
decimals: 2
steps:
  - ["Net Interest Margin", 3.85]
  - ["Core Fee Income", 1.35]
  - ["Treasury / Other", 0.25]
  - ["Operating Expenses", -2.35]
  - ["Credit Cost", -0.60]
  - ["Tax Drag", -0.63]
  - ["=Reported RoA", 1.87]
caption: "Illustrative unit economics: After funding costs and opex, credit cost and tax bridge Pre-Provision Operating Profit (PPOP) of 3.10% down to 1.87% RoA."
```

## Deposit Franchise, CASA, and NIM Sensitivity

Net Interest Margin stability depends on the liability side of the balance sheet, not just loan pricing power. Banks holding sticky, low-cost Current and Savings Account (CASA) deposits and granular retail term deposits below ₹3 crore absorb rate cycles with limited margin erosion, while wholesale-funded lenders experience sharp spread compression whenever liquidity tightens.

During an RBI rate-cut cycle, loans linked to the External Benchmark Lending Rate (EBLR), typically repo-linked mortgages and MSME floating facilities, reprice downward almost immediately within a quarter. Fixed-rate term deposits, however, reprice only upon maturity over 12 to 18 months. Analysts therefore inspect four disclosures in every quarterly investor presentation:

1. **Loan book mix by benchmark:** Share of EBLR, MCLR, and fixed-rate loans (vehicle, gold, microfinance).
2. **CASA ratio trend:** Declining savings balances signal migration into high-yield term deposits or equity mutual funds.
3. **Credit-to-Deposit (CD) ratio:** Ratios edging past 88% to 90% signal impending deposit growth constraints and higher incremental funding costs.
4. **Liquidity Coverage Ratio (LCR):** Comfortably above 115% ensures deposit growth is not masking short-term treasury tightening.

## Asset Quality Forensics: Slippage, SMA, and Credit Cost

Headline Gross NPA and Net NPA ratios are lagging snapshots that can be cosmetically improved through write-offs or denominator growth. Institutional analysts rebuild the quarterly NPA movement roll-forward: opening GNPA, plus **fresh slippages**, minus **cash recoveries and upgrades**, minus **technical write-offs**, equals closing GNPA.

When checking credit health, examine the **SMA-1 (31 to 60 days overdue)** and **SMA-2 (61 to 90 days overdue)** pools disclosed in Pillar 3 notes and earnings commentary. Equally critical is **net slippage** (fresh slippages minus recoveries and upgrades) divided by opening advances. A growing bank can expand its loan book by 20% year-on-year while reporting stable GNPA ratios simply because the denominator grows faster than newly stressed vintages season, especially in unsecured personal loans and credit cards where defaults emerge 9 to 18 months post-disbursal.

| Metric | Institutional Benchmark | Forensic Red Flag | Primary Filing Source |
| :--- | :--- | :--- | :--- |
| **Net Interest Margin (NIM)** | 3.4%–4.3% (universal private) | Sudden jump without change in CASA or yield mix | Quarterly presentation, P&L notes |
| **CASA Ratio** | 38%–45% (mature franchise) | Sharp fall >250 bps YoY offset by bulk deposits | Balance sheet schedule 3 |
| **Credit-to-Deposit (CD) Ratio** | 75%–85% | Sustained >92% restricting incremental loan growth | RBI DBIE / Pillar 3 filing |
| **Annualised Gross Slippage** | <1.2% (secured retail/corp) | Rising >2.0% while reported GNPA stays flat | NPA movement schedule |
| **Provision Coverage Ratio (PCR)** | >70% (excluding technical w/o) | Falling PCR used to smooth quarterly PAT growth | Notes to accounts / IR presentation |
| **Credit Cost (% avg. advances)** | 0.4%–0.8% (normalised) | Below 0.2% late in cycle (under-provisioning risk) | P&L provisions / average loans |
| **CET1 Capital Adequacy** | >13.0% | Dropping <11.5% ahead of Basel III / growth needs | Pillar 3 Basel III disclosures |

```viz
type: quadrant
title: "Illustrative Indian bank positioning: liability quality vs asset quality"
x_label: "Retail Deposit & CASA Stability (score)"
y_label: "Asset Quality & PCR Buffer (score)"
quadrants:
  - "Wholesale Funded / High Buffer"
  - "Core Compounders (High CASA, Clean Book)"
  - "Stressed Turnaround / Dilution Risk"
  - "Strong Franchise / Credit Watchlist"
points:
  - {label: "Tier-1 Universal Bank", x: 0.86, y: 0.84, hl: true}
  - {label: "Large PSU Leader", x: 0.78, y: 0.74}
  - {label: "Mid-Tier Private Bank", x: 0.56, y: 0.62}
  - {label: "Unsecured Heavy Lender", x: 0.42, y: 0.34}
  - {label: "Regional Wholesale Bank", x: 0.25, y: 0.30}
caption: "Illustrative mapping: Banks combining granular retail deposits with >70% PCR sustain premium P/B multiples across credit cycles."
```

::: warn Red flags to check first
Watch for three recurring accounting distortions in bank results before building forecasts:

- **Evergreening via restructuring or top-ups:** Repeat extensions under resolution schemes or personal loan top-ups to borrowers showing overdue DPD buckets defer slippage recognition.
- **Divergence between PCR with and without technical write-offs:** Always check standalone PCR *excluding* technically written-off accounts; a 90% ratio including write-offs can mask a 55% balance-sheet buffer.
- **Fee income spikes from third-party distribution or treasury:** One-off bond trading gains and upfront bancassurance commissions inflate core RoA without recurring underwriting strength.
:::

## Justified P/B Valuation and Worked Example

Indian banks are valued primarily on **forward Price-to-Adjusted-Book (P/ABV)** using the Gordon Growth residual-income relation, anchored to normalised sustainable Return on Equity (RoE), Cost of Equity (CoE), and long-term nominal growth ($g$).

$$\text{Justified P/B} = \frac{\text{RoE} - g}{\text{CoE} - g}$$

Where sustainable **RoE** reflects steady-state RoA multiplied by optimum leverage (excluding excess capital buffers), and **CoE** reflects India's 10-year G-sec risk-free yield plus equity risk premium scaled by beta. Crucially, if a bank trades at 1.0x book while earning an RoE below CoE, rapid loan growth actually *destroys* shareholder value by deploying equity below its opportunity cost.

::: example Worked valuation: Justified P/B and Adjusted Book Value (Illustrative)
Consider an illustrative mid-sized Indian private bank with reported Book Value of **₹1,20,000 crore** (₹300 per share on 400 crore shares).

- **Step 1 (Adjust Book Value):** Net NPA stands at ₹2,400 crore (0.6% of advances). Assuming a conservative 30% incremental haircut on unprovided NNPA leaves ₹720 crore of book adjustment, reducing Adjusted Book Value to **₹1,19,280 crore** (₹298.20 per share).
- **Step 2 (Compute Justified P/B):** With steady-state sustainable RoE of **15.5%**, Cost of Equity of **12.5%**, and perpetual nominal growth of **6.5%**:
  Justified P/B = `(15.5% - 6.5%) / (12.5% - 6.5%) = 9.0% / 6.0% = 1.50x`.
- **Step 3 (Implied Equity Value):** `1.50 × ₹298.20 = ₹447.30` per share (₹1,78,920 crore market cap). Notice how sensitive this is: if credit cost rises permanently by 50 bps and trims sustainable RoE to 13.5%, justified P/B compresses from 1.50x to 1.17x, a 22% valuation de-rating before any book value erosion.
:::

```viz
type: heatmap
title: "Illustrative justified P/B sensitivity (CoE vs sustainable RoE, g = 6.5%)"
col_title: "Sustainable RoE (%)"
row_title: "Cost of Equity (%)"
rows: ["11.5%", "12.5%", "13.5%", "14.5%"]
cols: ["12.0%", "14.0%", "15.5%", "17.0%", "18.5%"]
values:
  - [1.10, 1.50, 1.80, 2.10, 2.40]
  - [0.92, 1.25, 1.50, 1.75, 2.00]
  - [0.79, 1.07, 1.29, 1.50, 1.71]
  - [0.69, 0.94, 1.13, 1.31, 1.50]
decimals: 2
unit: "x"
base: [1, 2]
caption: "Illustrative Gordon Growth P/B matrix assuming 6.5% terminal nominal growth. Highlighted cell marks 12.5% CoE and 15.5% RoE (1.50x P/B)."
```

## Integrating Credit Cycles into Sector Research

Analysing banks as a standalone silo misses macro linkages. Commercial bank credit appetite feeds directly into [real estate developer collections](/blog/indian-real-estate-developer-presales-ocf/), [auto and EV financing demand](/blog/indian-auto-ev-oem-ancillary-metrics/), and [power capex funding](/blog/india-power-generation-transmission-capex-guide/). Conversely, stressed corporate borrowers often surface first in lender disclosures before hitting [working capital cash conversion](/blog/working-capital-cycle-cash-conversion-trap/) lines. Always read Pillar 3 disclosures alongside management commentary and anchor every valuation model to through-the-cycle credit cost rather than peak-cycle reversals.
