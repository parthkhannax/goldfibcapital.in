---
slug: ind-as-115-revenue-recognition-red-flags
title: "Ind AS 115 Revenue Recognition Red Flags: Unbilled Revenue, Channel Stuffing and Cut-Off Tricks"
seo_title: "Ind AS 115 Revenue Recognition Red Flags in Indian Filings"
short: "Ind AS 115 revenue red flags"
description: "Spot Ind AS 115 revenue red flags in Indian annual reports: unbilled revenue spikes, channel stuffing, gross-vs-net traps, and POC margin distortion."
cluster: research
level: advanced
order: 28
date: '2026-12-23'
keywords:
  - Ind AS 115 revenue recognition red flags
  - unbilled revenue contract assets India
  - channel stuffing signs annual report
  - percentage of completion accounting India
  - principal vs agent Ind AS 115
  - forensic revenue audit India
answer: "Ind AS 115 governs when Indian companies recognize revenue as performance obligations are satisfied—either at a point in time or over time. Aggressive managements exploit judgment inside variable consideration, percentage-of-completion estimates, principal-versus-agent classification, and bill-and-hold deals. Rising contract assets (unbilled revenue), falling contract liabilities, and year-end receivable spikes are the earliest forensic warnings."
takeaways:
  - "Under Ind AS 115, unbilled revenue appears as Contract Assets; when Contract Assets grow far faster than sales, earnings are running ahead of customer invoicing."
  - "In EPC, infra, and defense companies, over-time revenue recognition relies on cost-to-cost estimates that can front-load margins before physical acceptance."
  - "Channel stuffing shows up simultaneously in Q4 revenue spikes, lengthening debtor days, and elevated post-year-end sales returns or credit notes."
  - "Principal-versus-agent misclassifications inflate top-line revenue on marketplace, travel, and trading businesses without adding a single rupee of gross profit."
faq:
  - q: "What is the difference between trade receivables and contract assets under Ind AS 115?"
    a: "Trade receivables represent an unconditional right to cash where only the passage of time is required before payment is due. Contract assets (unbilled revenue) mean the company has recognized revenue for work performed, but the right to bill or collect still depends on hitting a milestone or delivering another obligation."
  - q: "Why are Ind AS 115 revenue disclosures valuable for forensic analysts?"
    a: "Ind AS 115 forces companies to disaggregate revenue by timing (point-in-time vs over-time), geography, and customer type, and to reconcile opening and closing balances of Contract Assets and Contract Liabilities. Tracking the ratio of Contract Assets to revenue reveals aggressive revenue pull-forward years before defaults occur."
  - q: "How does principal-vs-agent accounting distort Indian tech and trading revenues?"
    a: "A principal records the full gross transaction value as revenue and pays the supplier as cost of goods sold. An agent records only the net commission earned. Treating agent pass-through flows as gross revenue creates rapid top-line growth and depressed margins, artificially flattering EV/Sales multiples."
  - q: "What confirms channel stuffing in an Indian consumer or pharma company?"
    a: "Three signals together confirm channel stuffing: unusually heavy Q4 sales relative to historical seasonality, trade receivables expanding far faster than revenue in the same period, and a surge in discounts, rebates, or credit notes issued during April–June of the next financial year."
cta:
  heading: "Want automated Ind AS 115 contract-asset screening on Indian stocks?"
  body: "Goldfib Capital parses annual-report footnotes to track unbilled revenue, remaining performance obligations, and Q4 receivable surges across Indian mid- and small-caps."
  subject: "Ind AS 115 forensic review enquiry"
sources:
  - title: "Ministry of Corporate Affairs — Ind AS 115 (Revenue from Contracts with Customers)"
    url: "https://www.mca.gov.in/"
  - title: "ICAI — Educational Material on Ind AS 115"
    url: "https://www.icai.org/"
  - title: "SEBI — Listing Obligations and Disclosure Requirements (LODR)"
    url: "https://www.sebi.gov.in/"
---

