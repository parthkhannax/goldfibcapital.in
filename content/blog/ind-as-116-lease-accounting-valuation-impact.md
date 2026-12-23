---
slug: ind-as-116-lease-accounting-valuation-impact
title: "Ind AS 116 Lease Accounting in India: EBITDA Inflation, ROU Assets and Valuation Adjustments"
seo_title: "Ind AS 116 Lease Accounting: EBITDA & Valuation Impact"
short: "Ind AS 116 valuation adjustments"
description: "Understand Ind AS 116 lease accounting in India: how capitalizing rent inflates EBITDA, creates ROU assets and lease debt, and alters EV/EBITDA multiples."
cluster: research
level: advanced
order: 27
date: '2026-12-23'
keywords:
  - Ind AS 116 lease accounting India
  - Ind AS 116 EBITDA inflation
  - right of use asset lease liability
  - EV EBITDA vs EV EBITDAR India
  - Ind AS 116 retail valuation adjustment
  - pre Ind AS 116 cash flow adjustment
answer: "Ind AS 116 requires Indian lessees to capitalize operating leases on the balance sheet as Right-of-Use (ROU) assets and corresponding lease liabilities. This replaces cash lease rent with depreciation and finance costs, inflating reported EBITDA and Operating Cash Flow (OCF) while raising net debt. Analysts must adjust both EV and cash-flow metrics consistently to compare leased and owned peers."
takeaways:
  - "Under Ind AS 116, store and office rent leaves EBITDA entirely, shifting into depreciation and interest expense below the operating-profit line."
  - "Reported Operating Cash Flow (CFO) jumps artificially because principal repayment of lease liabilities moves into Cash Flow from Financing (CFF)."
  - "Early in a lease term, front-loaded finance cost plus straight-line depreciation exceeds cash rent paid, temporarily depressing reported PAT."
  - "Always compare Indian retail, QSR, hospital, and multiplex peers on pre-Ind AS 116 EBITDA or lease-adjusted EV/EBITDA—never mix both."
faq:
  - q: "Does Ind AS 116 change a company's actual cash flows or intrinsic value?"
    a: "No. Ind AS 116 is strictly an accounting reclassification. The landlord receives the exact same monthly rupee rent cheque, and the business keeps the exact same economic cash flow. Only the presentation across the P&L, balance sheet, and cash flow statement changes."
  - q: "Why does Ind AS 116 inflate Operating Cash Flow (CFO)?"
    a: "Before Ind AS 116, lease rent reduced CFO. Under Ind AS 116, the principal portion of lease payments is recorded inside Cash Flow from Financing (CFF), while only the interest portion remains in financing or operating depending on policy choice. Analysts computing Free Cash Flow must deduct cash lease repayments."
  - q: "When are leases exempt from Ind AS 116 capitalization?"
    a: "Companies may apply practical expedients to short-term leases (12 months or less without purchase options) and low-value assets. Revenue-sharing variable leases (such as percentage-of-sales mall rent) are also expensed directly as operating rent rather than capitalized into lease liabilities."
  - q: "How do analysts adjust DCF models for Ind AS 116 in India?"
    a: "Use one consistent approach: either keep FCFF on a pre-lease basis (treating cash rent as an operating expense and excluding lease debt from WACC/EV), or keep FCFF post-lease (adding back lease depreciation, subtracting all cash lease obligations as debt in the EV bridge, and incorporating lease debt in WACC)."
cta:
  heading: "Need pre- and post-Ind AS 116 models normalized across retail peers?"
  body: "Goldfib Capital strips Ind AS 116 distortions out of P&L margins, OCF conversion, and EV/EBITDA tables for Indian QSR, apparel, hospital, and logistics universes."
  subject: "Ind AS 116 valuation adjustment enquiry"
sources:
  - title: "Ministry of Corporate Affairs — Companies (Ind AS) Amendment Rules, 2019 (Ind AS 116)"
    url: "https://www.mca.gov.in/"
  - title: "ICAI — Educational Material and Technical FAQs on Ind AS 116 (Leases)"
    url: "https://www.icai.org/"
  - title: "NSE India — Corporate Filings and Notes to Accounts"
    url: "https://www.nseindia.com/"
