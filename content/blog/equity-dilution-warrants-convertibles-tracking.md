---
slug: equity-dilution-warrants-convertibles-tracking
title: "Tracking Equity Dilution in India: Warrants, FCCBs, CCPS, QIPs and ESOP Overhang"
seo_title: "Equity Dilution Tracking in India: Warrants & CCPS"
short: "Tracking equity dilution in India"
description: "Track Indian equity dilution from warrants, FCCBs, CCPS, QIPs, and ESOPs under SEBI ICDR and Ind AS 33. Includes fully diluted market cap math."
cluster: research
level: intermediate
order: 58
date: '2026-12-23'
keywords:
  - equity dilution India warrants
  - preferential warrants SEBI ICDR
  - FCCB CCPS dilution calculation
  - fully diluted market cap India
  - Ind AS 33 diluted EPS trap
  - QIP equity dilution impact
answer: "Headline market cap and basic EPS in India routinely omit pending share issuances from preferential promoter warrants, Compulsory Convertible Preference Shares (CCPS), Foreign Currency Convertible Bonds (FCCBs), and unvested ESOPs. Institutional analysts build a fully diluted share count using the Treasury Stock Method (options/warrants) and If-Converted Method (convertibles) under Ind AS 33 to price true per-share ownership."
takeaways:
  - "Preferential warrants in India require only 25% upfront payment with an 18-month conversion window—creating asymmetric promoter upside while diluting minority holders if exercised."
  - "Always distinguish *value-accretive* QIP dilution (funding high-ROIC expansion above book value) from *value-destructive* dilution (plugging losses or issued below book value)."
  - "Check NSE/BSE 'Shareholding Pattern' and 'Board Outcome' filings quarterly—screeners lag newly allotted warrants until actual conversion hits the paid-up equity base."
  - "Apply the Treasury Stock Method for warrants/ESOPs and add net dilution shares straight into Market Cap *before* computing P/E, EV, or DCF fair value per share."
faq:
  - q: "How do preferential warrants work under SEBI (ICDR) Regulations in India?"
    a: "Under SEBI (ICDR) Regulations, a listed Indian company may issue convertible warrants to promoters or investors via special resolution at a floor price tied to recent trading averages. Allottees pay just 25% upfront and have 18 months to pay the remaining 75% and convert each warrant into one equity share. If the stock falls below the conversion price, allottees may forfeit the 25% deposit."
  - q: "What is the Treasury Stock Method for calculating warrant and ESOP dilution?"
    a: "For in-the-money warrants or stock options (exercise price < current share price), assume all instruments are exercised and the company uses cash proceeds received to buy back shares at the current market price. Net New Shares = Total Warrants × (Market Price − Exercise Price) ÷ Market Price. Note that remaining unpaid 75% cash proceeds on warrants reduce net debt in Enterprise Value."
  - q: "What is the difference between basic EPS and diluted EPS under Ind AS 33?"
    a: "Basic EPS divides parent PAT by weighted-average outstanding ordinary shares. Diluted EPS expands the denominator for all *dilutive* potential ordinary shares (ESOPs, warrants, CCPS, FCCBs) as though converted at the start of the period—and removes saved after-tax coupon interest on convertible debt from the numerator. Anti-dilutive instruments (which would raise EPS) are excluded."
  - q: "When does equity dilution destroy shareholder value?"
    a: "Dilution destroys value per share whenever new shares are issued below intrinsic value (or below book value for banks/NBFCs), issued at steep discounts to related parties, or repeatedly raised every 18–24 months to cover weak operating cash flow rather than fund high-ROIC growth projects."
cta:
  heading: "Need fully diluted cap-table tracking across your NSE small- and mid-caps?"
  body: "Goldfib Capital audits pending SEBI ICDR warrants, ESOP pools, CCPS, and FCCB conversion triggers to calculate true diluted EPS and target prices."
  subject: "Equity dilution and warrant tracking enquiry"
sources:
  - title: "SEBI — Issue of Capital and Disclosure Requirements (ICDR) Regulations"
    url: "https://www.sebi.gov.in/"
  - title: "Ministry of Corporate Affairs — Ind AS 33 Earnings Per Share"
    url: "https://www.mca.gov.in/"
  - title: "NSE India — Corporate Filings, Preferential Issues & Shareholding Patterns"
    url: "https://www.nseindia.com/"
