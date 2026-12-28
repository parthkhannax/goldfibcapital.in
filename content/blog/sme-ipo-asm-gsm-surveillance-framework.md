---
slug: sme-ipo-asm-gsm-surveillance-framework
title: "SME IPO Surveillance in India: ASM, GSM & ESM Stages, Margins & Circuit Traps"
seo_title: "ASM, GSM & ESM Surveillance for SME IPOs in India (SEBI)"
short: "ASM, GSM & ESM surveillance rules"
description: "How NSE/BSE surveillance—ASM, GSM, and ESM—restricts volatile SME IPOs with 100% margins, 2%–5% circuit bands, periodic call auctions, and ASD deposits."
cluster: ipo
level: intermediate
order: 56
date: '2026-12-23'
keywords: [SME IPO ASM GSM ESM framework, SEBI surveillance framework India, Enhanced Surveillance Measure ESM Stage 1 2, Additional Surveillance Measure ASM, Graded Surveillance Measure GSM, SME IPO circuit limit 2 percent]
answer: "NSE and BSE deploy three escalating surveillance frameworks—Additional Surveillance Measure (ASM), Graded Surveillance Measure (GSM), and Enhanced Surveillance Measure (ESM)—to curb excessive volatility and operator manipulation in micro-caps and newly listed SME IPOs. Escalation imposes 100% upfront cash margins, Trade-to-Trade settlement, 2% price bands, periodic call auctions, and Additional Surveillance Deposits (ASD)."
takeaways:
  - "ESM specifically targets smaller companies (market cap <₹500 cr); Stage I enforces T2T + 100% margin, while Stage II restricts trading to periodic call auctions with 2% bands."
  - "GSM stages track abnormal price spikes decoupled from financial health; GSM Stage IV triggers once-a-week trading plus a 100% buyer-funded Additional Surveillance Deposit (ASD)."
  - "Being placed in ASM, GSM, or ESM is a market-microstructure warning—not an accusation of fraud—but severely compresses institutional and retail exit liquidity."
  - "Pairing single-share trading from SEBI's December 2026 SME overhaul with ESM screening is essential before entering any high-beta post-listing rally."
faq:
  - q: "What is the difference between ASM, GSM, and ESM?"
    a: "ASM (Additional Surveillance Measure) flags price/volume volatility and client concentration across all market caps. GSM (Graded Surveillance Measure) flags price rises disproportionate to underlying fundamentals (earnings, book value). ESM (Enhanced Surveillance Measure) specifically monitors micro-cap stocks under ₹500 crore market cap using high-low price variation and close-to-close return triggers."
  - q: "Can I trade intraday in a stock placed under ESM Stage I or Stage II?"
    a: "No. Both ESM stages shift the stock into Trade-to-Trade (T2T) settlement requiring 100% delivery and 100% upfront cash margin. Intraday squaring off is completely disallowed."
  - q: "What is the Additional Surveillance Deposit (ASD) in GSM Stage II–IV?"
    a: "In higher GSM stages, buyers must deposit an extra cash buffer (50% to 100% of trade value) with the exchange via their broker. The ASD is interest-free and remains locked until the stock exits GSM or completes the specified review period."
  - q: "How often do exchanges review stocks for exit from ASM, GSM, or ESM?"
    a: "Short-Term ASM and ESM stages are typically reviewed weekly or monthly against objective trailing volatility parameters. Long-Term ASM and higher GSM stages require sustained cooling-off periods—often 60 to 90 trading days—before step-down reviews."
cta:
  heading: "Need objective liquidity and surveillance risk checks on SME & small-cap holdings?"
  body: "Goldfib scores post-listing SME float quality, promoter pledge risks, and ESM/ASM trigger proximity before you deploy capital."
  subject: "SME surveillance & liquidity audit"
