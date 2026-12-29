---
slug: net-working-capital-peg-ma-transactions
title: "Net Working Capital (NWC) Peg & True-Up Math in Indian M&A Deals"
seo_title: "Net Working Capital Peg & True-Up Math in M&A | Goldfib"
short: "NWC Peg & True-Up Math"
description: "Worked ₹ crore M&A guide to setting the Net Working Capital (NWC) peg, Cash-Free Debt-Free bridges, completion accounts vs locked box, and true-up traps."
cluster: deal-playbooks
level: advanced
order: 11
date: '2026-12-23'
keywords:
  - "net working capital peg ma"
  - "nwc true up calculation india"
  - "completion accounts vs locked box"
  - "cash free debt free valuation bridge"
  - "working capital adjustment spa"
  - "indian ma closing adjustment"
answer: "In Cash-Free, Debt-Free M&A deals, the Net Working Capital (NWC) peg sets the normal operating working capital the seller must deliver at closing so the buyer avoids funding immediate liquidity shortfalls. If closing NWC finishes below the peg, the purchase price drops rupee-for-rupee; if above, the buyer pays the excess—typically settled within 60–90 days post-close."
takeaways:
  - "Headline Enterprise Value assumes the target ships with enough inventory, receivables, and operating payables to run Day 1 normally."
  - "Define NWC precisely inside a line-item SPA schedule—excluding cash, bank debt, tax provisions, and debt-like overdue creditors."
  - "Indian businesses with festive/monsoon seasonality should set the peg using a trailing 12-month (TTM) average or delivery-month average."
  - "Decide clearly between Completion Accounts (true-up post-close) and Locked Box (fixed price at historical date with leakage bans)."
faq:
  - q: "Why does a buyer need a Net Working Capital peg in an M&A transaction?"
    a: "Without a peg, a seller could aggressively collect customer receivables, delay restocking inventory, and stretch vendor payables right before closing—converting operating capital into extra cash withdrawn on a Cash-Free basis and forcing the buyer to inject fresh working capital on Day 1."
  - q: "How is the NWC peg typically calculated?"
    a: "Most Indian M&A deals calculate the peg as the average monthly Net Working Capital over the trailing 12 months (TTM) preceding closing—adjusted for QoE clean-ups, obsolete inventory, and one-time anomalies. Hyper-growth targets sometimes adjust the peg upward as a percentage of latest run-rate revenue."
  - q: "What is the difference between Completion Accounts and Locked Box pricing?"
    a: "Completion Accounts calculate actual cash, debt, and NWC on the exact closing date, adjusting the purchase price afterward via a true-up. A Locked Box fixes the equity price off a recent audited balance sheet date, transferring economic risk to the buyer early while barring value 'leakage' to sellers."
  - q: "Are deferred revenue or customer advances part of NWC or Debt-Like?"
    a: "It depends on cash backing and fulfilment cost. Ordinary recurring SaaS or FMCG advances fulfilled cheaply often sit inside NWC; large upfront advances spent prior to closing (leaving future delivery costs unpaid) are frequently treated as debt-like items reducing equity value."
cta:
  heading: "Negotiating an SPA purchase-price mechanism or NWC schedule?"
  body: "Goldfib Capital builds audit-proof NWC peg models, EV-to-Equity closing bridges, and locked-box leakage reviews for Indian M&A parties."
  subject: "NWC peg & closing bridge enquiry"
sources:
  - title: "Ministry of Corporate Affairs — Ind AS 1 & Balance Sheet Classifications"
    url: "https://www.mca.gov.in"
  - title: "Khaitan & Co — M&A Completion Accounts & Locked Box Practice"
    url: "https://www.khaitanco.com"
  - title: "Trilegal — Private Equity SPA Pricing Mechanisms in India"
    url: "https://trilegal.com"
---

*Educational overview only — not legal, tax, or investment advice. All balance-sheet figures, pegs, and adjustments are illustrative.*

