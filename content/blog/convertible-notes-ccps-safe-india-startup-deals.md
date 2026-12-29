---
slug: convertible-notes-ccps-safe-india-startup-deals
title: "CCPS vs Convertible Notes vs iSAFE in India: FEMA & Companies Act Rules"
seo_title: "CCPS vs Convertible Notes vs iSAFE in India | Goldfib"
short: "CCPS vs Notes vs iSAFE India"
description: "Regulatory and commercial comparison of CCPS, DPIIT Convertible Notes, and iSAFEs in India—covering FEMA, Companies Act, ₹25L floor, and valuation caps."
cluster: deal-playbooks
level: intermediate
order: 17
date: '2026-12-23'
keywords:
  - "ccps vs convertible note vs isafe india"
  - "convertible note dpiit 25 lakh"
  - "isafe india companies act legal"
  - "fema convertible note rules india"
  - "startup bridge round instrument india"
  - "valuation cap discount conversion math"
answer: "Indian startups raise capital primarily through three instruments: Compulsorily Convertible Preference Shares (CCPS) for priced rounds, DPIIT-linked Convertible Notes for fast bridge funding (minimum ₹25 lakh per tranche, 10-year max), and iSAFEs—which are contractual adaptations structured legally as CCPS under Indian company law. Every option must satisfy Companies Act 2013 and FEMA NDI Rules 2019."
takeaways:
  - "CCPS remains the institutional gold standard in India from Seed to Series C because it embeds liquidation preference and anti-dilution cleanly."
  - "Convertible Notes are permitted only for DPIIT-recognised startups, require ≥₹25 lakh single-tranche cheques, and convert/repay within 10 years."
  - "Because Indian law has no statutory US-style 'SAFE' security, iSAFEs are legally issued as low-dividend CCPS—triggering PAS-3 and FC-GPR filings."
  - "Always model stacked valuation caps and discounts before taking multiple bridge notes; founders often underestimate cumulative dilution at Series A."
faq:
  - q: "Why do Indian VCs prefer CCPS over plain equity shares?"
    a: "Under Indian company law, equity shares generally carry uniform voting and liquidation rights. Compulsorily Convertible Preference Shares (CCPS) allow investors to embed preferential exit waterfalls, anti-dilution conversion ratios, and milestone-linked repricing legally while counting as compliant equity under FEMA."
  - q: "Who can issue a Convertible Note in India?"
    a: "Only a DPIIT-recognised 'startup' private limited company (within 10 years of incorporation and below prescribed turnover thresholds). Each tranche must be at least ₹25 lakh from a single investor, and foreign investors from land-bordering nations require prior government approval under Press Note 3."
  - q: "Is an iSAFE legally identical to a US Y Combinator SAFE?"
    a: "No. Pure US SAFEs are contractual warrants/rights to future equity without immediate shareholding. Because Indian Companies Act and FEMA rules restrict open-ended unpriced equity promises, an India SAFE ('iSAFE') is issued as Compulsorily Convertible Preference Shares (CCPS) with conversion formula linked to the next priced round."
  - q: "What happens if a DPIIT Convertible Note fails to hit a priced round before maturity?"
    a: "Unlike CCPS (which must convert into equity), a Convertible Note may either convert into equity shares at a predetermined formula/FMV OR be repaid in cash at the holder's option within the 10-year statutory maturity window—creating potential balance-sheet debt pressure."
cta:
  heading: "Choosing between CCPS, a Convertible Note, or an iSAFE bridge?"
  body: "Goldfib Capital models conversion math, stacked bridge dilution, and FEMA/MCA compliance steps for Indian founders and angel syndicates."
  subject: "Bridge instrument structuring enquiry"
sources:
  - title: "Ministry of Corporate Affairs — Companies (Acceptance of Deposits) Rules (Convertible Notes)"
    url: "https://www.mca.gov.in"
  - title: "Reserve Bank of India — FEMA (Non-Debt Instruments) Rules, 2019 (Schedule I & VIII)"
    url: "https://www.rbi.org.in"
  - title: "Trilegal — Startup Financing Instruments in India (CCPS, Notes & iSAFE)"
    url: "https://trilegal.com"