---

Effective 1 April 2019 via MCA notification under Section 133 of the Companies Act, 2013, **Ind AS 116 (Leases)** eliminated the distinction between operating and finance leases for Indian lessees. Overnight, retail chains, quick-service restaurants (QSRs), hospitals, multiplexes, airlines, and IT services companies added crores of **Right-of-Use (ROU) assets** and **lease liabilities** onto their balance sheets.

The underlying economics did not change by a single rupee, yet three headline metrics—EBITDA, Operating Cash Flow, and Debt/Equity—shifted dramatically.

## How Ind AS 116 reshapes the P&L, balance sheet and cash flow

Instead of booking an annual lease rent expense inside operating costs, the lessee recognizes an ROU asset (present value of future fixed lease commitments) and an equal lease liability at inception. Each year, the ROU asset depreciates on a straight-line basis, while the lease liability accrues interest using the incremental borrowing rate.

| Financial Line Item | Pre-Ind AS 116 (Rent Expensed) | Post-Ind AS 116 (Lease Capitalized) | Direction of Change |
| --- | --- | --- | --- |
| **Operating Expenses** | Includes full cash rent | Rent removed (only variable rent stays) | Lower |
| **EBITDA** | After cash rent | Before lease depreciation & interest | **Higher** |
| **D&A Expense** | Owned asset depreciation only | Adds ROU asset amortization | Higher |
| **Finance Cost** | Bank debt interest only | Adds imputed interest on lease liability | Higher |
| **PAT (Early Years)** | Steady rent expense | Front-loaded interest + straight-line D&A | **Lower** |
| **Operating Cash Flow (CFO)** | After cash rent | Principal repayment moved to CFF | **Higher** |
| **Total Debt / Liabilities** | Excludes operating leases | Includes lease liability (current + non-current) | **Higher** |

Notice the front-loading effect on net profit (PAT): because lease interest is calculated on the highest remaining liability balance in Year 1, total accounting expense (`ROU Depreciation + Lease Interest`) exceeds actual cash rent early in a store's life. Fast-expanding retail chains therefore show inflated EBITDA alongside temporarily muted PAT.

## Worked ₹ example: a single Indian retail store lease

Consider an illustrative Indian apparel retailer signing a **5-year non-cancellable store lease** at **₹100 lakh/year** fixed rent (paid at year-end) with an incremental borrowing rate of **9.0%**. The present value of five ₹100 lakh payments equals **₹388.97 lakh**.

- **Initial Balance Sheet:** ROU Asset = ₹388.97 lakh; Lease Liability = ₹388.97 lakh.
- **Straight-Line Depreciation:** ₹388.97 ÷ 5 = **₹77.79 lakh/year**.
- **Year 1 Lease Interest:** 9% × ₹388.97 = **₹35.01 lakh**.
- **Year 1 P&L Charge:** ₹77.79 + ₹35.01 = **₹112.80 lakh**—₹12.80 lakh *higher* than cash rent paid, while EBITDA looks **₹100 lakh higher**!
- **Year 1 Cash Flow Statement:** Interest of ₹35.01 lakh and principal repayment of ₹64.99 lakh shift out of operating rent lines; CFO rises by up to ₹100 lakh depending on interest classification policy.

```viz
type: line
title: "Illustrative 5-year lease: accounting expense vs ₹100L cash rent"
x: ["Year 1", "Year 2", "Year 3", "Year 4", "Year 5"]
prefix: "₹"
unit: "L"
decimals: 1
ymin: 80
series:
  - name: "Ind AS 116 P&L charge"
    values: [112.8, 107.0, 100.6, 93.6, 86.0]
  - name: "Cash rent paid"
    values: [100.0, 100.0, 100.0, 100.0, 100.0]
    dashed: true
caption: "Illustrative 5-year store lease (₹100 lakh/year, 9% discount rate). Total 5-year expense equals ₹500 lakh under both regimes, yet Ind AS 116 pulls ₹12.8 lakh of extra charge into Year 1 and defers ₹14.0 lakh of relief into Year 5."
```

## Comparing owned vs leased competitors without distortion

