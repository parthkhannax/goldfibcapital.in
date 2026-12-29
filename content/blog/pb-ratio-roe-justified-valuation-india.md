---
slug: pb-ratio-roe-justified-valuation-india
title: "P/B Ratio and Justified P/B from ROE: Valuing Indian Banks, NBFCs and Cyclicals"
seo_title: "Justified P/B Ratio from ROE: Indian Valuation Guide"
short: "P/B ratio and ROE justified valuation"
description: "Derive justified P/B from ROE, growth, and cost of equity for Indian banks, NBFCs, and cyclicals. Adjust book value for NPAs, goodwill, and revaluations."
cluster: research
level: beginner
order: 46
date: '2026-12-23'
keywords:
  - PB ratio ROE justified valuation India
  - Gordon growth justified PB formula
  - Indian bank valuation PB ROE
  - tangible book value adjustments India
  - NBFC price to book value trap
  - Ind AS revaluation reserve book value
answer: "Justified P/B links a company's Price-to-Book multiple directly to its sustainable return on equity (ROE), long-term growth rate (g), and cost of equity (Ke) via the formula (ROE − g) / (Ke − g). A business trading below 1.0x book is not automatically cheap if sustainable ROE falls below Ke, whereas asset-light franchises compounding ROE above Ke deserve structural premiums."
takeaways:
  - "Whenever sustainable ROE equals the cost of equity (Ke), justified P/B collapses to exactly 1.0x regardless of how fast the company grows."
  - "Higher growth increases justified P/B only when ROE exceeds Ke; growth destroys equity value and lowers fair P/B when ROE trails Ke."
  - "Always adjust reported Indian book value for unprovided NPAs (net NPAs), goodwill, deferred tax assets, and Ind AS revaluation reserves."
  - "Reconcile ROE using DuPont analysis before trusting a justified P/B—leverage-boosted ROE demands a higher Ke to price balance-sheet risk."
faq:
  - q: "What is the exact formula for justified P/B ratio?"
    a: "Under the steady-state Gordon Growth derivation, Justified P/B = (ROE − g) / (Ke − g), where ROE is sustainable forward return on equity, g is the perpetual growth rate (equal to ROE multiplied by the retention ratio in steady state), and Ke is the investor's required cost of equity. An equivalent shortcut is Justified P/B = 1 + (ROE − Ke) / (Ke − g)."
  - q: "Why do Indian private banks trade at 2.0x to 3.5x P/B while PSU banks trade near 1.0x?"
    a: "Historically, leading private banks sustained 15% to 18% ROE through cycles with tighter credit costs, higher CASA ratios, and lower equity dilution. With Ke around 12% to 13%, that positive spread justifies 1.8x to 2.5x+ book. Whenever a PSU bank's cycle-average ROE hovers near or below Ke, the market assigns multiples at or below 1.0x."
  - q: "How should you adjust book value for Indian banks and NBFCs?"
    a: "Switch from reported Book Value to Adjusted Book Value (ABV) by deducting unprovided Net NPAs (often net of conservative haircuts) and any deferred tax assets tied to accumulated losses. For non-financial industrials, deduct goodwill, intangible assets with questionable cash support, and Ind AS 16 property revaluation reserves to isolate tangible book value."
  - q: "Is P/B useful for Indian IT services or FMCG companies?"
    a: "Rarely. Capital-light franchises invest in brand equity, distribution, and human talent that are expensed under Ind AS rather than capitalised on the balance sheet. Their reported book value understates economic capital, producing inflated 10x to 30x P/B readings where EV/FCF or P/E is far more informative."
cta:
  heading: "Need clean Adjusted Book Value and ROE spreads for financials?"
  body: "Goldfib Capital models cycle-adjusted ROE, NPA haircuts, and justified P/B sensitivity grids for Indian banks, NBFCs, and capital-intensive cyclicals."
  subject: "P/B and ROE valuation model enquiry"
