---
slug: india-gsec-sdl-yield-curve-auction-mechanics
title: "Indian G-Sec and SDL Yield Curve: Auction Mechanics, Spreads, and Duration Risk"
seo_title: "Indian G-Sec & SDL Yield Curve: Auctions and Duration Risk"
short: "Indian G-Sec & SDL Yield Curve"
description: "How Indian G-Sec and SDL auctions clear via RBI e-Kuber, why SDL spreads move with state supply, and how duration and DV01 measure fixed-income risk."
cluster: markets
level: intermediate
order: 20
date: '2026-12-23'
keywords:
  - indian g sec yield curve
  - sdl vs g sec spread india
  - rbi e kuber bond auction mechanics
  - modified duration dv01 india bonds
  - uniform vs multiple price auction rbi
  - state development loans india
answer: "India's sovereign yield curve prices Government Securities (G-Secs) and State Development Loans (SDLs) from 91 days to 40 years, anchored by RBI's 6.00% policy repo rate as of December 2026. Primary auctions clear on RBI's e-Kuber platform through uniform- or multiple-price bidding, while SDL spreads over G-Secs reflect state fiscal supply, liquidity, and statutory investor demand."
takeaways:
  - "G-Secs carry sovereign central-government credit backing, while SDLs carry implicit fiscal links to states and trade at a variable spread over comparable G-Secs."
  - "RBI conducts primary G-Sec and SDL auctions on e-Kuber using competitive bids from institutions and non-competitive allocations for retail and smaller entities."
  - "With the RBI repo rate at 6.00% in December 2026 after a 50 bps hike, curve slope and duration positioning drive bond mark-to-market volatility."
  - "Modified duration and DV01 convert basis-point yield moves directly into rupee gains or losses across treasury, debt-fund, and family-office portfolios."
faq:
  - q: "Why do State Development Loans (SDLs) yield more than central G-Secs of the same maturity?"
    a: "SDLs offer higher yields primarily to compensate buyers for lower secondary-market liquidity, fragmented issuance across 28 states and union territories, and differences in state fiscal deficits. Both G-Secs and SDLs qualify for bank Statutory Liquidity Ratio (SLR) holdings, and RBI manages SDL coupon and redemption payments through its state accounts."
  - q: "What is the difference between uniform-price and multiple-price RBI auctions?"
    a: "In a uniform-price auction, every successful competitive bidder pays the same cut-off price determined by RBI, which reduces the winner's curse during volatile cycles. In a multiple-price (French) auction, each winning bidder pays the exact price they bid, rewarding sharper pricing and disciplined bidding desks."
  - q: "How does RBI's December 2026 repo hike affect long-dated G-Sec prices?"
    a: "Following the December 2–4, 2026 MPC decision lifting the repo rate by 50 bps to 6.00% under calibrated tightening, short-end Treasury Bills reprice rapidly toward the policy corridor. Long-end 10- to 40-year G-Secs respond to inflation expectations (FY27 CPI projected at 5.3%), central borrowing supply, and term-premium shifts."
  - q: "Which entities dominate primary demand at Indian G-Sec and SDL auctions?"
    a: "Scheduled commercial banks hold large sovereign books to meet SLR and liquidity needs, while life insurers, pension funds such as EPFO and NPS, and provident funds anchor the 15- to 40-year sector. Mutual funds, primary dealers, and foreign portfolio investors (via FAR-eligible bonds) provide active marginal pricing."
cta:
  heading: "Want automated tracking for G-Sec auctions, SDL spreads, and portfolio DV01?"
  body: "Goldfib Capital builds custom fixed-income monitors that ingest RBI auction results, track state-wise SDL spreads, and quantify duration risk across institutional debt portfolios."
  subject: "G-Sec & SDL yield curve research enquiry"
sources:
  - title: "Reserve Bank of India — Monetary Policy Statement & Auction Press Releases"
    url: "https://www.rbi.org.in/"
  - title: "Clearing Corporation of India (CCIL) — Sovereign Yield Curve & NDS-OM Data"
    url: "https://www.ccilindia.com/"
  - title: "SEBI — Debt Market Regulatory Framework & Retail Participation"
    url: "https://www.sebi.gov.in/"
---

India's sovereign bond market anchors the cost of capital across every domestic asset class, from corporate debentures to bank lending rates and equity discount factors. Following the Reserve Bank of India's December 2–4, 2026 MPC decision—raising the policy repo rate by 50 bps to **6.00%** (SDF 5.75%, MSF and Bank Rate 6.25%) amid 7.9% Q2 FY27 real GDP growth and 6.1% headline CPI—understanding how Government Securities (G-Secs) and State Development Loans (SDLs) actually price and clear has become central to rupee portfolio construction.