---

A company growing consolidated net profit at 20% annually sounds impressive—until a serial stream of QIPs, promoter warrants, ESOP grants, and convertible debentures expands the share count by 10% every year, quietly cutting **per-share EPS compounding** in half.

In Indian mid- and small-cap equities, **untracked equity overhang** routinely distorts headline market cap, trailing P/E, and DCF targets. This guide lays out the exact dilution formulas under **Ind AS 33** and **SEBI (ICDR)** plus an illustrative worked cap table.

## The five dilution instruments in Indian markets

Every convertible instrument behaves differently on cash inflow, coupon savings, and dilution timing. Standard screeners display only issued equity shares—leaving investors blind to overhanging conversions until shares hit demat accounts.

| Instrument | Upfront Cash | Conversion Window | Dilution Math Method | Primary Indian Red Flag |
| --- | --- | --- | --- | --- |
| Preferential Warrants | 25% upfront | Up to 18 months | Treasury Stock + 75% cash | Issued to promoters near cycle troughs |
| ESOPs / RSUs | None (at exercise) | 3–5 yr vesting | Treasury Stock Method | Annual pool grants > 2% of equity |
| CCPS / CCDs | 100% upfront | Mandatory date | If-Converted Method | Hidden pre-IPO investor ratchets |
| FCCBs / FCEBs | 100% upfront | 3–5 yrs (put/call) | If-Converted (if in-money) | Debt-to-equity cliff if out-of-money |
| QIP / Rights Issue | 100% at allotment | Immediate | Direct share addition | Serial raises below book or low ROIC |

Always verify actual issued equity dilution against both [trailing vs forward P/E traps](/blog/pe-ratio-vs-forward-pe-india-traps/) and [Piotroski F-Score dilution checks](/blog/piotroski-f-score-indian-stock-screening/).

## Building a fully diluted share count: formulas and visual stack

Under **Ind AS 33**, two complementary institutional formulas prevent double-counting either share dilution or cash proceeds received upon conversion. Applying the Treasury Stock Method to options and warrants while using the If-Converted Method for preference shares and convertible bonds ensures your target-price denominator matches Enterprise Value cleanly.

- **Treasury Stock Method (Warrants & ESOPs):** `Net Incremental Shares = N × (1 − Exercise Price / Current Price)` *(only when `Current Price > Exercise Price`)*
- **If-Converted Method (CCPS / FCCBs):** `Diluted EPS = [PAT + Convertible Interest × (1 − Tax)] / (Basic Shares + New Converted Shares)`
- **Fully Diluted Market Cap:** `Basic Shares × Price + Full Overhang Shares × Price` *(credit unpaid 75% warrant cash or avoided FCCB debt directly to Net Debt when computing Enterprise Value)*

```viz
type: stacked
title: "Illustrative basic vs fully diluted share count across 3 profiles (Cr shares)"
unit: " Cr"
decimals: 1
label_width: 170
series: ["Basic shares", "Warrants", "ESOP pool", "CCPS / FCCB"]
rows:
  - label: "Clean Compounder"
    values: [10.0, 0.0, 0.2, 0.0]
  - label: "Growth Mid-Cap"
    values: [10.0, 0.8, 0.5, 0.4]
  - label: "Serial Diluter"
    values: [10.0, 2.2, 0.9, 1.5]
caption: "Illustrative overhang comparison on a 10.0 crore basic share base. The serial diluter carries 46% potential share-count overhang (4.6 Cr new shares)—cutting future per-share EPS upside dramatically."
```

:::example Illustrative rupee worked example: 18% hidden warrant & FCCB overhang
Consider an illustrative Indian specialty company trading at **₹500 per share** with **10.0 crore basic shares** (**₹5,000 crore headline market cap**) and **₹200 crore core PAT** (**₹20.0 basic EPS; 25.0x P/E**).

Reading the **Ind AS 33 EPS Note** and recent **SEBI ICDR** exchange filings uncovers:
1. **1.5 crore promoter warrants** struck at **₹300** (`25%` = ₹112.5 Cr already received; remaining `75%` = ₹337.5 Cr unpaid).
   - `Gross share addition = 1.5 Cr`; under Treasury Stock Method at ₹500: `1.5 × (1 − 300/500) = 0.60 Cr net shares`.