sources:
  - title: "CFA Institute — Equity Asset Valuation: Market-Based Valuation"
    url: "https://www.cfainstitute.org/"
  - title: "Ministry of Corporate Affairs — Indian Accounting Standards (Ind AS 16 & 109)"
    url: "https://www.mca.gov.in/"
  - title: "BSE India — Financial Filings and Capital Adequacy Disclosures"
    url: "https://www.bseindia.com/"
---

Price-to-book (P/B) is the anchor valuation tool for Indian banks, NBFCs, insurers, and asset-heavy cyclicals, yet it is routinely misused as a simplistic "below 1.0x equals cheap" screen. A stock trading at 0.7x book can still destroy shareholder capital for a decade if its underlying assets earn less than the cost of equity.

By connecting P/B mathematically to sustainable return on equity (ROE), cost of equity (Ke), and long-term growth (g), investors can judge whether a steep premium or a deep discount is genuinely mispriced.

## The justified P/B formula and what drives it

Justified P/B derives directly from the dividend discount model by substituting `EPS = Book Value × ROE` and `Payout = (1 − g / ROE)`. That algebraic link forces valuation discipline: the multiple you pay per rupee of equity depends strictly on the spread between ROE and Ke.

- `Justified P/B = (ROE − g) / (Ke − g)`
- `Alternative spread form: Justified P/B = 1 + (ROE − Ke) / (Ke − g)`
- `Sustainable growth: g = ROE × (1 − Dividend Payout Ratio)`

| Sector in India | Typical Ke | Sustainable ROE Range | Implied Justified P/B (at g = 6%) | Primary Valuation Driver |
| --- | --- | --- | --- | --- |
| Tier-1 Private Banks | 12.5% | 15.0% – 17.5% | 1.38x – 1.77x (higher in phase-1) | Credit cost & CASA moat |
| Gold / Vehicle NBFCs | 13.5% | 16.0% – 20.0% | 1.33x – 1.87x | NIM & asset-quality cycle |
| PSU Banks (mid-cycle) | 13.0% | 10.5% – 14.0% | 0.64x – 1.14x | Provisioning & dilution |
| Steel / Cement Plants | 12.5% | 10.0% – 15.0% | 0.62x – 1.38x | Replacement cost / tonne |
| IT Services / FMCG | 11.5% | 25.0% – 45.0% | Poor fit (off-BS assets) | Use P/E or EV/FCF instead |

Note that single-stage justified P/B understates high-growth Indian compounders able to reinvest at high ROE for 10+ years above nominal GDP; for those, combine a two-stage model with [DCF valuation checks](/blog/dcf-valuation-indian-companies/).

```viz
type: heatmap
title: "Illustrative justified P/B sensitivity matrix (at Ke = 13.0%)"
col_title: "Sustainable long-term growth (g)"
row_title: "Sustainable ROE"
rows: ["10%", "13%", "16%", "19%", "22%"]
cols: ["4%", "6%", "7%", "8%"]
values:
  - [0.67, 0.57, 0.50, 0.40]
  - [1.00, 1.00, 1.00, 1.00]
  - [1.33, 1.43, 1.50, 1.60]
  - [1.67, 1.86, 2.00, 2.20]
  - [2.00, 2.29, 2.50, 2.80]
unit: "x"
decimals: 2
base: [2, 2]
caption: "Illustrative justified P/B using (ROE − g) / (13% − g). Notice the 13% ROE row stays locked at 1.00x across every growth rate, while growth amplifies premiums above 13% and discounts below it."
```

## Adjusting reported book value under Indian accounting rules

Reported shareholders' equity on an Indian balance sheet often overstates liquidation or earning-power value. Before dividing market cap by book value, compute **Adjusted Book Value (ABV)** or **Tangible Book Value (TBV)** to strip out accounting cushions that cannot absorb losses or generate cash returns.

- **Banks and NBFCs (Ind AS 109 ECL):** Deduct Net Stage-3 assets (Net NPAs) and restructured accounts with thin provision cover to avoid double-counting impaired loans as equity.
- **Revaluation reserves (Ind AS 16):** Companies revaluing freehold land or factory buildings boost other equity without adding a rupee of operating profit; exclude revaluation surplus from BV.
- **Goodwill and acquisition intangibles (Ind AS 103):** Deduct goodwill from past aggressive M&A unless supported by verifiable excess cash flows.
- **Deferred Tax Assets (Ind AS 12):** Loss-making turnarounds carrying heavy DTAs risk sharp book-value write-downs if taxable profits fail to materialise.

