---
slug: fintech-lending-nbfc-diligence-checklist
title: "Fintech Lending & NBFC Due Diligence Checklist India"
seo_title: "Fintech & NBFC Due Diligence Checklist India | Goldfib"
short: "Fintech & NBFC DD Checklist"
description: "Fintech lending & NBFC due diligence checklist in India: vintage delinquency curves, PAR 30/90+, FLDG caps, ALM mismatches, and RBI compliance."
cluster: deal-playbooks
level: advanced
order: 24
date: '2026-12-23'
keywords:
  - "nbfc due diligence checklist india"
  - "fintech lending vintage analysis"
  - "rbi digital lending guidelines fldg"
  - "par 30 par 90 asset quality"
  - "nbfc alm mismatch CRAR audit"
  - "credit underwriting model diligence"
answer: "Fintech lending and NBFC due diligence in India audits loan-book credit quality independently of headline AUM growth. Institutional buyers build vintage delinquency curves, reconcile PAR 30/90+ and write-offs, verify RBI Digital Lending and FLDG 5% caps, stress-test Asset-Liability Management (ALM) liquidity buckets, and check CRAR capital adequacy alongside co-lending bank dependency."
takeaways:
  - "Never judge loan quality on static GNPA%; fast-growing AUM masks bad underwriting via denominator dilution—always build static-pool vintage curves."
  - "Add back trailing 12-month technical write-offs and restructured loans to reported PAR 90+ to measure true lifetime credit cost."
  - "Audit RBI Digital Lending compliance: Key Fact Statements (KFS), direct bank-to-borrower fund flows, LSP agreements, and 5% FLDG guarantee caps."
  - "Stress-test 1-to-3-month ALM buckets and co-lending/securitisation lines to ensure the lender survives sudden wholesale funding freezes."
faq:
  - q: "Why do static-pool vintage curves outperform reported GNPA ratios?"
    a: "When an NBFC doubles its loan book annually, new unseasoned disbursements inflate the denominator and make static GNPA look artificially low. Static-pool vintage curves track each monthly origination cohort from Month-on-Book (MOB) 1 onward, immediately revealing deteriorating underwriting."
  - q: "What is the RBI cap on First Loss Default Guarantee (FLDG) in digital lending?"
    a: "Under RBI's Default Loss Guarantee framework (June 2023), explicit default guarantees provided by Lending Service Providers (LSPs) or fintech partners are capped at 5% of the underlying loan portfolio, backed by approved forms such as cash deposits, FDs, or bank guarantees."
  - q: "What is evergreening and how do diligence analysts spot it?"
    a: "Evergreening occurs when a lender issues a fresh loan or top-up to repay an overdue borrower's existing EMI—artificially resetting DPD to zero. Analysts detect it by matching disbursement timestamps against exact closure dates of delinquent accounts for the same PAN or mobile ID."
  - q: "How should buyers value an NBFC compared to a capital-light fintech LSP?"
    a: "Balance-sheet NBFCs are valued on Price-to-Adjusted-Book (P/B) reflecting ROE, credit cost, and leverage. Pure LSPs or origination platforms without balance-sheet risk are valued on EV/Net Revenue or EV/EBITDA after verifying sustainable take-rates and FLDG exposures."
cta:
  heading: "Evaluating an Indian NBFC, credit fintech, or structured debt platform?"
  body: "Goldfib Capital performs loan-tape vintage analytics, ALM stress-testing, and RBI regulatory diligence for private equity and private credit investors."
  subject: "NBFC / fintech DD enquiry"
sources:
  - title: "Reserve Bank of India — Digital Lending & Default Loss Guarantee Guidelines"
    url: "https://www.rbi.org.in"
  - title: "Ministry of Corporate Affairs — NBFC Statutory Filings & Ind AS 109"
    url: "https://www.mca.gov.in"
  - title: "Cyril Amarchand Mangaldas — Indian NBFC & Fintech M&A Diligence"
    url: "https://corporate.cyrilamarchandblogs.com"
---