sources:
  - title: "NSE — Surveillance Actions (ASM, GSM & ESM Frameworks)"
    url: "https://www.nseindia.com/regulations/exchange-market-surveillance-actions"
  - title: "BSE — Enhanced Surveillance Measure (ESM) Operational Guidelines"
    url: "https://www.bseindia.com/markets/MarketInfo/NoticesCirculars.aspx"
  - title: "SEBI 216th Board Meeting Decisions — December 22, 2026 (SME Overhaul)"
    url: "https://www.sebi.gov.in/sebi_data/meetingfiles/dec-2026/1766415277158.pdf"
---

Many newly listed SME IPOs surge 150%–400% inside their first quarter on thin free floats—only to freeze in consecutive lower circuits when exchange surveillance kicks in. Before sizing any SME or micro-cap position, you must understand **ASM, GSM, and ESM**: the three automated traffic lights NSE and BSE use to cool speculative overheating.

Even after SEBI's landmark [December 2026 SME IPO overhaul](/blog/sebi-sme-ipo-rules-december-2026-overhaul/) cut secondary trading lots to a single share, objective surveillance parameters continue to govern margins, settlement modes, and circuit bands.

## Mapping the Three Surveillance Architectures

Exchanges update ASM, GSM, and ESM lists automatically using trailing market-price variation, close-to-close returns, P/E divergence, and unique-client concentration. Stocks can move up a stage within days if vertical rallies persist.

```viz
type: tree
title: "India's three-tier exchange surveillance framework for SME & micro-cap stocks"
node_width: 175
col_gap: 36
root:
  label: "SEBI / Exchange Surveillance"
  children:
    - label: "ASM (Volatility & Volume)"
      children:
        - label: "Short-Term (ST-ASM): 5–15 days, 50–100% margin"
        - label: "Long-Term (LT-ASM): Stages I–IV, 5% band & T2T"
    - label: "GSM (Fundamental Disconnect)"
      children:
        - label: "Stages 0–I: Alert & T2T + 100% margin"
        - label: "Stages II–IV: 50–100% ASD & weekly call auction"
          hl: true
    - label: "ESM (Micro-Cap <₹500 cr)"
      children:
        - label: "Stage I: T2T + 5% band + 100% margin"
        - label: "Stage II: 2% band + periodic call auction"
          hl: true
caption: "Consolidated hierarchy of NSE and BSE automated surveillance measures applicable to listed Indian equities."
```

## Comparing Circuit Bands, Margins & Trading Access

The steepest liquidity shock occurs when a stock jumps from **normal rolling settlement (or 5% T2T)** into **ESM Stage II or GSM Stage III/IV**. Because buyers suddenly face 100% cash lock-ups (and interest-free ASD deposits in GSM), marginal demand dries up overnight—often leaving sellers trapped across dozens of sessions.

```viz
type: columns
title: "Effective upfront cash burden across surveillance tiers (% of trade value)"
data:
  - ["Normal EQ", 20]
  - ["ST-ASM I", 50]
  - ["LT-ASM IV", 100]
  - ["ESM Stage II", 100]
  - ["GSM Stage IV*", 200]
highlight: ["ESM Stage II", "GSM Stage IV*"]
unit: "%"
caption: "Illustrative upfront capital requirement per buy order (*GSM Stage IV combines 100% trade margin with up to 100% buyer ASD)."
```

| Framework & Stage | Target Scrip Profile | Settlement & Frequency | Price Band | Extra Buyer Deposit |
|---|---|---|---|---|
| **ST-ASM (I–II)** | Sudden price/volume surge | Rolling (T+1) | Normal / 5% | 50%–100% margin |
| **LT-ASM (I–IV)** | Sustained volatility + client concentration | T2T (Stage II–IV) | 5% | 100% margin |
| **ESM Stage I** | Market cap **<₹500 cr**; high-low spike | T2T (daily) | 5% | 100% margin |
| **ESM Stage II** | Persistent micro-cap volatility | **T2T periodic call auction** | **2%** | 100% margin |
| **GSM Stage I–II** | Weak fundamentals vs price run | T2T (daily) | 5% | 50% ASD (Stage II) |
| **GSM Stage III–IV** | Extreme fundamental disconnect | **Once a week** (Mon) | 5% | **100% ASD** |

