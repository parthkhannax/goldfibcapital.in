---
slug: inr-usd-hedging-forwards-ndf-currency-futures
title: "Hedging INR/USD Exposure: Onshore Forwards, Exchange Futures, and Offshore NDFs"
seo_title: "INR/USD Hedging: Forwards, Futures & Offshore NDFs"
short: "INR/USD Hedging Instruments"
description: "Compare onshore OTC forwards, NSE/BSE & GIFT City currency futures, and offshore NDFs for hedging INR/USD exposure under FEMA and RBI's 2026 rate regime."
cluster: markets
level: advanced
order: 24
date: '2026-12-23'
keywords:
  - inr usd hedging india
  - onshore forward vs ndf india
  - currency futures nse bse hedging
  - fema contracted exposure hedging
  - usd inr forward premium calculation
  - gift city ifsc ndf inr
answer: "Indian corporates, funds, and exporters hedge INR/USD risk across three main venues: onshore OTC bank forwards (cash-settled or deliverable against FEMA underlying exposure), exchange-traded currency futures on NSE/BSE or GIFT City IFSC, and offshore Non-Deliverable Forwards (NDFs) settled in USD. Hedging cost hinges on the India–US interest-rate differential, cross-currency basis, and margin drag."
takeaways:
  - "Covered interest-rate parity anchors INR/USD forward premiums to the rate differential between rupee yields (repo 6.00% in Dec 2026) and US dollar rates."
  - "Onshore OTC forwards dominate large corporate hedging because they allow custom amounts, exact settlement dates, and physical delivery—but require FEMA-compliant underlying exposure."
  - "Exchange-traded currency futures reduce bilateral counterparty risk via central clearing, while demanding daily mark-to-market cash variation margin."
  - "Offshore NDFs—and RBI-permitted GIFT City IFSC bank NDF participation—serve global investors and offshore treasuries without domestic rupee bank accounts, pricing off global dollar liquidity."
faq:
  - q: "Why do USD/INR forward premiums rise or fall when RBI or the US Fed changes interest rates?"
    a: "Under covered interest-rate parity, the annualised USD/INR forward premium roughly equals the rupee interest rate minus the US dollar interest rate. When RBI raises the policy repo rate (as in December 2026, up 50 bps to 6.00%) while US rates hold steady or ease, the forward premium widens—raising hedging cost for USD importers while boosting forward realisation for INR exporters."
  - q: "Can any resident Indian investor freely trade USD/INR currency futures without underlying exposure?"
    a: "SEBI and RBI updated exchange-traded currency derivatives frameworks in 2024–2025 to reinforce FEMA requirements that participants hold valid contracted or anticipated underlying currency exposure (up to notified limits with documentation/declaration). Always verify current exchange circulars and bank AD-Cat I documentation rules before executing non-commercial trades."
  - q: "What is the key difference between an onshore OTC forward and an offshore NDF?"
    a: "An onshore forward is traded between a domestic entity and an Authorised Dealer (AD Category-I) bank under FEMA, typically settling deliverable INR against USD on the value date. An offshore NDF trades outside onshore India (e.g. Singapore, London, Dubai) or via eligible IFSC Banking Units and settles solely in USD for the net difference between the contracted NDF rate and the FBIL/RBI reference fixing."
  - q: "Why do onshore forward rates and offshore NDF rates sometimes diverge?"
    a: "Because capital controls restrict seamless physical arbitrage between onshore INR funding markets and offshore dollar-settled pools, sharp risk-off episodes, equity outflows, or domestic RBI FX interventions can push offshore NDF implied yields sharply above or below onshore forward premiums—a gap desks monitor as the onshore-offshore basis."
cta:
  heading: "Need automated FX hedge-cost modelling and FEMA exposure tracking?"
  body: "Goldfib Capital builds treasury analytics dashboards comparing live forward premiums, futures basis, NDF spreads, and MTM liquidity buffers across INR/USD exposures."
  subject: "INR/USD FX hedging analytics enquiry"
sources:
  - title: "Reserve Bank of India — Foreign Exchange Management (Derivative Contracts) Directions"
    url: "https://www.rbi.org.in/"
  - title: "NSE India — Currency Derivatives Segment Specifications"
    url: "https://www.nseindia.com/"
  - title: "CCIL — Forex Forward & Settlement Infrastructure"
    url: "https://www.ccilindia.com/"
---

For Indian exporters, USD-debt borrowers, global capability centres, and foreign portfolio investors, unhedged **INR/USD** volatility can wipe out an entire quarter's operating margin in days. Choosing between **onshore OTC forwards**, **exchange-traded currency futures**, and **offshore Non-Deliverable Forwards (NDFs)** depends on three institutional constraints: **FEMA eligibility**, **all-in carry plus basis cost**, and **daily cash-margin liquidity**.

