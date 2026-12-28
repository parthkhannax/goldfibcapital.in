---
slug: adr-gdr-vs-domestic-shares-arbitrage-india
title: "ADR & GDR vs Domestic Indian Shares: Two-Way Fungibility & Arbitrage Limits"
seo_title: "Indian ADR/GDR vs Domestic Share Arbitrage & Fungibility"
short: "ADR/GDR vs local share arbitrage"
description: "Why Indian ADRs like HDFC Bank, Infosys, and ICICI Bank trade at premiums to NSE shares, two-way fungibility limits, FX friction, and tax arbitrage rules."
cluster: ipo
level: advanced
order: 55
date: '2026-12-23'
keywords: [Indian ADR GDR arbitrage, two-way fungibility RBI SEBI, ADR premium vs NSE price, HDFC Bank ADR premium explained, sponsored ADR conversion India, cross-border equity arbitrage India]
answer: "Indian ADRs and GDRs represent domestic shares held by a foreign custodian and traded on NYSE, Nasdaq, or Luxembourg. Despite two-way fungibility allowing conversion back into NSE/BSE shares and re-issuance up to headroom limits, persistent premiums occur due to RBI foreign-ownership caps, FX conversion spreads, custody cancellation fees, and tax friction."
takeaways:
  - "Two-way fungibility is not unlimited: re-conversion of domestic shares into ADRs is strictly capped by the headroom created by prior ADR cancellations."
  - "A persistent ADR premium (e.g., 5–15% over NSE) signals scarce foreign-ownership room or strong US ETF demand rather than an easy risk-free arbitrage."
  - "Converting an ADR into local NSE shares takes several settlement cycles and exposes arbitrageurs to INR/USD FX risk, STT, capital gains tax, and custodian fees."
  - "When ADR discounts emerge during US risk-off sell-offs, overnight arbitrageurs often anticipate a gap-down on NSE—though domestic institutional buying can absorb it."
faq:
  - q: "Why can an Indian ADR trade at a 10% premium to its NSE share price?"
    a: "When foreign institutional ownership approaches sectoral or RBI limits, global investors cannot easily buy more domestic NSE shares. Demand funnels into the fixed pool of US-listed ADRs, pushing prices above the INR-equivalent NSE quote until cancellations create headroom."
  - q: "What is limited two-way fungibility for Indian ADRs and GDRs?"
    a: "Introduced by the RBI and SEBI, limited two-way fungibility permits investors to cancel ADRs into underlying domestic shares on NSE/BSE, and allows local shares to be re-converted into ADRs *only* up to the cumulative number of ADRs previously cancelled—preventing net expansion of the foreign float beyond regulatory caps."
  - q: "Can a retail investor in India buy ADRs to arbitrage against NSE shares?"
    a: "No practical risk-free arbitrage exists for retail investors. Buying US-listed ADRs under the RBI Liberalised Remittance Scheme (LRS) carries TCS withholding, high FX spreads, brokerage charges, and strict rules prohibiting derivative/speculative remittance strategies."
  - q: "Do Indian ADRs and domestic shares carry the same dividend and voting rights?"
    a: "Yes economically—dividend payouts are converted from INR to USD net of Indian withholding tax and custodian pass-through fees. Voting rights are exercised indirectly through the depository bank (e.g., Citibank or JPMorgan) as instructed by ADR holders."
cta:
  heading: "Tracking cross-border equity flows, ADR premiums, and FPI limits?"
  body: "Goldfib monitors MSCI/FTSE foreign-room headroom, ADR-to-local basis spreads, and secondary institutional block execution across Indian large-caps."
  subject: "Cross-border ADR & FPI flow note"
sources:
  - title: "SEBI — Depository Receipts Scheme & Framework Overview"
    url: "https://www.sebi.gov.in/legal/circulars/oct-2019/framework-for-issue-of-depository-receipts_44615.html"
  - title: "NSE — Equity Market Capitalisation & Foreign Investment Monitoring"
    url: "https://www.nseindia.com/market-data/live-equity-market"
  - title: "Trilegal — Cross-Border Equity & Depository Receipts Commentary"
    url: "https://trilegal.com/"
---

On paper, an American Depositary Receipt (ADR) or Global Depositary Receipt (GDR) is just a receipt backed 1:1 (or at a fixed ratio) by ordinary Indian shares sitting with a custodian bank. Yet blue-chip Indian ADRs regularly trade **3% to 15% above**—and occasionally below—their exact INR-equivalent closing price on NSE.

That spread reflects real structural frictions: **RBI foreign-investment caps, limited two-way fungibility, settlement lags, and round-trip taxes**. Understanding why the spread persists keeps desks from mistaking overnight US ADR swings for guaranteed NSE opening prints.

## Limited Two-Way Fungibility: Why the Cap Never Fully Closes

In fully open markets (like UK or Canadian dual-listed stocks), arbitrageurs buy cheap local shares, instantly create ADRs, and short the expensive US line until the gap vanishes. India enforces **limited two-way fungibility** under the Depository Receipts Scheme and RBI FEMA rules.

An investor may **cancel** an ADR and receive domestic shares on NSE/BSE freely. However, **re-issuing** domestic shares back into ADRs is capped strictly by the **headroom pool** generated from past cancellations. Once that headroom reaches zero, no new ADRs can be minted—trapping US buying demand inside a finite supply pool and driving premiums higher.