---

*Educational overview only — not legal, tax, or investment advice. All caps, discounts, and conversion scenarios are illustrative.*

When raising early capital or a 6-month bridge in India, founders quickly hit a three-way menu: **Compulsorily Convertible Preference Shares (CCPS)**, **DPIIT Convertible Notes**, or **iSAFEs (India SAFEs)**. Copying a Silicon Valley Y Combinator SAFE directly into an Indian entity breaks domestic corporate and foreign-exchange law—so knowing exact statutory differences keeps angel syndicates legal and cap tables clean.

## Side-by-Side Comparison Matrix for Indian Deals

Choosing the right early-stage or bridge financing security in India requires balancing closing speed and upfront advisory fees against statutory eligibility, governance rights, and FEMA certainty. Comparing CCPS, DPIIT Convertible Notes, and iSAFEs across eight structural dimensions clarifies which vehicle fits each fundraising situation cleanly.

| Feature | CCPS (Priced Round) | Convertible Note (DPIIT) | iSAFE (CCPS-Wrapped) |
| --- | --- | --- | --- |
| Legal Classification | Preference Share (Sec 55) | Debt-to-Equity Instrument | CCPS (Sec 55 / contractual terms) |
| Eligibility | Any Indian private company | **DPIIT Startup only** | Any Indian private company |
| Min Cheque Size | No statutory minimum | **₹25 lakh / single tranche** | No statutory minimum |
| Max Maturity / Conversion | 20 years (typ. at IPO/trigger) | **10 years** (amended from 5) | Typically 3–5 yrs / priced round |
| Cash Repayment Option? | **No** (compulsorily converts) | Yes (at maturity/option) | **No** (compulsorily converts) |
| Foreign Investor Filing | **Form FC-GPR** (30 days) | **Form CN** (30 days) | **Form FC-GPR** (30 days) |
| Upfront Valuation Report | Required (Rule/FEMA/Sec 62) | **Not required upfront** (at conversion) | Required (Sec 62 / FEMA floor) |
| Liquidation Pref. / Board | Full institutional rights | Rare (mostly passive) | Usually 1x non-part., no board |

```viz
type: radar
title: "Illustrative instrument profile comparison (1–10 score; higher = stronger)"
max: 10
axes:
  - "Closing Speed"
  - "Investor Protections"
  - "FEMA Clarity"
  - "Low Legal Cost"
  - "No Debt Risk"
series:
  - name: "CCPS"
    values: [4, 10, 9, 3, 10]
  - name: "Convertible Note"
    values: [9, 4, 8, 9, 5]
  - name: "iSAFE"
    values: [8, 6, 7, 8, 10]
caption: "Illustrative trade-offs. CCPS maximizes investor protection and FEMA clarity; Convertible Notes maximize closing speed for ₹25L+ DPIIT cheques."
```

## Worked Conversion Math: Cap vs Discount Shock

Quick unpriced bridges feel painless until conversion day arrives at Series A, when valuation caps and discount rates quietly multiply dilution. Because convertible agreements always apply the lower (most investor-favourable) conversion price, stacking several low-cap notes can transfer double-digit founder equity unexpectedly before institutional money even enters.

Consider **SolarGrid India** (illustrative), which raises a **₹5.0 Cr Convertible Note** carrying a **₹40 Cr Valuation Cap** and a **20% Discount** (no interest for simplicity). Twelve months later, it closes a priced **Series A at ₹100 Cr pre-money** (10,00,000 existing shares → **₹1,000/share** Series A price):
- **Price via 20% Discount**: `₹1,000 × 0.80` = **₹800/share**
- **Price via ₹40 Cr Cap**: `₹40 Cr ÷ 10,00,000 shares` = **₹400/share**

The note converts at the **lower price (₹400/share)**—issuing **1,25,000 shares** (**11.1% pre-Series A ownership**) rather than **62,500 shares** at the discount rate! Founders who casually sign *three* separate ₹3–5 Cr notes with low caps frequently discover 22%–28% of the company vanished before Series A even prices.