More post-closing Indian M&A disputes erupt over **Net Working Capital (NWC) true-ups** than over any other financial clause in the Share Purchase Agreement (SPA). Sellers assume the headline Enterprise Value quoted in the Letter of Intent equals cash wired to their bank account. Yet on a standard **Cash-Free, Debt-Free (CFDF)** basis, sellers must hand over the keys with a "normal" fuel tank of working capital—measured by the **NWC Peg**.

## Complete EV-to-Equity Bridge with NWC True-Up

Every Cash-Free, Debt-Free M&A closing converts headline Enterprise Value into final Equity Purchase Price using three exact balance-sheet adjustments: add closing cash, deduct debt and debt-like items, and adjust rupee-for-rupee for any shortfall or surplus against the agreed Net Working Capital peg.

Consider **VayuPack Industries Pvt. Ltd.** (illustrative), acquired at **₹300 crore Enterprise Value** under a **Completion Accounts** mechanism with a **₹42.0 crore NWC Peg** (normalised TTM average). On closing day, cash equals **₹18.0 Cr**, term debt plus debt-like unpaid GST/gratuity totals **₹52.0 Cr**, and **actual closing NWC lands at ₹36.0 Cr**—₹6.0 Cr below target.

```viz
type: waterfall
title: "Illustrative CFDF EV-to-Equity closing bridge (₹ Cr)"
prefix: "₹"
unit: " Cr"
steps:
  - ["Agreed Enterprise Value", 300.0]
  - ["Plus Closing Cash", 18.0]
  - ["Less Term Debt & Debt-Like", -52.0]
  - ["NWC Shortfall vs ₹42 Cr Peg", -6.0]
  - ["=Final Equity Purchase Price", 260.0]
caption: "Illustrative closing bridge. A ₹6.0 Cr working capital shortfall trims final equity proceeds rupee-for-rupee from ₹266.0 Cr down to ₹260.0 Cr."
```

Why does the ₹6.0 Cr shortfall reduce equity price rupee-for-rupee? Because the seller either kept extra cash by stretching suppliers/collecting early, or the business simply lacks ₹6.0 Cr of normal operating fuel—meaning the buyer must inject ₹6.0 Cr immediately after closing just to maintain baseline operations.

## Seasonality Trap: Why TTM Average Can Distort Indian Deals

Indian businesses face pronounced **Q3 festive spikes (Diwali/wedding season)**, **FY-end March channel pushes**, and **monsoon inventory swings**. Using a blind 12-month average when closing occurs at a seasonal peak or trough creates massive windfalls or penalties depending purely on closing date!

```viz
type: line
title: "Illustrative monthly NWC vs trailing 12-month peg (₹ Cr)"
prefix: "₹"
unit: " Cr"
x: ["Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb", "Mar"]
series:
  - name: "Monthly NWC"
    values: [35, 36, 38, 41, 46, 52, 54, 49, 43, 39, 36, 35]
  - name: "TTM Peg"
    values: [42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42, 42]
    dashed: true
caption: "Illustrative seasonal consumer/agri-input business. Closing in October yields a ₹12 Cr buyer payment to the seller; closing in March triggers a ₹7 Cr seller refund."
```

Two fixes tame seasonality: (1) **Target-month peg**, matching the historical average for the specific *closing calendar month* rather than the full year; or (2) **Collar mechanism**, specifying zero true-up if closing NWC lands inside a narrow band (e.g., ±₹2 Cr around ₹42 Cr), reserving cash adjustments only for deviations outside the collar.

## Completion Accounts vs Locked Box in India

Selecting between Completion Accounts and Locked Box pricing defines who bears working-capital swings between signing and closing—and carries acute legal consequences for cross-border Indian transactions. Under RBI FEMA rules, open-ended upward true-ups can collide with pricing caps unless structured inside clear permitted ceilings.