## Pricing INR/USD Hedges via Interest-Rate Parity

Unlike directional FX bets, institutional forward pricing starts from **covered interest-rate parity (CIP)**. The forward premium on USD/INR reflects the yield differential between borrowing rupees and borrowing US dollars over the hedge tenor, adjusted for cross-currency basis and dealer spreads.

$$F \approx S \times \frac{1 + r_{\text{INR}} \cdot (t/360)}{1 + r_{\text{USD}} \cdot (t/360)}$$

Following the RBI's December 2026 MPC hike taking the policy repo rate to **6.00%** (amid 6.1% headline CPI and 7.9% Q2 FY27 real GDP growth), wider India–US rate spreads mechanically **increase the forward USD/INR premium**. That raises protection cost for Indian importers paying USD invoices, while letting IT/pharma exporters lock in **higher future rupee realisations** than spot.

```viz
type: stacked
title: "Illustrative all-in annualised hedging cost components for a USD importer (%)"
unit: "%"
decimals: 2
label_width: 175
series:
  - "Rate Differential (CIP)"
  - "Cross-Currency Basis"
  - "Bid-Ask & Margin Drag"
rows:
  - label: "Onshore OTC Forward (6M)"
    values: [2.15, 0.15, 0.12]
  - label: "NSE/BSE Futures (Near)"
    values: [2.15, 0.22, 0.28]
  - label: "Offshore NDF (6M, Calm)"
    values: [2.15, 0.35, 0.18]
  - label: "Offshore NDF (6M, Stress)"
    values: [2.15, 1.15, 0.40]
caption: "Illustrative cost breakdown showing how basis and liquidity drag separate venues—especially in offshore NDFs during risk-off dollar squeezes."
source: "Illustrative treasury pricing framework (not live market quotes)."
```

## Onshore Forwards vs Exchange Futures vs Offshore NDFs

Each venue solves a different structural problem around settlement currency, counterparty credit, FEMA compliance, and liquidity beyond 3 months.

| Dimension | Onshore OTC Forward | Exchange Currency Futures (NSE/BSE & IFSC) | Offshore NDF (SGX/London/IBUs) |
| --- | --- | --- | --- |
| Primary Users | Corporates, banks, exporters/importers | Treasuries, eligible corporates, FPIs (IFSC) | Global FPIs, MNC parents, offshore funds |
| Settlement | Deliverable INR/USD or cash cancellation | Cash-settled in INR (onshore) / USD (IFSC) | Cash-settled in USD vs FBIL reference fixing |
| Contract Sizes & Dates | Custom amounts & broken dates (up to 5Y+) | Standardised lots ($1,000 onshore) & monthly expiries | Custom OTC notional; deep 1M–12M tenors |
| Counterparty Risk | Bilateral with AD Cat-I bank (ISDA/CSA) | Centrally cleared (minimal bilateral risk) | Bilateral OTC or cleared via CCP |
| Cash Margin Drag | Credit line / zero daily MTM (unless CSA) | Initial margin + daily cash MTM variation | CSA collateral or prime-broker margin |
| FEMA Documentation | Strict underlying exposure audit trail | Valid underlying exposure per RBI/SEBI norms | Outside onshore FEMA (for offshore entities) |