## How the G-Sec and SDL Yield Curve Is Built

The Indian sovereign curve plots annualised yields across four core instrument groups: Treasury Bills (91-, 182-, and 364-day), dated fixed-coupon G-Secs (2 to 40 years), Floating Rate Bonds (FRBs), and SDLs issued by states typically around the 10- to 20-year belly. Secondary-market discovery runs primarily on RBI's NDS-OM screen, cleared via CCIL.

When RBI hikes the repo rate to 6.00%, the Standing Deposit Facility (5.75%) sets the overnight floor and the Marginal Standing Facility (6.25%) sets the ceiling. Short-term T-Bills reprice tightly against this corridor and expected liquidity conditions, while longer-dated G-Secs incorporate forward inflation expectations (FY27 CPI projected at 5.3%), central fiscal borrowing calendars, and pension-insurer duration demand.

```viz
type: line
title: "Illustrative Indian G-Sec vs SDL par yield curves (Dec 2026 calibrated tightening regime)"
unit: "%"
tick_decimals: 1
decimals: 2
ymin: 5.5
x: ["91D", "1Y", "3Y", "5Y", "7Y", "10Y", "15Y", "30Y"]
series:
  - name: "G-Sec"
    values: [6.05, 6.28, 6.50, 6.68, 6.82, 6.95, 7.12, 7.28]
    color: "#1a2f4a"
  - name: "SDL"
    values: [6.20, 6.48, 6.76, 6.98, 7.16, 7.34, 7.52, 7.66]
    color: "#c9a961"
    dashed: true
caption: "Illustrative curve snapshot showing upward slope from the 6.00% repo anchor and ~35–40 bps SDL spread around the 10-year tenor."
source: "Illustrative; anchored to Dec 2026 RBI policy corridor (repo 6.00%, SDF 5.75%, MSF 6.25%)."
```

Because India's headline curve rarely stays deeply inverted—as explained in our guide to [Indian sovereign yield curve inversion signals](/blog/india-yield-curve-inversion-signals/)—macro desks track **slope** (10Y minus 1Y) and **SDL spread** (10Y SDL minus 10Y G-Sec) separately. A widening SDL spread during heavy Q4 state borrowing signals supply indigestion even if central G-Secs remain well-bid.

| Instrument | Issuer | Typical Tenor | Auction Format | SLR Eligible | Secondary Liquidity |
| --- | --- | --- | --- | --- | --- |
| Treasury Bills | Government of India | 91D, 182D, 364D | Multiple-price discount | Yes | High |
| Dated G-Secs | Government of India | 2Y to 40Y | Uniform or multiple-price | Yes | Very high (benchmarks) |
| Floating Rate Bonds | Government of India | 7Y to 15Y | Multiple-price (spread over T-Bill) | Yes | Moderate |
| SDLs | State Governments / UTs | 5Y to 30Y | Multiple-price yield/price | Yes | Low to moderate |

## Inside RBI e-Kuber Auction Mechanics

Primary issuance of dated G-Secs and SDLs executes every week—typically Fridays for central G-Secs and Tuesdays for SDLs—on RBI's **e-Kuber** core banking platform. Participants submit competitive bids (specifying both price/yield and amount) or non-competitive bids reserved for eligible retail investors, regional rural banks, and smaller provident funds up to notified ceilings.

```viz
type: flow
title: "RBI e-Kuber primary G-Sec auction-to-settlement lifecycle"
steps:
  - title: "Issuance Calendar & Notification"
    sub: "RBI releases half-yearly indicative borrowing calendar and confirms weekly security, tenor, notified amount, and green-shoe option days before the auction."
    tag: "T-4 to T-7"
  - title: "Primary Dealer Underwriting & Bidding Window"
    sub: "Primary Dealers commit Minimum Underwriting Commitments (MUC) and bid competitively; eligible retail and small funds place non-competitive bids via Retail Direct or banks."
    tag: "Auction Day AM"
  - title: "Cut-off Determination & Devolvement Check"
    sub: "RBI stacks bids from highest price (lowest yield) until the notified size is filled. Under uniform pricing all winners pay the cut-off; under multiple pricing winners pay their bid."
    tag: "Auction Day PM"
  - title: "T+1 DvP Settlement via CCIL"
    sub: "Funds move through RTGS current accounts and securities credit to SGL/CSGL demat accounts on a Delivery-versus-Payment basis on the next business day."
    tag: "T+1 Settlement"
caption: "End-to-end e-Kuber workflow from indicative borrowing calendar through competitive bidding, cut-off pricing, and CCIL Delivery-versus-Payment settlement."
```