*Educational overview only — not legal, tax, or investment advice. All vintage curves, loan-tape metrics, and funding splits are illustrative.*

In Indian credit businesses, **accounting profits are an opinion until the loan cohort matures**. A fast-scaling NBFC or digital lender can report rising EBITDA and low static GNPA simply by growing disbursements faster than defaults season. Institutional **fintech and NBFC due diligence** replaces summary presentations with raw, borrower-level **loan-tape forensics** and strict RBI regulatory verification.

## Static-Pool Vintage Delinquency Analysis

The single most revealing diagnostic in lending diligence is the **static-pool vintage curve**—tracking cumulative 90+ Days Past Due (DPD) plus write-offs for each origination quarter by Month-on-Book (MOB). Compare how an illustrative unsecured SME lender's **Q4FY25 cohort** drifted sharply above earlier vintages after loosening bureau cut-offs to chase growth:

```viz
type: line
title: "Illustrative static-pool cumulative 90+ DPD + write-offs (% of disbursed)"
unit: "%"
x: ["MOB 1", "MOB 3", "MOB 6", "MOB 9", "MOB 12", "MOB 15", "MOB 18"]
series:
  - name: "Q1FY25"
    values: [0.2, 0.8, 1.9, 2.8, 3.4, 3.8, 4.0]
  - name: "Q3FY25"
    values: [0.3, 1.1, 2.5, 3.7, 4.6, 5.1, 5.5]
  - name: "Q4FY25 (proj)"
    values: [0.5, 1.8, 4.1, 6.2, 7.8, 8.6, 9.1]
    dashed: true
caption: "Illustrative borrower-level loan tape analysis. Deteriorating Q4FY25 curves signal relaxed underwriting and require higher ECL credit-cost reserves."
```

Never accept aggregate portfolio PAR tables alone. Pull **raw loan-level tapes** covering PAN-hashed borrower ID, sanction amount, tenure, APR, bureau score, geography, product, bounce history, and exact repayment dates to independently test **roll-forward rates** (Current → 30 → 60 → 90+) and **evergreening/top-up masking**.

## Core NBFC & Digital Lending Diligence Matrix

Institutional buyers evaluate five structural pillars spanning credit loss buffers, balance-sheet liquidity, funding concentration, technology controls, and statutory RBI compliance. Review each pillar before fixing your Price-to-Adjusted-Book (P/B) multiple:

| Diligence Pillar | Key Evidence Audited | Institutional Bar | Walk-Away / Re-Price Trigger |
| --- | --- | --- | --- |
| **Asset Quality** | Loan tape, ECL/Ind AS 109 model | Stable MOB-12 loss <4% (unsecured) | Spiking early bounces / evergreening |
| **Capital & Leverage** | CRAR, Tier-1 ratio, D/E ratio | CRAR >20% (growth NBFC) | Undercapitalised after ECL true-up |
| **ALM & Liquidity** | Structural Liquidity Statement | Positive 0–90 day cumulative gap | Short-term CPs funding long-term loans |
| **Funding Mix** | Lender sanctions, covenants, PTCs | Diversified ≥6 institutional lenders | >50% reliance on 1–2 co-lending banks |
| **RBI Compliance** | KFS, LSP deeds, FLDG ≤5%, KYC | Zero show-cause / penalty notices | Uncapped FLDG or proxy pool accounts |

Pair credit diligence with our [private credit AIF covenants & collateral guide](/blog/private-credit-aif-covenants-collateral-india/) to evaluate senior debt covenants, pari-passu charge rankings, and borrowing-base triggers protecting downside recovery.

## Liability Mix and Funding Resilience

A lender's asset yields mean nothing if its **liability franchise freezes during a credit cycle**. Audit weighted-average cost of funds, covenant headroom (minimum CRAR, maximum GNPA, net-worth floors), and **diversification across funding instruments**. Below is an illustrative liability profile of a mid-sized Indian NBFC:

```viz
type: donut
title: "Illustrative NBFC liability & funding mix (₹600 Cr debt)"
unit: "%"
center: "₹600 Cr"
center_sub: "Total Borrowings"
data:
  - ["PSU / Private Bank Term Loans", 42]
  - ["Securitisation / DA / PTC", 24]
  - ["NCDs & Private Credit", 18]
  - ["NBFC / DFIs Refinance", 11]
  - ["Short-Term CPs / OD", 5]
caption: "Illustrative debt mix. Balanced multi-lender access with limited short-term CP exposure reduces refinancing cliff risk."
```

Stress-test **ALM liquidity** assuming zero fresh debt rollovers for six months and a 25% slowdown in monthly borrower collections. Also check **change-of-control clauses** inside bank term loans and co-lending agreements—lenders routinely reserve the right to accelerate facilities if ownership shifts without prior written consent.

::: warn RBI prior-approval requirement for NBFC shareholding changes
Under Reserve Bank of India directions, any acquisition or transfer resulting in **≥26% change in shareholding** (or >30% director changes, excluding independent directors) of a registered NBFC requires **prior written RBI approval**—typically adding 4 to 6 months to deal closing timelines.
:::

## Collections, Tech Stack, and Legal Governance

Audit **digital lending compliance** line by line: verify **Key Fact Statements (KFS)** disclosing true Annual Percentage Rate (APR), direct bank-to-borrower disbursals (zero unregulated pass-through pool accounts), compliant **Lending Service Provider (LSP)** data-sharing caps, and recovery-agent conduct codes. Inspect **bureau reporting accuracy** (CIBIL/Experian) and **ECL Stage 1/2/3 provisioning adequacy** against RBI IRAC norms.

Also test **fraud, identity, and underwriting-rule governance** inside digital platforms. Pull random borrower samples to verify Video-KYC logs, bank-statement parsing integrity (checking for manipulated PDF uploads), deduplication across PAN/device ID/mobile numbers, and **credit-policy override rates**. When manual overrides by branch or sales managers exceed 10% of approved unsecured files, loss rates reliably spike two quarters later. Confirm that **IT infrastructure, loan-management software (LMS), and credit-scoring models** are fully owned or backed by perpetual enterprise licences rather than fragile third-party APIs revocable at short notice.

## Pricing Credit Risk into Adjusted Book Value

Recompute **Adjusted Net Worth** by deducting any under-provisioned Stage 3/written-off loans, unrecoverable accrued interest on NPAs, and unrecognised FLDG exposures beyond the RBI 5% cap. Apply your target **P/B multiple** strictly to *Adjusted Book Value*—never headline equity—and structure closing escrows or earnouts tied to **12-month realised vintage performance** and clean RBI change-of-control approval.

For equity investors backing growth-stage NBFCs, benchmark **Return on Assets (RoA)** carefully across normalised credit cycles: `RoA = Portfolio Yield − Cost of Funds − OpEx Ratio − Normalised Credit Cost`. Remember that shaving just 100 bps off long-term credit cost often raises sustainable Return on Equity (RoE) by 300–400 bps at 4x leverage. Coordinate legal and financial workstreams using our [Quality of Earnings (QoE) guide](/blog/quality-of-earnings-qoe-due-diligence-india/) and [virtual data room index template](/blog/virtual-data-room-vdr-index-template-india/) before submitting binding bids.

Verify **collateral perfection and valuation hair-cuts** across secured books (LAP, gold loans, vehicle finance, affordable housing). Sample 5%–10% of physical property files to confirm original title deeds reside cleanly inside bank-grade vaults, CERSAI charges are registered on every mortgaged parcel, and **independent empanelled valuations** match realistic distressed resale prices rather than inflated borrower estimates. For unsecured digital loans, inspect **collection-agency compliance** closely—abusive recovery calls trigger immediate RBI supervisory action, reputational backlash, and sudden bank co-lending freezes.

Lastly, map the **next 24 months of equity capital runway** assuming target AUM growth at current internal capital generation. Undercapitalised NBFCs approaching regulatory CRAR or leverage ceilings force unexpected dilutive follow-on equity raises inside 12 months of closing—eroding initial entry returns cleanly.