2. **0.6 crore vested/unvested ESOPs** struck at **₹100**.
   - `Net ESOP shares = 0.6 × (1 − 100/500) = 0.48 Cr net shares`.
3. **₹400 crore FCCB** (3% coupon = ₹12 Cr interest, ₹9 Cr post-tax) convertible into **0.8 crore shares** (effective conversion ₹500—at the money; treat conservatively if stock climbs further).

On the simplified diluted base (**11.08 Cr shares**, ex-out-of-money FCCB), **diluted EPS falls from ₹20.0 to ₹18.05**, raising true P/E from **25.0x to 27.7x**—and on a full future-exercise scenario (**12.9 Cr shares** including FCCB), per-share ownership drops by **22.5%**. Remember to deduct the remaining **₹337.5 Cr** warrant inflow from debt when valuing EV!
:::

## Tracking the SEBI ICDR preferential warrant timeline

Because warrants convert in tranches over 18 months, retail investors often forget the announcement long before actual shares dilute Q4 EPS. Plot every milestone directly in your watchlist tracker:

```viz
type: timeline
title: "Typical SEBI (ICDR) preferential warrant issuance & dilution timeline"
events:
  - when: "Day 0"
    title: "Board approval & ICDR floor price"
    sub: "Pricing date set (higher of 90-day or 10-day VWAP per SEBI ICDR Reg. 164)."
    hl: true
  - when: "Day 30"
    title: "Shareholder special resolution"
    sub: "75% majority vote required; inspect promoter vs independent institutional voting."
  - when: "Day 45"
    title: "25% upfront deposit & allotment"
    sub: "Warrants issued; NOT yet in basic share count—must track manually in diluted model."
    hl: true
  - when: "Months 3–17"
    title: "Rolling tranche conversions"
    sub: "Balance 75% paid; periodic dilution hits NSE shareholding & diluted EPS."
  - when: "Month 18"
    title: "Final expiry / forfeiture deadline"
    sub: "Unexercised warrants lapse and the 25% upfront deposit is forfeited to the company."
caption: "Lifecycle of a preferential warrant issue under SEBI (ICDR) Regulations. Note the 18-month gap between Day 0 announcement and final Month 18 share-count expansion."
```

## Five Indian dilution red flags to monitor every quarter

Check NSE/BSE **Regulation 31 shareholding patterns**, **Board Outcome disclosures**, and **Ind AS 33 EPS notes** each quarter for five recurring warning signs that erode minority per-share compounding even while consolidated headline PAT looks healthy on screener summaries.

- **Repeated warrant pricing at depressed lows:** Promoters issuing warrants to themselves right after temporary bad quarters—locking in asymmetric optionality before earnings rebound.
- **Forfeited warrants without governance explanation:** Issuing warrants that later lapse when shares drop, only to re-issue fresh warrants at lower floor prices (check SEBI cooling-off rules).
- **Hidden pre-IPO investor anti-dilution ratchets:** Review the DRHP Capital Structure chapter carefully for CCPS conversion ratios tied to IPO valuation outcomes.
- **Excessive executive ESOP burn:** Technology or consumer boards granting **>2%–3% of equity annually** at deep discounts (e.g., ₹10 face value) mask real employee cash-compensation cost inside diluted shares rather than EBITDA.
- **Below-book QIPs in financials:** As covered in our [P/B and ROE justified valuation guide](/blog/pb-ratio-roe-justified-valuation-india/), issuing equity below 1.0x book permanently destroys intrinsic value per share.

:::note Check dilution inside your governance score
Combine three-year share-count CAGR (`< 1%` ideal, `> 4%` flagged) with capital-allocation discipline inside our [management governance scorecard](/blog/management-governance-scorecard-india-equities/).
:::

## Reconciling five-year share-count CAGR against PAT growth

A clean final check compares **5-year consolidated PAT CAGR** directly against **5-year diluted EPS CAGR** in your financial model. If PAT grew 18% annually while diluted EPS compounded at just 11%, equity dilution absorbed **nearly 40% of business value creation**.

Always verify where QIP or warrant proceeds actually went: debt paydown and high-ROIC greenfield plants compound shareholder wealth eventually, whereas funding recurring operating losses or working-capital bloat destroys per-share equity permanently.