Revenue is the most manipulated line in corporate financial statements because management holds direct discretion over timing, bundling, and estimation. In India, **Ind AS 115 (Revenue from Contracts with Customers)** replaced both Ind AS 18 and Ind AS 11 with a five-step control-transfer model—yet judgment-heavy grey zones remain wide open for aggressive earnings management.

Catching revenue pull-forward early protects portfolios from sudden restatements and abrupt multiple collapses.

## The five-step Ind AS 115 model and where discretion hides

Ind AS 115 requires companies to identify the contract, isolate distinct performance obligations, determine the transaction price, allocate it across obligations, and recognize revenue when control transfers. In practice, every step introduces specific forensic risk in Indian sectors.

| Ind AS 115 Area | High-Risk Indian Sectors | Manipulation Mechanism | Footnote Check |
| --- | --- | --- | --- |
| **Over-time (POC)** | EPC, infra, defence, real estate | Overstating cost-to-cost % complete to pull profit forward | Contract Assets & cost-incurred disclosures |
| **Variable consideration** | FMCG, pharma, auto dealers | Under-accruing rebates, schemes, and return provisions | Reconciliation of gross vs net revenue |
| **Point-in-time cut-off** | Capital goods, chemicals, textiles | Bill-and-hold sales or early dispatch on March 31 | Q4 sales share & debtor days surge |
| **Principal vs agent** | Marketplaces, travel, trading | Recording pass-through GMV as gross revenue | Gross-margin compression + Ind AS 115 policy |
| **Multi-element bundles** | IT services, SaaS, med-tech | Shifting standalone value to upfront hardware/license | Disaggregation of revenue & RPO schedule |

See how these patterns fit into the broader screening workflow in our [forensic accounting checklist for Indian equities](/blog/forensic-accounting-checklist-indian-equities/).

## Unbilled revenue (contract assets) vs real cash sales

The cleanest early-warning indicator under Ind AS 115 is the movement in **Contract Assets** (commonly labelled unbilled revenue or accrued income) relative to **Contract Liabilities** (deferred revenue and customer advances).

In healthy project or IT businesses, Contract Assets fluctuate proportionally with revenue growth and convert into invoiced Trade Receivables within 30 to 90 days. When unbilled revenue grows at twice the pace of sales for two consecutive years—while actual cash collections stall—revenue is being recognized ahead of customer sign-off.

```viz
type: line
title: "Illustrative red flag: unbilled revenue outpacing collections (% of sales)"
x: ["FY22", "FY23", "FY24", "FY25", "FY26"]
unit: "%"
decimals: 1
ymin: 0
series:
  - name: "Contract Assets / Sales"
    values: [8.5, 11.2, 16.4, 23.1, 28.6]
  - name: "Contract Liabilities / Sales"
    values: [14.0, 12.8, 10.5, 8.2, 6.4]
    dashed: true
caption: "Illustrative Indian EPC/industrial contractor. Rising Contract Assets paired with shrinking Customer Advances creates a ₹22 percentage-point working-capital gap over four years, draining operating cash flow."
```

:::example Illustrative ₹450 crore unbilled revenue trap
Consider an illustrative Indian engineering company reporting **₹2,000 crore** of revenue and **₹300 crore** of EBITDA in FY26. Unbilled revenue jumps from **₹170 crore** (8.5% of sales) to **₹572 crore** (28.6% of sales), while trade receivables hold steady at 75 days.

Because invoices were never raised, the traditional **debtor-days formula looks completely harmless**! Only by adding `Trade Receivables + Contract Assets − Contract Liabilities` does the analyst uncover **₹402 crore** of uncollected incremental revenue—more than an entire year of reported EBITDA.
:::

## Channel stuffing, bill-and-hold and variable rebates

Consumer durables, agrochemicals, pharma generics, and building-material companies face distributor push pressure near quarter-end and financial-year-end. Management may ship excess inventory on March 28 with informal extended credit terms or unwritten return guarantees.

Watch three footprints in annual reports and quarterly filings:

