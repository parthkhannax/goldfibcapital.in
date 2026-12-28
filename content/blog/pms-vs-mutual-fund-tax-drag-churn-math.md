---
slug: pms-vs-mutual-fund-tax-drag-churn-math
title: "PMS vs Mutual Fund Tax Drag: How Portfolio Churn Erodes Compounding"
seo_title: "PMS vs Mutual Fund Tax Drag & Churn Math (2026)"
short: "PMS vs MF tax drag & churn math"
description: "Compare pass-through PMS taxation vs mutual fund tax deferral under India's Income-tax Act 2025 with worked illustrative ₹1 crore churn math."
cluster: funds-aif
level: intermediate
order: 28
date: '2026-12-23'
keywords:
  - "pms vs mutual fund tax drag india"
  - "pms capital gains tax churn math"
  - "mutual fund tax deferral advantage india"
  - "income tax act 2025 equity ltcg stcg"
  - "pms portfolio turnover ratio tax"
  - "post tax compounding pms vs mf"
answer: "Mutual funds are tax-exempt trusts at the scheme level: when the fund manager sells stocks to rebalance, investors pay zero capital gains tax until they redeem their own units. In a PMS, securities sit directly in the investor's demat account, so every profitable sale by the manager triggers immediate STCG (20%) or LTCG (12.5%) tax under India's Income-tax Act 2025, creating compounding drag."
takeaways:
  - "Under the Income-tax Act 2025, listed equity gains face 20% STCG (≤12 months) and 12.5% LTCG (>12 months, above the annual exemption)."
  - "Because PMS rebalancing happens inside the client's PAN, cash is pulled out annually to pay tax—shrinking the compounding base."
  - "The higher a PMS's portfolio turnover ratio, the larger the pre-tax alpha required just to tie a low-cost mutual fund post-tax."
  - "High-churn strategies can benefit structurally from a mutual fund or SEBI SIF wrapper that defers tax until final investor exit."
faq:
  - q: "Why don't mutual fund investors pay tax when the fund manager sells a stock?"
    a: "Indian mutual funds are registered as SEBI-regulated trusts enjoying pass-through exemption at the scheme level for internal portfolio trades. Investors incur capital gains tax only when they redeem or switch their own mutual fund units."
  - q: "Does a PMS pay tax on my behalf?"
    a: "No. In a discretionary or non-discretionary PMS, shares are held directly in your demat account. Every buy and sell generates realised gains or losses under your PAN, and you must pay advance tax during the financial year."
  - q: "How much extra return does a PMS need to offset tax drag and fees?"
    a: "In a typical high-turnover scenario (say 50%–70% annual churn), tax drag plus higher PMS fees can eat 2.0% to 3.5% per year compared to a direct mutual fund—meaning the PMS must outperform gross by that margin just to break even post-tax."
  - q: "Do SEBI's 2026 PMS regulations change PMS taxation?"
    a: "No. SEBI's Portfolio Managers Regulations, 2026 (effective April 2027) govern market conduct, disclosures, and operational standards, not tax treatment. Equity taxation continues under India's Income-tax Act 2025."
cta:
  heading: "Modelling post-tax compounding across PMS, MF, and SIFs?"
  body: "We quantify fee drag, churn-driven tax leakage, and active alpha hurdle rates across pooled vehicles using your exact slab and holding horizon. Educational analysis only."
  subject: "PMS vs MF post-tax model"
sources:
  - title: "Income Tax Department of India: Capital Gains Tax Rates & Provisions"
    url: "https://www.incometaxindia.gov.in/"
  - title: "SEBI: Portfolio Managers Regulatory Framework"
    url: "https://www.sebi.gov.in/legal/regulations.html"
  - title: "AMFI India: Tax Aspects of Mutual Fund Investments"
    url: "https://www.amfiindia.com/investor-corner/knowledge-center/tax-aspects.html"
---

## The hidden structural tax wedge

Most comparisons between a ₹50 lakh Portfolio Management Service (PMS) and a direct-plan mutual fund stop at management fees and gross returns. For Indian taxpayers, the bigger wedge over a 10-year horizon is **tax deferral**. A mutual fund manager can rotate out of banks into pharma every quarter with zero immediate tax bill to unitholders; a PMS manager executing those exact same trades triggers taxable events directly inside your PAN.

Under India's **Income-tax Act 2025**, listed equity capital gains (with STT paid) are taxed at **20% for STCG** (held 12 months or less) and **12.5% for LTCG** (held more than 12 months, above the annual ₹1.25 lakh exemption). Add surcharge and 4% cess where applicable, and annual rebalancing inside a PMS steadily siphons compounding capital to the exchequer.

## Worked ₹1 crore illustrative comparison over 10 years

Assume two portfolios start with **₹1 crore** and both earn the **exact same 15% gross pre-fee return** every single year for 10 years. For simplicity, exclude the ₹1.25 lakh exemption and surcharge in this illustrative calculation, and compare identical underlying strategy returns across three wrappers:

- **Direct Mutual Fund (0.7% expense ratio):** 14.3% net compounding, zero internal tax until full redemption at Year 10, then 12.5% LTCG on total gain.
- **Low-Churn Buy-and-Hold PMS (2.0% fee, 15% churn):** 13.0% pre-tax net, small annual LTCG outflow.
- **High-Churn Tactical PMS (2.0% fee, 80% churn):** 13.0% pre-tax net, majority of annual gains taxed immediately at blended ~17.5% (mix of 20% STCG and 12.5% LTCG).

