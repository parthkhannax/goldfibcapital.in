---
slug: credit-impulse-leading-indicator-india-equities
title: 'Credit Impulse as a Leading Indicator for Indian Equities'
seo_title: 'Credit Impulse: Leading Indicator for India Equities'
short: Credit Impulse & Indian Equity Cycles
description: 'How the credit impulse (second derivative of credit growth) leads Indian GDP, bank earnings, and equity valuations—and how to calculate it.'
cluster: markets
level: advanced
order: 47
date: '2026-12-23'
keywords:
- credit impulse india equities
- second derivative credit growth gdp
- bank credit growth cycle india rbi
- total social financing vs india credit
- credit to gdp gap leading indicator
- nbfc bank credit cycle nifty
answer: Credit impulse measures the change in the flow of new credit as a percentage of GDP—essentially the second derivative of total credit. Because economic demand and equity multiples respond to whether new borrowing is accelerating or decelerating rather than its absolute level, India's credit impulse typically leads real GDP growth, capex orders, and cyclical equity performance by two to four quarters.
takeaways:
- Credit growth (first derivative) measures the speed of lending; credit impulse (second derivative) measures its acceleration or deceleration.
- Equity markets can stall even when headline bank credit grows at a healthy 12%–14% YoY, if credit impulse rolls over from a higher pace.
- Broad credit impulse should combine scheduled commercial bank credit, corporate bonds, and NBFC lending—not bank loans alone.
- Policy tightening (such as the RBI's December 2026 +50 bps hike to 6.00%) raises marginal borrowing costs and compresses deposit liquidity, slowing the credit impulse with a lag.
faq:
- q: What is the exact formula for credit impulse?
  a: "Credit impulse is calculated as the year-on-year change in the annual flow of new credit, divided by nominal GDP: [(ΔCredit_t − ΔCredit_{t−1}) / Nominal GDP_t]. A positive reading means new lending relative to the economy is accelerating; a negative reading means credit creation is slowing even if total debt continues rising."
- q: Why do economists care more about credit impulse than headline credit growth?
  a: Suppose a firm borrows ₹10 crore to expand in Year 1 and ₹10 crore again in Year 2. Headline debt grows, yet the incremental demand added to GDP in Year 2 is zero because the spending flow did not rise. Asset prices and earnings revisions react sharply to that acceleration—or deceleration—in new borrowing.
- q: How does an RBI rate hike show up in India's credit impulse?
  a: Higher repo rates lift External Benchmark Lending Rates (EBLR) immediately and gradually raise Marginal Cost of Funds-Based Lending Rates (MCLR) and corporate bond yields. As borrowing becomes costlier and banks compete harder for sticky deposits, incremental loan growth cools—turning credit impulse lower two to four quarters later.
- q: Is negative credit impulse always bearish for Indian equities?
  a: Not necessarily for every sector. Negative credit impulse hits capital-goods, real estate, and leveraged smallcaps hardest while often sparing cash-rich IT exporters, pharma, and defensive staples. High-quality equity leaders can still compound if earnings stay resilient and valuations are reasonable.
cta:
  heading: Building institutional credit-cycle and liquidity signals?
  body: Goldfib Capital tracks RBI sectoral deployment, corporate bond issuance, and credit-impulse indicators to calibrate cyclical equity risk across India.
  subject: Credit impulse analytics enquiry
sources:
- title: Reserve Bank of India — Sectoral Deployment of Bank Credit & MPC (Dec 2026)
  url: https://www.rbi.org.in/
- title: MoSPI — Nominal & Real Quarterly GDP Estimates
  url: https://www.mospi.gov.in/
- title: SEBI — Corporate Bond Market Issuance Statistics
  url: https://www.sebi.gov.in/
---

Most retail investors watch headline **year-on-year bank credit growth**—cheering whenever it prints 13% or 15%. Institutional macro strategists look one derivative deeper. They track **credit impulse**: the change in the *flow* of new credit expressed as a share of nominal GDP.

That second-derivative framing explains one of the most confusing moments in markets: why cyclical equities, industrial order books, and banking multiples can stall even while headline credit growth looks brisk. In December 2026, with Q2 FY27 real GDP at **7.9%**, CPI inflation at **6.1%**, and the RBI delivering a calibrated **+50 bps** hike to **6.00%** (SDF **5.75%**, MSF **6.25%**), watching whether incremental borrowing accelerates or plateaus is critical for positioning ahead of FY28 earnings.

## The Mathematics of the Second Derivative

GDP is a **flow** variable (output produced over one year). Total credit outstanding is a **stock** variable. To compare lending fairly against economic activity, you must measure the **flow of new credit** (`ΔCredit = Credit_t − Credit_{t−1}`). Credit impulse takes one more step—measuring the *change* in that flow relative to nominal GDP:

$$\text{Credit Impulse}_t = \frac{\Delta \text{Credit}_t - \Delta \text{Credit}_{t-1}}{\text{Nominal GDP}_t}$$

```viz
type: waterfall
title: "Illustrative Credit Impulse Decomposition (% of Nominal GDP)"
unit: "%"
decimals: 1
steps:
  - ["Bank Credit ΔFlow", 1.8]
  - ["Corporate Bonds ΔFlow", 0.6]
  - ["NBFC / Non-Bank ΔFlow", 0.4]
  - ["FX / ECB Drag", -0.5]
  - ["=Net Broad Credit Impulse", 0]
caption: "Illustrative decomposition showing how broad Indian credit impulse aggregates incremental flows from banks, domestic bond markets, NBFCs, and external commercial borrowings (ECBs)."
```

::: example
**Illustrative Worked Calculation:** Suppose India's nominal GDP is **₹350 lakh crore**. In Year 1, total net new credit added across banks and bonds equals **₹28 lakh crore**. In Year 2, net new credit rises to **₹35 lakh crore**. The change in credit flow is `+₹7 lakh crore`, yielding a credit impulse of **+2.0% of GDP** (`7 / 350`). If in Year 3 new credit stays *flat* at ₹35 lakh crore, headline debt still grows—yet credit impulse falls to **0.0%**, withdrawing marginal acceleration from domestic demand.
:::

## How Credit Impulse Leads Real Activity & Equities

Historically across emerging and developed markets, turning points in credit impulse precede turning points in private capex, [Manufacturing PMI new orders](/blog/india-pmi-manufacturing-services-leading-signals/), and cyclical equity outperformance by **two to four quarters**. Equity markets price that directional shift as soon as deposit tightness or central-bank policy signals appear.

```viz
type: line
title: "Illustrative Lead-Lag: Credit Impulse (% GDP) vs Equity Cyclicals Index"
unit: ""
ymin: -4
tick_decimals: 0
x: ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8"]
series:
  - name: "Credit Impulse (% GDP)"
    color: "#c9a961"
    values: [-2.5, 0.2, 2.8, 3.5, 2.1, 0.4, -0.8, -1.2]
  - name: "Cyclical Excess Return"
    color: "#1a2f4a"
    dashed: true
    values: [-3.0, -2.0, 0.8, 2.6, 3.4, 2.0, 0.2, -1.0]
caption: "Illustrative quarterly sequence showing cyclical equity excess returns peaking roughly 1–2 quarters after the credit impulse peaks, even while aggregate loan books continue expanding."
```

## Comparing Credit Channels in India

Relying solely on RBI Scheduled Commercial Bank (SCB) loan growth can distort the impulse when corporates shift borrowing toward domestic bond markets or overseas loans in response to rate differentials.

| Credit Channel | Primary Borrowers | Rate-Hike Sensitivity | Key Monitoring Indicator |
|---|---|---|---|
| **Scheduled Commercial Banks** | Retail, MSME, working capital, infra | High (EBLR instant; MCLR lagged) | RBI fortnightly credit & CD ratio |
| **Corporate Bond Market** | AAA/AA corporates, PSUs, NBFCs | Very high (tracks G-Sec + credit spread) | SEBI monthly private-placement issuance |
| **NBFCs / HFCs** | Auto, gold, LAP, consumer durables | High (bank funding + NCD costs) | NBFC AUM growth & funding spreads |
| **External Commercial Borrowings** | Large exporters & capex groups | High (SOFR + FX hedging cost) | RBI monthly ECB inflow data |

::: warn
**The Credit-Deposit Ratio Constraint:** When bank loan growth persistently outpaces deposit growth, India's banking system credit-to-deposit (CD) ratio tightens sharply. Even without further repo hikes, banks must raise deposit rates or slow lending—acting as an organic brake on credit impulse and reinforcing the mechanics of [RBI monetary policy transmission](/blog/rbi-monetary-policy-transmission-repo-mclr/).
:::

## Tactical Portfolio Takeaways

Watching the credit impulse prevents allocators from chasing peak cyclical optimism late in the tightening cycle:

- **Rising Impulse From Negative Territory:** Favors domestic cyclicals, PSU/private banks, autos, cement, and mid/small-cap industrials—the exact fuel behind early-cycle [profit-to-GDP expansion](/blog/india-corporate-profit-to-gdp-cycle/).
- **Positive but Rolling Over:** Gradually shift incremental equity risk toward self-funded Quality, cash-generative Value, and export-earning franchises less dependent on incremental domestic leverage.
- **Sustained Negative Impulse:** Preserve balance-sheet resilience, tighten credit quality across fixed income, and watch sovereign curve steepening as precursors to eventual easing.

### Data Traps and Seasonality Adjustments

Constructing a reliable Indian credit impulse requires guarding against three statistical distortions that routinely produce false macro signals:

1. **Bank–Bond Substitution:** When corporate bond yields jump faster than bank MCLR rates, large conglomerates migrate borrowing from debt capital markets back onto bank balance sheets. Headline bank credit accelerates artificially, yet *total* broad credit impulse remains unchanged.
2. **One-Off Mergers & Reclassifications:** Corporate restructurings between NBFC parents and commercial banking subsidiaries can inflate reported scheduled bank loan totals overnight without injecting a single rupee of new demand into the real economy.
3. **Working-Capital Inflation Effects:** During sharp commodity surges, corporates borrow more working capital simply to finance identical physical inventory volumes at higher prices. Deflating credit flows against nominal GDP naturally corrects much of this nominal bloat, making the impulse far cleaner than raw rupee loan additions.

### Integrating Credit Impulse With Sovereign Yield Curves

Macro desks rarely interpret credit impulse in a vacuum. Pairing a slowing credit impulse with a **flattening or bear-flattening sovereign yield curve** (see [India G-Sec and SDL yield curve auction mechanics](/blog/india-gsec-sdl-yield-curve-auction-mechanics/)) confirms that tighter monetary policy is actively cooling marginal borrowing demand. Conversely, when credit impulse bottoms and turns upward just as the yield curve begins bull-steepening, early-cycle financials, industrials, and consumer discretionary equities frequently post their strongest multi-quarter excess returns before headline earnings revisions catch up.

By combining bank loans, domestic bond issuance, NBFC credit, and external commercial borrowings on a rolling 4-quarter smoothed basis—and removing merger distortions—institutional macro desks turn a noisy weekly RBI release into one of India's most reliable forward-looking cycle compasses.
