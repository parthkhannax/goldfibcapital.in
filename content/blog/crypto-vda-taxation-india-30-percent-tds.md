---
slug: crypto-vda-taxation-india-30-percent-tds
title: "Crypto and VDA Taxation in India: 30% Tax, 1% TDS & Loss Rules"
seo_title: "Crypto Tax India 2026: 30% VDA Tax & 1% TDS Guide"
short: "Crypto tax India: 30% rate & 1% TDS"
description: "How India taxes crypto and Virtual Digital Assets under Sections 194 and 393 of the Income-tax Act, 2025: 30% flat tax, 1% TDS, zero loss set-off, and worked math."
cluster: investor-tax
level: beginner
order: 38
date: '2026-12-23'
keywords:
  - crypto taxation India 2026
  - VDA 30 percent tax section 194
  - 1 percent TDS crypto section 393
  - section 115BBH 194S new section number
  - crypto loss set off rules India
  - crypto gift taxation India VDA
answer: "Profits from transferring crypto and other Virtual Digital Assets (VDAs) in India are taxed at a flat 30% plus surcharge and 4% cess under Section 194 of the Income-tax Act, 2025 (old Section 115BBH), with only acquisition cost deductible. Losses cannot be offset or carried forward. Qualifying transfers also face 1% TDS under Section 393(1) (old Section 194S)."
takeaways:
  - "Every crypto-to-crypto swap, sale to INR, or spending event counts as a taxable transfer—not just withdrawing rupees to your bank account."
  - "No expense deductions (exchange fees, gas fees, electricity, or GST) are permitted; only the direct cost of acquiring the VDA is deductible."
  - "Losses from one coin (e.g., ETH) cannot offset gains in another coin (e.g., BTC) in the same tax year—turning an economically flat year into a large tax bill."
  - "Offshore exchange holdings must be checked carefully for Schedule FA foreign-asset disclosure obligations once thresholds and residency tests apply."
faq:
  - q: "What replaced Sections 115BBH and 194S under the Income-tax Act, 2025?"
    a: "Under the Income-tax Act, 2025 (effective 1 April 2026), the 30% flat VDA tax regime moved from Section 115BBH to Section 194 (Table Sl. No. 4), the 1% TDS mandate moved from Section 194S to Section 393(1) (Table Sl. No. 8(vi)), and the statutory VDA definition moved from Section 2(47A) to Section 2(111)."
  - q: "Can I deduct trading commissions or blockchain gas fees against my crypto profit?"
    a: "No. Statutory rules strictly bar deductions for any expenditure or allowance other than the direct cost of acquisition. Exchange brokerage fees, withdrawal fees, GST, internet bills, and mining hardware depreciation cannot reduce taxable VDA gain."
  - q: "Does swapping Bitcoin for Ethereum trigger tax and 1% TDS in India?"
    a: "Yes. A crypto-to-crypto swap is legally treated as two transfers: disposing of the first asset for fair market value (taxable at 30% on any gain) and acquiring the second asset. Exchanges typically deduct 1% TDS on qualifying swap legs, and buyers on P2P desks must handle withholding compliance themselves."
  - q: "Are crypto losses allowed to be carried forward like stock losses?"
    a: "No. Unlike listed equities under Section 111 (old Section 74), VDA losses cannot be set off against profits from other VDAs, capital gains, salary, or business income, and they cannot be carried forward to future tax years—they expire permanently."
cta:
  heading: "Need trade-by-trade VDA reconciliation across domestic and global wallets?"
  body: "Goldfib builds FIFO lot ledgers, 1% TDS Form 26AS matches, and foreign-wallet Schedule FA inventories ready for your chartered accountant. This guide is educational and not tax advice."
  subject: "Crypto VDA tax reconciliation"
sources:
  - title: "Income Tax Department — Virtual Digital Assets Taxation"
    url: "https://incometaxindia.gov.in"
  - title: "Press Information Bureau — Clarification on VDA Tax & TDS"
    url: "https://pib.gov.in"
  - title: "Income Tax Department — TDS Portal & Schedule VDA Reporting"
    url: "https://incometaxindia.gov.in"
---

India maintains one of the strictest cryptocurrency tax regimes in the world. Because the **Income-tax Act, 2025** carried forward the punitive Virtual Digital Asset (VDA) rules verbatim from the 1961 Act, active traders often discover a painful paradox: you can break even—or lose money across your overall portfolio—and still owe lakhs in tax on winning trades alone.

## Statutory VDA rules under the Income-tax Act, 2025

A Virtual Digital Asset (defined under **Section 2(111)**, replacing Section 2(47A)) encompasses cryptocurrencies, utility tokens, stablecoins, and non-fungible tokens (NFTs) notified by the government. The core tax mechanics sit inside two consolidated tables effective 1 April 2026.

| Rule / Compliance Item | 2025 Act Section | Legacy 1961 Act | Key Treatment |
|---|---|---|---|
| **VDA Definition** | Section 2(111) | Section 2(47A) | Crypto, NFTs, notified digital codes |
| **Flat Tax Rate on Transfer** | **Section 194** (Sl. No. 4) | Section 115BBH | **30%** flat (+ surcharge & 4% cess) |
| **Holding Period Concession** | None | None | Same 30% rate for 1 day or 10 years |
| **Deductible Expenses** | Acquisition cost only | Acquisition cost only | Zero deduction for fees, gas, GST, or mining power |
| **Loss Set-Off & Carry Forward** | **Prohibited** | Prohibited | Cannot offset other coins or carry forward |
| **1% TDS on Transfer** | **Section 393(1)** (Sl. No. 8(vi)) | Section 194S | 1% on consideration (₹10k / ₹50k annual cap*) |
| **Gift of VDA** | Section 92(2)(m) | Section 56(2)(x) | Exempt from relatives; taxable >₹50k from non-relatives |