```viz
type: waterfall
title: "Illustrative 10-year ending corpus bridge: ₹1 Cr at 15% gross"
steps:
  - ["Gross Comp.", 404.6]
  - ["MF Fee Drag", -24.1]
  - ["MF Exit Tax", -35.1]
  - ["=Direct MF Net", 0]
prefix: "₹"
unit: "L"
decimals: 1
caption: "Illustrative 10-year bridge for Direct MF: ₹100L grows to ₹404.6L gross, ₹380.5L after 0.7% fee, and ₹345.4L after 12.5% exit LTCG (ignoring exemption & surcharge)."
```

Now look at how drastically **annual fee drag plus churn-driven tax** widens the gap against the High-Churn PMS on the exact same ₹1 crore starting ticket.

| Vehicle (Illustrative ₹1 Cr, 15% Gross CAGR, 10 Yrs) | Annual Fee | Annual Churn | Pre-Tax Ending Corpus | Final Post-Tax Corpus | Post-Tax CAGR |
|---|---|---|---|---|---|
| **Direct-Plan Mutual Fund** | 0.70% | Any (tax-deferred) | ₹380.5L | **₹345.4L** | **13.2%** |
| **Low-Churn PMS** | 2.00% | ~15% (mostly LTCG) | ₹339.5L | **₹300.6L** | **11.6%** |
| **High-Churn PMS** | 2.00% | ~80% (STCG-heavy) | ₹339.5L | **₹274.2L** | **10.6%** |

```viz
type: bars
title: "Illustrative 10-year post-tax corpus from ₹100L (same 15% gross return)"
data:
  - ["Direct Equity MF (0.7% fee)", 345.4, "tax deferred"]
  - ["Low-Churn PMS (2.0% fee)", 300.6, "15% churn"]
  - ["High-Churn PMS (2.0% fee)", 274.2, "80% churn"]
prefix: "₹"
unit: "L"
decimals: 1
highlight: ["Direct Equity MF (0.7% fee)"]
caption: "Illustrative math assuming 15% gross CAGR, 12.5% LTCG / 20% STCG without surcharge. Educational example only."
```

Even though all three managers delivered an identical 15% gross return, the Direct Mutual Fund leaves **₹71.2 lakh more** in the investor's pocket than the High-Churn PMS—a 2.6% annual post-tax gap. Put differently, the high-churn PMS manager would need to generate roughly **17.9% gross CAGR** just to tie a 15.0% gross mutual fund after fees and tax.

::: example
**Where wrapper choice shines:** Active tactical rotation, momentum rebalancing, and factor strategies generate heavy short-term churn by design. Housing those exact rules inside a mutual fund, ETF, or [SEBI Specialized Investment Fund (SIF)](/blog/sebi-specialized-investment-fund-sif-guide/) captures tax deferral automatically—whereas concentrated, 5-year buy-and-hold stock picking minimises PMS tax leakage.
:::

## How PMS fee structures interact with tax drag

Tax leakage gets worse when a PMS pairs high churn with aggressive fees. Note that performance fees and fixed fees are generally **not** treated as deductible cost of acquisition for computing listed-equity capital gains in India (consult a qualified chartered accountant on current assessments), meaning you pay tax on gross portfolio gains while funding fees from net wealth. Read our comparison of [PMS fixed fee vs performance fee](/blog/pms-fixed-fee-vs-performance-fee-india/) alongside [PMS vs AIF vs direct equity](/blog/pms-vs-aif-vs-direct-equity-india/) to model full friction.

Also consider **advance-tax compliance and cash-flow friction**. In a PMS, your chartered accountant must reconcile contract notes, FIFO lot-wise holding periods, dividend credits, corporate actions (bonus, split, demerger), and advance-tax instalments four times a year—typically pulling liquidity out of the portfolio or from your bank account to meet tax deadlines. By contrast, a growth-option direct mutual fund produces **zero taxable capital-gain entries** on your annual income-tax return until the exact year you redeem units.

There are, of course, narrow scenarios where PMS structure earns its keep despite direct taxation:

- **Ultra-low-turnover compounding:** Concentrated managers holding 12–18 companies for five to seven years realise far fewer taxable events annually, shrinking the gap against mutual funds.
- **Tax-loss harvesting flexibility:** Because shares sit in your individual demat account, a disciplined manager can occasionally offset short-term gains with realised losses before financial year-end (always observing economic merit first).
- **Custom exclusions and concentration:** Promoters holding heavy exposure to their own company's sector can ask a discretionary PMS to exclude that industry entirely—something pooled mutual funds cannot customise.
- **Direct transparency:** Family offices tracking granular ESG, promoter-pledge, or governance screens appreciate seeing exact stock-level execution and cost bases daily rather than monthly factsheets.

::: warn
**Educational disclaimer:** Tax figures above reflect general statutory rates under India's Income-tax Act 2025 excluding surcharge, cess, and annual exemptions; actual liabilities vary by taxpayer status. Goldfib Capital does not provide tax or investment advice.
:::

## Checklist before funding a PMS

Before committing ₹50 lakh or more, ask the manager for three numbers in writing: the **three-year average portfolio turnover ratio**, the **split between short-term and long-term realised gains** in a typical client account, and **net-of-fee TWRR**. If turnover regularly exceeds 60%–70%, insist on comparing the strategy's expected alpha against a tax-deferred mutual fund or [smart-beta factor ETF](/blog/smart-beta-factor-etfs-india-momentum-value/).

Run the same exercise on **dividend payouts and STT**. Heavy churn increases securities transaction tax, stamp duty, GST on brokerage, and bid-ask slippage—all silently deducting from compounded net returns year after year. When evaluating SEBI's updated Portfolio Managers Regulations, 2026 (effective April 2027), use the standardised three-year return tables as your starting point, then build a conservative post-tax spreadsheet tailored to your actual slab before signing the mandate.