1. **Q4 revenue concentration:** If Q4 jumps from a historical 24–27% of annual revenue to 34%+ without a genuine seasonal catalyst or new plant launch, verify distributor inventory days on earnings calls (see [reading earnings call transcripts](/blog/earnings-call-transcript-analysis-india/)).
2. **Post-March reversals:** Note disclosures showing unusually high credit notes, trade discounts, or bad-debt write-offs immediately following a blockbuster year-end quarter.
3. **Bill-and-hold disclosures:** Under Ind AS 115, revenue on goods held in the seller's own warehouse can only be recognized if the customer requested the arrangement in writing, the product is separately identified, and the seller cannot redirect it. Repeat bill-and-hold sales warrant deep scrutiny.

## Auditing performance obligations and gross-vs-net policy changes

For platform, logistics, and SaaS businesses, compare **gross vs net** revenue recognition across peers. Switching a single business line from agent (net fee) to principal (gross billings) can double reported revenue growth while driving down EBIT margins.

```viz
type: flow
title: "Four-step Ind AS 115 revenue quality audit"
steps:
  - title: "Reconcile Total Unbilled + Billed Days"
    sub: "Combine Trade Receivables and Contract Assets, net of Contract Liabilities. Compare growth directly against revenue growth over 3 years."
    tag: "Balance Sheet"
  - title: "Check Revenue Disaggregation Footnote"
    sub: "Track the share of revenue recognized 'over time' vs 'at a point in time'. Sudden shifts toward over-time flag aggressive estimation."
    tag: "Ind AS 115 Note"
  - title: "Verify Gross vs Net & Rebate Accruals"
    sub: "Compare gross sales before discounts/returns against net revenue. Falling rebate provisions during weak demand artificially boost EBITDA."
    tag: "Policy Audit"
  - title: "Cross-Check Remaining Performance Obligations (RPO)"
    sub: "Compare disclosed backlog and unbilled order book against next year's revenue conversion and operating cash flow receipts."
    tag: "Cash Reality"
caption: "Sequential audit pipeline built from mandatory Ind AS 115 note disclosures, designed to flag revenue pulled forward ahead of cash collection."
```

## Disclosing sector-specific Ind AS 115 traps in India

Different Indian industries exploit different corners of Ind AS 115, so tailor your checklist to the company's actual contract structure rather than applying a generic rulebook:

- **Real estate developers:** Following Ind AS 115, residential developers generally recognize revenue at a *point in time* (upon possession/handover) rather than over construction progress. Watch sudden switches in handover timing or bundled club-membership fees, and rely on **pre-sales collections** and **operating cash flow** rather than lumpy P&L revenue.
- **Defence, railways, and EPC contractors:** Long-cycle projects legitimately qualify for *over-time* recognition using cost-to-cost percentage-of-completion. Always check **Retention Money** (cash held back by government clients for 12–36 months post-completion) inside Trade Receivables and verify whether cost escalation claims are being recognized as revenue *before* formal client acceptance.
- **IT services and enterprise SaaS:** Fixed-price contracts run on effort-based POC models. Track **Days Sales Outstanding (DSO) including unbilled revenue** quarter by quarter. When a mid-tier IT firm delivers sector-leading growth alongside expanding unbilled balances and shrinking client advances, check whether milestone acceptance is slipping.

Cross-verify every revenue-quality surprise against the company's [cash conversion ratio](/blog/ocf-to-ebitda-conversion-quality-indian-stocks/) and [CARO 2020 bank-statement mismatch clause](/blog/auditor-caro-report-red-flags-checklist-india/). Also compare quarterly **other operating income** movements year-over-year, because export incentives, scrap sales, and liquidated-damages write-backs occasionally mask decelerating core product revenue while leaving headline top-line growth appearing steady on financial screeners and news summaries.

:::warn Check whether RPTs are inflating point-in-time sales
Channel stuffing often runs through friendly distributors or unlisted promoter entities. Cross-check top-customer concentration disclosures and Note 24/Related-Party disclosures for spikes in receivables due from related entities using our guide to [auditing related-party transactions in India](/blog/auditing-related-party-transactions-india/).
:::