*\*TDS applies above ₹10,000 per tax year generally, or ₹50,000 for "specified persons" (individuals/HUFs without business/professional audit turnover or with nil business income).*

```viz
type: waterfall
title: "Illustrative zero-net-profit trap: +₹5L BTC gain vs −₹5L altcoin loss"
steps:
  - ["BTC Realised Gain", 500000]
  - ["Altcoin Loss (Ignored)", 0]
  - ["30% Flat Tax (Sec 194)", -150000]
  - ["4% Cess", -6000]
  - ["=Net After Tax (vs ₹0 pre-tax)", 344000]
prefix: "₹"
caption: "Illustrative only (assuming zero surcharge). The ₹5L altcoin loss cannot offset the ₹5L BTC gain—leaving a ₹1.56L tax bill on ₹0 combined economic profit."
```

## Why frequent trading erodes capital via 1% TDS

Beyond the 30% income tax, **1% TDS** under Section 393(1) creates severe working-capital drag for high-frequency traders. On a ₹10 lakh trading account executing just one round-trip trade per week (buy + sell = ₹20 lakh turnover/week), 1% TDS removes roughly **₹10,000 on every sale leg**—draining investable principal into your Form 26AS / AIS tax credit bucket until you file your annual ITR for a refund.

```viz
type: bars
title: "Illustrative 1% TDS cash drag vs starting capital of ₹10 lakh"
data:
  - ["5 sell trades (₹50L volume)", 50000, "5% locked in TDS"]
  - ["15 sell trades (₹1.5 Cr volume)", 150000, "15% locked in TDS"]
  - ["30 sell trades (₹3 Cr volume)", 300000, "30% locked in TDS"]
  - ["50 sell trades (₹5 Cr volume)", 500000, "50% locked in TDS"]
prefix: "₹"
highlight: ["50 sell trades (₹5 Cr volume)"]
label_width: 225
caption: "Illustrative only, assuming constant ₹10L notional per sale. Excess TDS is refundable via ITR, but it freezes trading liquidity for 6–18 months."
```

## Worked example: Crypto-to-crypto swap, fees, and airdrops

Beginners frequently assume taxes begin only when INR hits an Indian bank account. That is false. Tax authorities treat crypto-to-crypto swaps (such as BTC to USDT or ETH to SOL), NFT mints/sales, and spending crypto for goods as taxable **transfers** calculated in INR using fair market value at the exact timestamp of execution.

::: example Illustrative swap & non-deductible fee math
Suppose a trader buys 1 ETH for **₹2,50,000** (plus ₹2,500 exchange fee). Six months later, they swap that 1 ETH for stablecoins worth **₹3,50,000** (paying ₹3,500 swap fee and ₹500 gas fee).
- Taxable sale consideration = **₹3,50,000** (fees ignored).
- Deductible cost of acquisition = **₹2,50,000** (purchase fee ignored).
- Net taxable VDA profit = **₹1,00,000**.
- Base tax (30%) = ₹30,000 + 4% cess (₹1,200) = **₹31,200** (plus surcharge if applicable).
- *Illustrative only; confirm whether exchange-level TDS credit matches your PAN inside AIS before paying self-assessment tax.*
:::

Airdrops, staking rewards, and referral tokens received for free are generally taxed as **Income from Other Sources** at slab rates upon receipt (if aggregate value exceeds ₹50,000 from non-relatives or depending on facts), establishing that fair market value as your cost basis for any future 30% disposal calculation.

## Reporting compliance: Schedule VDA, offshore exchanges, and penalties

Indian tax returns require trade-by-trade disclosure inside **Schedule VDA**, listing date of acquisition, date of transfer, head of income, cost, sale consideration, and resulting gain (never netting losing trades inside the row).

::: warn Offshore exchanges do not bypass Indian tax
Using overseas exchanges does not exempt Indian tax residents from 30% VDA tax or reporting rules. Global information-sharing frameworks (including OECD's Crypto-Asset Reporting Framework) and FIU-IND registration requirements give regulators expanding visibility. Check with your CA whether wallets held on foreign platforms trigger mandatory **Schedule FA** disclosure—see [Schedule FA foreign asset reporting](/blog/schedule-fa-foreign-assets-reporting-india/)—and note that under-reporting or misreporting attracts severe statutory penalties.
:::

Compare VDA rules against regular capital-markets loss rules in [tax-loss harvesting in India](/blog/tax-loss-harvesting-india-wash-sale-rules/) and [equity LTCG and STCG tax rules](/blog/equity-ltcg-stcg-tax-rules-india-2026/) before allocating portfolio risk capital. Because CBDT circulars, FIU compliance rules, and Finance Act amendments evolve frequently, always have a qualified chartered accountant validate your wallet exports, FIFO cost basis, and AIS TDS reconciliation prior to filing.