Two practical details distort primary-market pricing compared with textbook auctions:

1. **Green-shoe option**: RBI may retain an additional ₹2,000 crore per notified security (within the announced cap) to smooth supply when bid-to-cover ratios are strong.
2. **Primary Dealer devolvement**: If institutional bids come in weak and yields demand an excessive tail over secondary NDS-OM quotes, RBI may reject extreme bids and devolve the unsubscribed balance onto Primary Dealers, temporarily widening secondary spreads until dealers distribute inventory.

## What Drives SDL-to-G-Sec Spreads

State Development Loans are legally issued by individual states, yet RBI acts as banker and debt manager, automatically servicing coupons and principal out of states' consolidated accounts and devolved central tax transfers. Consequently, outright default risk is treated as low by Indian markets, making **liquidity**, **issuance concentration**, and **fiscal trajectory** the real spread drivers.

In calm quarters, 10-year SDLs frequently clear 25 to 35 bps above comparable G-Secs. During heavy fiscal-year-end state borrowing—when quarterly SDL calendars exceed bank and insurer appetite—the spread routinely widens to 45 to 60 bps, creating a tactical pickup for buy-and-hold insurance books and family offices willing to absorb thinner secondary exits.

::: note Why State Spreads Cluster Despite Different Balance Sheets
Indian bond markets often price weaker and stronger states within a narrow 3–8 bps band of each other during ordinary auctions because investors rely on SLR eligibility, RBI's Consolidated Sinking Fund discipline, and implicit fiscal backstops. Dispersion widens mainly during funding shocks or when a single state prints disproportionately large supply in consecutive weeks.
:::

## Measuring Duration Risk and DV01 on Rupee Portfolios

When monetary policy shifts—such as the 50 bps repo hike to 6.00% in December 2026—duration determines whether a bond portfolio preserves capital or suffers immediate mark-to-market drawdowns. **Modified Duration** approximates the percentage price change for a 100 bps (1.00%) parallel shift in yield, while **DV01** (Dollar/Rupee Value of 1 basis point) expresses that sensitivity in exact rupees.

$$\text{Price Change} \approx -\text{Modified Duration} \times \Delta y \times \text{Market Value}$$

$$\text{DV01} = \text{Market Value} \times \text{Modified Duration} \times 0.0001$$

::: example Illustrative DV01 & Mark-to-Market Impact on ₹100 Crore
Consider an **illustrative** ₹100 crore institutional holding in a newly issued 10-year benchmark G-Sec trading at par with a 6.95% semi-annual coupon and a Modified Duration of **7.05 years**:
- **DV01**: `₹100 crore × 7.05 × 0.0001 = ₹7.05 lakh` per 1 bp yield move.
- **+25 bps yield shock** (to 7.20%): Approximate mark-to-market loss of **₹1.76 crore** (-1.76%), offset slightly by positive convexity on larger moves.
- **+50 bps yield shock** (to 7.45%): Approximate loss of **₹3.53 crore** (-3.53%), compared against roughly ₹1.74 crore of quarterly coupon carry.
- **Contrast with a 3-year G-Sec** (Modified Duration ~2.60 years): The same +50 bps shock causes roughly **₹1.30 crore** (-1.30%) in MTM loss.
:::

This asymmetry explains why bank treasuries and debt mutual funds monitor policy tightening transmission closely (see our breakdown of [RBI monetary policy transmission from repo to MCLR](/blog/rbi-monetary-policy-transmission-repo-mclr/)). Shorter-duration books absorb rate hikes with far less volatility and reinvest maturing coupons sooner at higher yields, whereas long-duration portfolios deliver outsized capital gains only once inflation—tracked via [India's CPI inflation framework](/blog/what-is-inflation-cpi-india/)—decisively peaks.

::: warn Don't Confuse HTM Accounting With Zero Economic Risk
Commercial banks may shield Held-to-Maturity (HTM) sovereign books from daily profit-and-loss swings, but economic duration risk remains real. If a non-bank investor—such as a family office, AIF, or corporate treasury—holds 10-year SDLs inside an MTM vehicle and faces liquidity calls during a bear-steepening cycle, wide SDL bid-ask spreads can amplify realised exit losses beyond the headline G-Sec yield move.
:::

For corporate-credit investors, sovereign yields and SDL curves form the exact base layer onto which default and liquidity premiums are stacked. Continue to our guide on [Indian corporate bond credit spreads (AAA to BBB)](/blog/indian-corporate-bond-credit-spreads-guide/) to see how institutional desks price corporate NCD risk above the sovereign curve.