```viz
type: bars
title: "Illustrative effective entry price per share on ₹100 Cr Series A (₹/sh)"
prefix: "₹"
unit: ""
label_width: 235
highlight:
  - "₹40 Cr Cap (Applied)"
data:
  - ["Series A Priced Round", 1000, "Baseline"]
  - ["20% Discount Price", 800, "20% off"]
  - ["₹60 Cr Cap Scenario", 600, "40% off"]
  - ["₹40 Cr Cap (Applied)", 400, "60% off"]
caption: "Illustrative note conversion prices against a ₹1,000/share Series A. The investor always receives the lowest applicable price."
```

## Three Compliance Rules You Cannot Skip

Even on a fast angel bridge round, cutting corners on Indian statutory filings creates severe compounding penalties and future diligence blocks during Series A. Companies issuing CCPS, DPIIT Convertible Notes, or iSAFEs must complete three mandatory compliance checks before remitting funds or dispatching allotment letters.

1. **Press Note 3 (PN3) Screening**: Any investor (or beneficial owner) from a country sharing a land border with India requires **prior Government approval** before issuing CCPS, iSAFEs, or Convertible Notes—regardless of cheque size!
2. **Pre-Money vs Post-Money Cap Ambiguity**: State explicitly whether the Valuation Cap is *pre-money* or *post-money*. Under a post-money cap (common in modern SAFEs), *every additional stacked bridge note dilutes founders solely*, not earlier bridge holders.
3. **Rule 9B Demat Requirement**: Non-small Indian private companies issuing new CCPS or Convertible Notes must hold securities in **dematerialised form**—budget 2–3 extra weeks for ISIN onboarding if doing your first round.

::: warn Avoiding "liquidation preference overhang" on capped notes
Watch for a subtle windfall: if a note bought at a ₹40 Cr cap converts inside a ₹100 Cr Series A into **₹1,000/share Series A CCPS** carrying a *1x Series A liquidation preference*, the note investor receives **2.5x paper preference** (`₹12.5 Cr preference` on a `₹5 Cr cheque`)! Standard practice fixes this by issuing **shadow preferred shares** giving note holders 1x preference strictly equal to their actual cash paid (₹5 Cr).
:::

## Decision Framework: Picking the Right Round Instrument

Matching your financing vehicle cleanly to investor profile, cheque size, and closing deadline saves tens of lakhs in redundant legal drafting and avoids regulatory surprises. Use these three practical benchmarks before instructing counsel to prepare subscription drafts or RBI FIRMS filings for your upcoming bridge or priced round.

- **Use CCPS** whenever an institutional lead fund invests ₹10+ Cr, expects board representation, reserved matters, or anti-dilution protection, and can tolerate a 6–8 week closing cycle.
- **Use a DPIIT Convertible Note** for rapid angel/insider bridges above **₹25 lakh per investor** where you want zero upfront valuation-report friction—just verify **Form CN** reporting within 30 days for non-residents and track the 10-year maturity clock.
- **Use an iSAFE (CCPS-wrapped)** for rolling angel syndicates accepting smaller cheques (<₹25 lakh) or where founders want clean non-debt equity treatment without negotiating full Series A governance terms early.

### Quick Statutory Filing Check Across All Three Vehicles

1. **Board & Shareholder Approvals**: Pass special resolutions under Sections 42/55/62 of the Companies Act 2013 and file **Form MGT-14** prior to dispatching offer letters.
2. **Allotment & Register Updates**: Maintain segregated share-application bank accounts, allot within 60 days, and submit **Form PAS-3** within 15 days of allotment.
3. **Foreign Exchange Reporting**: File **Form FC-GPR** (CCPS/iSAFE) or **Form CN** (DPIIT Convertible Note) via the RBI FIRMS portal within 30 days of issue.

Model stacked bridges accurately inside our [Seed-to-Series C cap table guide](/blog/cap-table-modelling-seed-to-series-c-india/) and review full pricing mechanics inside the [PE & VC deal execution playbook](/blog/private-equity-vc-deal-playbook-india/).