```viz
type: line
title: "Illustrative ADR-to-NSE premium compression during arbitrage window (%)"
x: ["Day 1", "Day 2", "Day 3", "Day 4", "Day 5", "Day 6", "Day 7"]
series:
  - name: "Open Headroom"
    values: [8.0, 6.2, 4.1, 2.8, 1.9, 1.4, 1.2]
    color: "#c9a961"
  - name: "Zero Headroom"
    values: [8.0, 8.6, 9.4, 9.1, 9.8, 10.2, 10.5]
    color: "#3b6b8a"
    dashed: true
unit: "%"
decimals: 1
caption: "Illustrative ADR basis path: when re-issuance headroom is open, arbitrage compresses spreads toward transaction cost (~1.2%). When closed, premiums persist."
```

## Comparing Domestic Shares, ADRs, and GDRs

For institutional allocators and issuers considering cross-border capital raises, the choice between domestic NSE/BSE equity and depositary receipts involves distinct liquidity pools, regulatory filings, and FX exposures.

| Feature | Domestic Shares (NSE/BSE) | ADR (NYSE / Nasdaq) | GDR (Luxembourg / London) |
|---|---|---|---|
| Trading Currency | INR (₹) | USD ($) | USD ($) or EUR (€) |
| Settlement Cycle | T+1 | T+1 (US) | T+2 (Euroclear) |
| Regulator | SEBI | SEC + SEBI | Local exchange + SEBI |
| Primary Liquidity | Highest (DII + FPI + Retail) | Strong US institutional | Thin; mostly institutional |
| FX Exposure | INR native | Direct USD/INR translation | Direct FX translation |
| Fungibility | Base underlying asset | Limited two-way | Limited two-way |

## Round-Trip Arbitrage Cost Stack

Even when an ADR trades **+3% rich** to NSE, arbitrageurs cannot lock in free money. Converting an ADR into domestic NSE shares triggers **depository cancellation fees, INR/USD FX conversion spreads, Indian Securities Transaction Tax (STT), brokerage, and short-term capital gains tax** where treaty exemptions do not apply.

```viz
type: stacked
title: "Illustrative institutional round-trip ADR-to-NSE arbitrage friction (bps)"
series: ["Depository Fee", "FX Spread", "Brokerage & STT", "Slippage & Carry"]
rows:
  - label: "Large-cap liquid ADR"
    values: [18, 22, 25, 20]
  - label: "Mid-tier / thinner ADR"
    values: [30, 35, 32, 48]
  - label: "Zero-headroom stress"
    values: [45, 50, 35, 95]
unit: " bps"
label_width: 175
caption: "Illustrative all-in friction band (85 bps to 225 bps) before local capital-gains taxes, explaining why small premiums rarely close completely."
```

::: example Illustrative ADR Parity Formula
Suppose an Indian bank ADR represents **3 domestic NSE shares**. If the NSE price is **₹1,600**, USD/INR is **₹84.00**, and the ADR quotes at **$60.00**, the implied INR parity per domestic share is: `($60.00 × ₹84.00) ÷ 3 = ₹1,680`. The ADR trades at a **+5.0% premium** (`₹80 / ₹1,600`). Subtracting ~1.2% round-trip conversion friction leaves ~3.8% gross spread—attractive only if shorting liquidity and cancellation turnaround times align without adverse intraday FX moves.
:::

## Reading Overnight ADR Signals Without Getting Whipsawed

Retail traders frequently check US-listed Indian ADRs at 7:00 AM IST to predict how NSE will open during the regular pre-open session (or alongside new listings tracked in our [IPO call auction guide](/blog/ipo-listing-day-price-discovery-call-auction/)). Three disciplined filters prevent misreads:

1. **Adjust for the trailing average premium:** If a bank's ADR normally sits at +6% premium due to MSCI/FPI constraints, a +6% overnight spread means *flat*—not +6% bullish! Watch the **delta** in the premium day-over-day.
2. **Respect domestic liquidity absorption:** Domestic mutual fund SIP inflows regularly counter sharp US-session ADR drops within the first 30 minutes of NSE trading, particularly when US moves stem from index-ETF outflows rather than company fundamentals.
3. **Compare secondary exit channels:** For large institutional stake sales exceeding daily ADR volume, promoters and PE funds bypass the ADR window and execute through the domestic [exchange-window OFS mechanism](/blog/offer-for-sale-exchange-window-ofs-mechanism/).

## Tax, Dividend Withholding & Voting Mechanics

Cross-border equity arbitrageurs also model **dividend withholding taxes and corporate-action lags**. Cash dividends declared by an Indian company suffer Indian withholding tax (TDS) before the custodian bank converts INR proceeds into USD and deducts a nominal pass-through fee (often $0.01–$0.03 per ADR). Around ex-dividend dates, temporary basis widening is common as institutions adjust for differential tax-treaty rates across US, Mauritius, Singapore, and domestic funds.

Similarly, Indian **bonus issues, stock splits, and rights issues** require extra compliance steps for US ADR holders because securities distributed to US retail investors must satisfy SEC registration exemptions. In several historic rights issues, ADR holders received cash proceeds from the sale of unexercised rights instead of discounted shares—creating brief structural distortions between ADR parity and NSE equity.

### Why Modern Indian Listings Rarely Issue ADRs/GDRs

Two decades ago, Indian IT and banking giants tapped NYSE and Luxembourg GDRs to access deep USD pools that domestic markets lacked. Today, India's domestic capital market—anchored by ₹25,000+ crore monthly mutual fund SIPs, deep FPI participation, and streamlined QIP/IPO rules—largely eliminates the need for offshore depositary listings. As a result, India's ADR pool is **gradually shrinking** rather than expanding, keeping scarcity premiums alive whenever global index weights rise. For corporate issuers weighing cross-border capital against domestic books, reviewing how domestic prospectuses disclose foreign-ownership headroom inside our [DRHP reading checklist](/blog/how-to-read-drhp-sebi-prospectus-checklist/) remains the cleaner starting point—especially when evaluating whether global liquidity genuinely offsets recurring custody, SEC reporting, and legal overhead.