| Feature | Completion Accounts | Locked Box |
| --- | --- | --- |
| Pricing Snapshot Date | Exact Closing Date | Recent Audited Balance Sheet Date |
| Post-Close True-Up | Yes (Cash, Debt, NWC adjusted) | No (Fixed equity price at signing) |
| Economic Risk Transfer | At Closing | Backdated to Locked-Box Date |
| Core Seller Protection | Clear accounting hierarchy + cap | Interest / "ticking fee" (e.g., 6–10% p.a.) |
| Core Buyer Protection | Audit right + expert dispute resolver | Strict **No-Leakage** indemnity (zero dividends/RPTs) |
| Indian Market Usage | Corporate/promoter buyouts | PE secondary exits & competitive auctions |

::: warn FEMA check on true-ups for non-resident sellers/buyers
Under FEMA NDI Rules 2019, deferred consideration or post-closing adjustments involving non-resident parties generally cannot exceed **25% of total consideration**, must settle within **18 months** of the transfer agreement, and must respect FMV pricing caps/floors—otherwise prior RBI approval may be required. Confirm SPA true-up wording with foreign-exchange counsel before signing.
:::

## Mapping Line Items & Trapped Cash Rules

Even experienced M&A accountants fight vigorously over borderline general ledger accounts—especially statutory tax balances, GST input credits, obsolete inventory, and restricted fixed deposits. Locking every account classification inside an explicit SPA schedule before signing eliminates subjective accounting arguments after handover.

| Borderline Line Item | Typical Treatment | Reasoning & Indian Nuance |
| --- | --- | --- |
| Margin-Money FDs / Bank Guarantees | **Restricted Cash (Excluded)** | Not freely withdrawable; stays trapped behind LCs/tenders |
| Obsolete Stock (>180–365 days) | **Written Down to Zero** | Prevents inflating closing NWC with unsaleable inventory |
| Advance Income Tax vs Provision | **Net Tax Asset/Liability (Debt-Like)** | Usually excluded from operating NWC to avoid tax distortions |
| GST Electronic Credit Ledger | **Case-by-Case (NWC or Carve-Out)** | Count only *verified, utilisable* GSTR-2B credits; exclude disputed ITC |
| Unpaid Bonus / Gratuity Current | **Debt-Like Item** | Contractual employee accrual deducts ₹-for-₹ from equity value |

## Drafting Rules That Prevent 90-Day Disputes

Every Indian Share Purchase Agreement should eliminate post-closing ambiguity by attaching a line-by-line illustrative NWC trial balance schedule plus a rigid accounting policy hierarchy. Defining objective escalation timelines and naming an independent chartered accountant arbitrator keeps minor ledger disagreements from stalling final cash release.

Rank your **accounting policy hierarchy** explicitly from top to bottom: (1) Specific Agreed Policies (such as zeroing receivables overdue >180 days or disputed GST credits), (2) Target's Consistent Historical Ind AS / IGAAP Practices, and (3) General Indian Accounting Standards. Set a **60-day buyer delivery window**, a **30-day seller review window**, and a **binding independent expert determination** solely on disputed line items—splitting expert fees proportionally.

### Practical Closing-Day Checklist for Both Sides

- Freeze a **cutoff timestamp** (e.g., 11:59 PM IST on Closing Date) preventing late-evening cash sweeps or early vendor cheque runs.
- Conduct a **joint physical inventory count** observed by both auditors whenever inventory exceeds 15% of Enterprise Value.
- Agree explicitly on **intra-group balances** so related-party loans or promoter current accounts settle cleanly *prior* to calculating closing cash and NWC.
- Park a modest **separate true-up escrow** (typically 2%–3% of EV, distinct from general indemnity escrow) released immediately upon signing the final Closing Statement.

Pair this schedule with our [Quality of Earnings (QoE) guide](/blog/quality-of-earnings-qoe-due-diligence-india/) and evaluate contingent post-closing payments inside [earn-outs and escrow holdbacks](/blog/earn-outs-escrow-holdbacks-ma-india/).