:::example Illustrative rupee worked example: bank P/B vs adjusted P/B
Consider an illustrative Indian mid-sized lender with a market cap of **₹12,000 crore**, reported shareholders' equity of **₹10,000 crore** (**1.20x headline P/B**), and reported ROE of **14.0%**. At first glance, 1.20x looks compelling for a 14% ROE bank.

Reading the Pillar 3 and Ind AS 109 disclosures reveals **₹1,600 crore** of unprovided Net NPAs, **₹450 crore** of deferred tax assets on carried-forward losses, and **₹350 crore** of branch property revaluation reserve. Subtracting these ₹2,400 crore leaves **₹7,600 crore** of Adjusted Book Value—lifting real valuation from **1.20x to 1.58x ABV**. Meanwhile, normalising credit costs to absorb slippage cuts sustainable ROE to **11.5%**. Against a 13.0% cost of equity and 6% growth, justified P/B falls to **`(11.5% − 6%) / (13% − 6%) = 0.79x`**, making the stock expensive even at 1.20x reported book.
:::

## Mapping Indian peers on the P/B vs ROE regression line

Across NSE financial and cyclical baskets, plotting forward ROE on the horizontal axis against current P/B on the vertical axis creates a clean institutional sanity check. Stocks well below the justified line offer re-rating upside *only* if their balance sheet is clean and ROE is durable—not inflated by peak credit recoveries or excessive leverage.

```viz
type: quadrant
title: "Illustrative P/B vs ROE positioning across Indian lenders"
x_label: "Sustainable ROE (normalised)"
y_label: "Market P/B (adjusted)"
quadrants: ["OVERVALUED / TRAP", "QUALITY COMPOUNDERS", "VALUE OR TURNAROUND", "UNDERVALUED FRANCHISE"]
points:
  - label: "Tier-1 Pvt Bank A (17% ROE, 2.3x)"
    x: 0.78
    y: 0.74
    hl: true
  - label: "Regional Lender B (15.5% ROE, 1.2x)"
    x: 0.68
    y: 0.34
    hl: true
  - label: "PSU Bank C (12% ROE, 0.9x)"
    x: 0.40
    y: 0.24
  - label: "NBFC D (10% ROE, 1.9x)"
    x: 0.26
    y: 0.64
  - label: "Housing Fin E (16.5% ROE, 2.8x)"
    x: 0.74
    y: 0.88
  - label: "Microfin F (9.5% ROE, 0.75x)"
    x: 0.20
    y: 0.16
caption: "Illustrative comparison plotting normalised ROE against adjusted P/B. Quadrant position separates genuinely undervalued high-ROE lenders (bottom right) from expensive low-ROE franchises (top left)."
```

## Forensic red flags that break the P/B-ROE framework

Two distortions break justified P/B models fastest in India: **leverage-manufactured ROE** and **serial below-book dilution**. If an NBFC boosts ROE from 12% to 17% simply by lifting debt-to-equity from 4x to 7x, equity beta and cost of equity rise simultaneously—cancelling out the valuation uplift. Always run a [DuPont ROE vs ROIC decomposition](/blog/roic-vs-roe-dupont-decomposition-india/) first.

:::warn Red flag: frequent equity raises below book value
Under SEBI (ICDR) and Companies Act Section 42 rules, banks or cyclicals repeatedly issuing QIPs or preferential shares below 1.0x book value permanently destroy per-share compounding for existing holders. Track five-year book-value-per-share (BVPS) growth alongside ROE before assigning a terminal multiple.
:::

Finally, check whether loans to group entities or evergreened developer accounts hide inside Stage-2 standard assets under Ind AS 109. Cross-verify auditor remarks under **CARO 2020** (Sections on loans granted and statutory dues) and verify RBI asset-classification divergences disclosed under **SEBI LODR** before trusting any headline book value.