When one Indian hospital chain owns its flagship buildings and another operates on 15-year leased properties, raw EV/EBITDA comparisons break down if you mix definitions.

```viz
type: bars
title: "Illustrative retail valuation: matching numerator & denominator (x)"
unit: "x"
decimals: 1
highlight:
  - "Pre-Ind AS 116 EV / EBITDA (correct)"
data:
  - ["Mismatched: Bank-debt EV / Post-116 EBITDA", 11.2]
  - ["Matched: EV (incl. leases) / Post-116 EBITDA", 14.8]
  - ["Pre-Ind AS 116 EV / EBITDA (correct)", 16.5]
caption: "Illustrative Indian QSR peer. Failing to add lease liabilities to EV makes the stock look 5.3x cheaper than its true pre-Ind AS 116 operating multiple."
```

For a full checklist of EV denominator adjustments—including minority interests and maintenance capex—read [EV/EBITDA multiple traps in Indian equities](/blog/ev-ebitda-multiple-traps-indian-equities/).

## Three Ind AS 116 red flags in Indian footnotes

1. **Discount-rate manipulation:** Choosing an aggressively high incremental borrowing rate lowers the initial ROU asset and lease liability, flattering reported Debt/EBITDA. Compare borrowing rates disclosed in the Lease Note against the company's actual bank loan interest rates.
2. **Short-term lease & variable rent shifts:** Retailers with revenue-share mall agreements expense variable rent inside EBITDA while fixed-rent peers capitalize it. Always inspect Note disclosures for **short-term and variable lease expenses** before ranking margins.
3. **Aggressive lease-term assumptions & impairment:** Under Ind AS 36, ROU assets must be tested for impairment when stores underperform. Persistently loss-making outlets whose ROU assets remain unimpaired risk sudden one-time write-downs.

:::warn Never quote unadjusted CFO/EBITDA for lease-heavy businesses
A multiplex operator or QSR chain can show 105% CFO/EBITDA purely because lease principal repayments sit inside Financing Cash Flows. Subtract **principal + interest paid on lease liabilities** from CFO before computing Free Cash Flow or comparing against [OCF-to-EBITDA conversion ratios](/blog/ocf-to-ebitda-conversion-quality-indian-stocks/).
:::

:::example Quick three-line footnote check for Indian annual reports
To recover **pre-Ind AS 116 EBITDA** from any Indian annual report, open the Leases Note and Cash Flow Statement and calculate:
`Pre-116 EBITDA ≈ Reported EBITDA − (Payment of Lease Liabilities: Principal + Interest paid)` (adding back only cash rent paid for active leases, not one-off security deposit outflows). Compare management's investor presentation "Pre-Ind AS 116 EBITDA" reconciliation directly against the statutory Cash Flow Statement to verify no adjustments were skipped.
:::

## How Ind AS 116 interacts with RoCE, debt covenants and retail expansion

High-growth Indian retailers, diagnostic labs, and co-working operators rarely discuss how Ind AS 116 depresses headline **Return on Capital Employed (RoCE)** during rapid store rollouts. When a chain signs 80 new ten-year leases in one fiscal year, the present value of all future lease commitments enters Capital Employed immediately—before those stores even finish fit-outs or break even at store level.

Three practical rules keep peer comparisons fair:

1. **Adjust store-level payback separately:** Check management's unit-economics disclosure for cash store-level EBITDA *after* full cash rent (pre-116) divided by upfront capex plus security deposits. That metric measures real-world capital efficiency without accounting noise.
2. **Audit bank debt vs lease covenants:** Lenders routinely exclude Ind AS 116 lease liabilities when testing Debt/EBITDA covenants because lease landlords cannot accelerate principal like term-loan banks during a temporary downturn. Still, in distress, long-term non-cancellable lock-ins act like fixed financial obligations—verify remaining lock-in periods in the maturity table of the Leases Note.
3. **Check sub-lease and sale-and-leaseback transactions:** Under Ind AS 116 cross-referencing Ind AS 115, transferring a warehouse or hospital building and leasing it back does not always qualify as a "sale." Inspect Notes on Exceptional Items for sudden gains from sale-and-leaseback deals that boost one-off profits while creating long-term rent commitments.