Read our macro primer on [India's current account deficit and rupee depreciation](/blog/current-account-deficit-and-rupee-depreciation/) to see how trade deficits, oil prices, and RBI reserves pull spot USD/INR and widen the onshore–offshore NDF basis during global shocks.

## Choosing the Right Venue Under FEMA and Liquidity Rules

Treasury desks follow a disciplined sequence rather than picking whichever quote screen shows the tightest pip spread. Because **daily mark-to-market cash calls** on futures can strain working capital during sharp rupee swings—similar to equity [SPAN and VaR margin spikes](/blog/derivative-margin-optimization-span-var/)—many Indian corporates still execute core balance-sheet hedges through bank credit lines on the OTC forward desk.

```viz
type: flow
title: "Institutional INR/USD FX hedge selection & execution workflow"
steps:
  - title: "Verify Legal Entity & FEMA Eligibility"
    sub: "Confirm whether the exposure sits inside an Indian resident entity (FEMA AD Cat-I rules apply) or an offshore fund/IFSC unit eligible for USD-settled NDFs or GIFT City futures."
    tag: "Compliance Gate"
  - title: "Map Cash-Flow Certainty (Contracted vs Anticipated)"
    sub: "Separate firm invoices and USD debt schedules (deliverable forwards ideal) from rolling forecast revenues (partial layered ratios avoid over-hedging cancellations)."
    tag: "Exposure Audit"
  - title: "Compare All-In Venue Cost Including Margin Drag"
    sub: "Price the bank forward quote against annualised futures roll cost + funding cost of initial/MTM margins, and check onshore-vs-NDF basis for cross-border groups."
    tag: "Pricing Check"
  - title: "Execute, Document & Track Hedge Effectiveness"
    sub: "Archive invoice/LC references with the AD bank, monitor hedge accounting (Ind AS 109) effectiveness ratios, and review roll windows before expiry liquidity thins."
    tag: "Post-Trade"
caption: "Four-stage corporate treasury workflow ensuring FEMA compliance, accurate all-in cost comparison, and Ind AS 109 hedge-accounting alignment."
```

## Worked Example: Hedging a USD 10 Million 6-Month Exposure

::: example Illustrative USD 10 Million Importer & Exporter Comparison
Assume spot USD/INR is **86.00** (illustrative), and a 6-month onshore forward quotes an annualised premium of **2.40%** (+₹1.032 forward points), giving an outright 6-month forward rate of **87.032**:
- **Notional exposure**: `USD 10,000,000` (spot equivalent **₹86.00 crore**).
- **Importer locking USD payable via 6M OTC Forward**: Locks in **₹87.032 crore**—paying **₹1.032 crore** above spot to eliminate upside USD/INR risk. If spot rises to 89.50 at maturity, the hedge saves **₹2.468 crore** in cash outflow.
- **Exporter locking USD receivable via 6M OTC Forward**: Receives **₹87.032 crore**—gaining **₹1.032 crore** of forward carry pickup over spot. If spot drops to 84.50, the exporter protects **₹2.532 crore** of rupee revenue.
- **Funding trap on exchange futures**: Rolling the same $10M position on NSE futures (10,000 contracts of $1,000) eliminates bank counterparty risk, **but** a ₹2.00 adverse move forces **₹2.00 crore** of immediate next-day MTM cash payout funded out of working-capital lines (costing extra rupee interest near 6.00%+ repo benchmarks; see [RBI monetary policy transmission](/blog/rbi-monetary-policy-transmission-repo-mclr/)).
:::

## Onshore–Offshore Basis and GIFT City IFSC

Historically, India's capital account restrictions split INR liquidity cleanly into two pools: onshore deliverables and offshore NDFs. Sharp global equity outflows often pushed offshore NDFs **weaker** (higher USD/INR implied rate) than onshore forwards, triggering speculative spillover until RBI intervened.

RBI's liberalisation permitting domestic AD Category-I banks (with IFSC Banking Units in **GIFT City**) to participate selectively in NDF markets has narrowed extreme pricing gaps in normal regimes. Even so, cross-border basis spikes remain an early-warning indicator of dollar funding stress—and link directly to long-end sovereign bond flows covered in our guide to the [Indian G-Sec and SDL yield curve](/blog/india-gsec-sdl-yield-curve-auction-mechanics/).

::: warn Never Hedge More Than Your Economic Exposure—or Ignore Basis Risk
Over-hedging projected export revenue turns a treasury risk manager into a naked FX speculator: if orders cancel during a global slowdown while INR weakens, the cancelled forward creates an unfunded cash loss. Similarly, matching an onshore physical liability to a 12-month offshore NDF exposes the balance sheet to **fixing mismatch** between the bank's settlement rate and the FBIL reference fixing used by the NDF.
:::

Beyond linear forwards and futures, mature Indian treasuries selectively add **vanilla FX options**—such as zero-cost collars (buying a protective floor while capping upside beyond a target strike)—to reduce headline hedge cost without exposing balance sheets to uncapped downside. Under **Ind AS 109**, documenting hedge designation, effectiveness ratios, and time-value exclusions upfront keeps mark-to-market swings inside Other Comprehensive Income (OCI) rather than distorting quarterly operating profit.

Equally important is **tenor laddering**: rather than locking 100% of projected annual FX exposure on a single RBI policy day or peak dollar squeeze, corporate investment committees hedge 60–80% of firm near-quarter cash flows and step down to 25–40% for quarters three and four. That discipline dampens forward-rate regret while keeping bank credit lines open for working capital and opportunistic extensions.

Best-practice corporate treasuries blend tools systematically: **layered 3–12 month deliverable bank forwards** for firm invoices and debt coupons, **vanilla FX options** (collars or capped forwards where FEMA-permitted) to preserve partial upside, and strict **real-time basis monitoring** across onshore and GIFT City screens before rolling large hedges.