## Why High-Beta SME Listings Trigger ESM So Quickly

The **Enhanced Surveillance Measure (ESM)** uses two straightforward metrics over rolling 3-month, 6-month, and 12-month lookbacks: **high-low price variation** and **close-to-close return**. Because many SME IPOs open near the **90% pre-open cap** described in our [IPO listing day call auction guide](/blog/ipo-listing-day-price-discovery-call-auction/) and rally 3–4 consecutive upper circuits afterward, they routinely cross ESM Stage I thresholds within weeks of debut.

Once placed in **ESM Stage II**, the stock shifts from continuous matching to **periodic call auctions** (all days of the week) inside a razor-thin **2% price band**. Any institutional or HNI desk trying to exit a ₹2 crore position may spend weeks trying to unwind without exhausting daily matched volume.

::: warn Pre-Existing Liquidity Trap Around Lock-In Unlocks
When a stock sits under LT-ASM or ESM just as its **6-month non-promoter pre-issue lock-in** expires (aligned under the Dec 2026 SME rules), sudden share supply meets a throttled 2%–5% buyer-constrained order book. Always overlay surveillance flags onto the supply calendar from our [anchor and pre-IPO lock-in guide](/blog/anchor-investor-lock-in-period-india-trading-impact/).
:::

## Pre-Trade Checklist Before Buying Surging Micro-Caps

1. **Check the live NSE/BSE surveillance badge** (`ST-ASM`, `LT-ASM`, `ESM-I`, `ESM-II`, `GSM-0` to `GSM-IV`) directly on the exchange quote page—not merely a delayed broker pop-up.
2. **Calculate trailing 3-month high-low ratio:** If a sub-₹500 crore stock has already doubled inside 60 trading sessions without earnings backing, it sits dangerously close to automated ESM entry.
3. **Size positions for 100% delivery exits:** Never rely on intraday stops or margin leverage in SME listings; assume you may need to hold through T2T restrictions or once-weekly call auctions during drawdowns.
4. **Verify client concentration and free float:** Stocks where the top 10–25 unique PANs account for over 50% of daily turnover routinely trigger Long-Term ASM flags—even if headline quarterly revenue looks healthy.

::: example Illustrative Exit Friction Inside ESM Stage II
Suppose an investor buys **₹10 lakh** of an SME stock shortly after listing, and the scrip rallies 120% in two months before entering **ESM Stage II**. Sentiment turns negative and daily matched volume shrinks from ₹3 crore to **₹4 lakh** inside periodic call auctions under a **2% circuit band**. Even if the investor places a market sell order at the 2% lower circuit every session, unwinding a ₹22 lakh position could take weeks—assuming enough buyers appear willing to post 100% upfront cash margin.
:::

## How Surveillance Exit Reviews Actually Work

Exiting ASM, GSM, or ESM is strictly formulaic—promoters cannot lobby exchanges for discretionary removal. For **Short-Term ASM** and **ESM**, exchanges check objective rolling criteria weekly or monthly (such as whether high-low variation and close-to-close return dropped back below trigger bands). **Long-Term ASM** and **GSM** require multi-month cooling-off windows alongside clean exchange filings, active promoter compliance, and absence of regulatory penalties.

Many fundamentally solid small-caps recover quickly once they exit ST-ASM and normal 20% rolling liquidity returns. By contrast, stocks trapped in **GSM Stage III or IV** often remain illiquid for years until underlying earnings genuinely catch up to market valuation. Remember to check quarterly NSE/BSE circular archives for objective step-down dates—and never treat an exchange surveillance notice as an automatic buy-the-dip catalyst without verifying cash flows, promoter pledges, and receivables turnover independent review. Always confirm whether any surveillance step-down circular precedes scheduled board results, lock-in expiries, or preferential warrant conversions so liquidity shocks do not overlap.
