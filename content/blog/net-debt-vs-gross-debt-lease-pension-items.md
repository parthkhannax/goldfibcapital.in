---
slug: net-debt-vs-gross-debt-lease-pension-items
title: "Net Debt vs Gross Debt: Lease Liabilities, Pensions, and Debt-Like Items"
seo_title: "Net Debt vs Gross Debt: Leases & Pensions Guide (India)"
short: "Net debt vs gross debt items"
description: "Audit true economic debt for Indian companies: gross vs net debt formulas, Ind AS 116 leases, Ind AS 19 defined-benefit deficits, and creditor guarantees."
cluster: research
level: intermediate
order: 67
date: '2026-12-23'
keywords:
  - net debt vs gross debt India
  - Ind AS 116 lease liabilities debt
  - Ind AS 19 pension liability debt
  - debt-like items enterprise value
  - off-balance-sheet debt India
  - restricted cash net debt
answer: "Gross debt totals all interest-bearing financial obligations on the balance sheet, while net debt subtracts unrestricted cash and liquid current investments. Under institutional equity research standards, net debt must also be adjusted for debt-like items including Ind AS 116 lease liabilities, unfunded Ind AS 19 pension obligations, acceptances, and factored receivables to reveal true leverage."
takeaways:
  - "Headline gross debt on screeners frequently misses current maturities of long-term debt, lease liabilities, and interest-bearing vendor acceptances."
  - "Unfunded defined-benefit gratuity and pension deficits under Ind AS 19 represent legally enforceable future cash outflows equivalent to unsecured debt."
  - "Supplier credit extensions through letters of credit (acceptances) above normal payable terms behave like hidden short-term working-capital borrowings."
  - "Stress-test gross debt separately from net debt: if cash is trapped inside overseas subsidiaries or pledged deposits, it cannot pay down domestic debt."
faq:
  - q: "Why should analysts track gross debt even when net debt is low?"
    a: "Cash and debt rarely sit in the same legal entity or currency. An Indian parent may hold ₹1,500 crore in an overseas subsidiary facing withholding taxes or capital controls while carrying ₹1,400 crore of domestic term loans due within 12 months. Net debt looks harmless at −₹100 crore, yet refinancing risk remains real."
  - q: "Are supplier acceptances and bill discounting part of debt?"
    a: "Yes, economically. When a company asks a bank to pay its supplier early while extending its own payment window to 180–270 days, those 'acceptances' or 'channel financing' balances replace trade payables with bank credit. Under revised Schedule III disclosures, check the Trade Payables and Borrowings footnotes carefully."
  - q: "How should unfunded gratuity or pension obligations be treated?"
    a: "Under Ind AS 19, calculate the net defined-benefit obligation (present value of obligation minus fair value of plan assets). If plan assets fall short of the actuarial liability, treat the after-tax unfunded deficit as a debt-like claim in enterprise value and leverage ratios."
  - q: "Do corporate guarantees for subsidiaries belong in consolidated net debt?"
    a: "No, if the subsidiary is already fully consolidated (its debt is already inside consolidated borrowings). However, guarantees given to unconsolidated joint ventures, associates, or promoter-group entities are off-balance-sheet contingent liabilities that analysts must assess for probability of invocation."
cta:
  heading: "Need forensic debt-like adjustments across Indian balance sheets?"
  body: "Goldfib parses Ind AS Schedule III borrowings, Ind AS 116 leases, acceptances, gratuity deficits, and contingent guarantees into clean credit-adjusted net debt tables."
  subject: "Net debt forensic audit enquiry"
sources:
  - title: "ICAI — Ind AS 116 Leases Accounting Standard"
    url: "https://www.icai.org/"
  - title: "ICAI — Ind AS 19 Employee Benefits (Defined Benefit Plans)"
    url: "https://www.icai.org/"
  - title: "MCA — Schedule III Division II Ind AS Disclosures"
    url: "https://www.mca.gov.in/"
---

A company bragging about being "virtually debt-free" on a net-debt basis can still face acute solvency stress when debt-like claims sit outside the headline **Borrowings** line. For institutional research in India, separating **gross debt**, **net debt**, and **adjusted economic debt** requires reading five specific footnotes in the annual report.

## Standard formulas: gross debt vs economic net debt

Headline balance-sheet borrowings capture only explicit loans, bonds, commercial paper, and bank overdrafts. Institutional analysts widen the lens to **economic net debt** so leveraged leases, vendor financing, and employee benefit deficits cannot hide below the surface.

```text
Gross Debt        = Long-Term Borrowings + Short-Term Borrowings + Current Maturities
Economic Debt     = Gross Debt + Ind AS 116 Lease Liabilities + Unfunded Gratuity/Pension
                    + Interest-Bearing Acceptances / Bill Discounting
Unrestricted Cash = Cash & Cash Equivalents + Liquid Current Investments − Restricted Cash
Adjusted Net Debt = Economic Debt − Unrestricted Cash
```

Note the distinction on **unfunded gratuity or pension deficits**: because payments to employees are tax-deductible when funded or paid, many practitioners add the deficit on an **after-tax basis** when computing EV, while rating agencies often keep it pre-tax for worst-case liquidation coverage.

## Worked ₹ crore illustrative debt audit

Consider an **illustrative** Indian consumer durables manufacturer claiming "₹200 crore net cash" in its investor presentation by taking ₹600 crore of reported term loans minus ₹800 crore of total cash and bank balances. Reading the **Ind AS Notes to Accounts** reveals a completely different capital structure.

| Debt / Cash Component | Where Found in Annual Report | Reported (₹ Cr) | Adjusted (₹ Cr) | Notes |
| --- | --- | ---: | ---: | --- |
| Term loans & CC limits | Balance Sheet Borrowings + Note | 600 | 600 | Core funded gross debt |
| Ind AS 116 lease liabilities | Current + Non-Current Leases Note | — | 340 | Warehouses & retail showrooms |
| Bank-backed acceptances | Trade Payables footnote | — | 260 | 180-day LC-backed vendor credit |
| Unfunded gratuity deficit (after tax) | Ind AS 19 Employee Benefits Note | — | 90 | Present value minus plan assets |
| **Total Economic Gross Debt** | **Sum of funded + debt-like claims** | **600** | **1,290** | **2.15× higher than headline** |
| Less: Cash & liquid MFs | Cash & Current Investments | (800) | (800) | Headline balance |
| Add back: Pledged LC / FD margin | Restricted Bank Balance footnote | — | 210 | Encumbered, unavailable |
| **Adjusted Net Debt / (Cash)** | **True economic net position** | **(200)** | **700** | **₹900 Cr negative swing** |

```viz
type: waterfall
title: "Illustrative swing from headline net cash to adjusted net debt (₹ crore)"
unit: " Cr"
prefix: "₹"
decimals: 0
steps:
  - ["=Headline Net", 0]
  - ["Headline Cash", -200]
  - ["Ind AS 116", 340]
  - ["Acceptances", 260]
  - ["Gratuity Gap", 90]
  - ["Pledged Cash", 210]
  - ["=Adj. Net Debt", 0]
caption: "Illustrative ₹900 Cr swing. What presents optically as ₹200 Cr of net cash converts into ₹700 Cr of adjusted economic net debt once leases, vendor acceptances, gratuity deficits, and pledged bank deposits are recognised."
```

:::note Check Trade Payables vs Borrowings for acceptances
Indian companies sometimes classify LC-backed supplier acceptances inside Trade Payables rather than Short-Term Borrowings. If Days Payable Outstanding (DPO) suddenly jumps from 55 to 120 days alongside rising finance charges, check the Trade Payables footnote for "acceptances" or "reverse factoring" lines.
:::

## How debt-like items break down across corporate risk

Not every debt-like obligation carries identical refinancing risk. A **10-year store lease** can often be exited with break penalties, whereas **bank-backed acceptances** roll every 90–180 days and evaporate immediately if a credit rating drops. Categorising obligations by legal urgency helps assess balance-sheet resilience accurately.

```viz
type: donut
title: "Illustrative composition of adjusted economic gross debt (₹1,290 Cr)"
unit: " Cr"
prefix: "₹"
decimals: 0
center: "₹1,290 Cr"
center_sub: "Economic Debt"
data:
  - ["Term loans & CC limits", 600]
  - ["Ind AS 116 lease liabilities", 340]
  - ["LC-backed acceptances", 260]
  - ["Unfunded gratuity (after tax)", 90]
caption: "Illustrative debt composition. Less than half (47%) of economic obligations sit inside headline Borrowings; 53% stem from operating leases, vendor financing, and employee benefit deficits."
```

:::warn Contingent guarantees outside the consolidation perimeter
Always cross-check **Note on Contingent Liabilities and Commitments** for corporate guarantees extended to unconsolidated joint ventures or promoter-group entities. Those guarantees do not appear in consolidated net debt, yet can crystallise instantaneously during a downturn. Pair this check with [auditor CARO 2020 red flags](/blog/auditor-caro-report-red-flags-checklist-india/).
:::

## Integrating adjusted net debt into valuation

Use **adjusted economic net debt** consistently across both your credit-coverage ratios (`Adjusted Net Debt / EBITDA` and `EBIT / Total Interest + Lease Finance Cost`) and equity valuation (`EV = Market Cap + Adjusted Net Debt + Minority Interest`). When you include Ind AS 116 lease liabilities inside EV, make sure the denominator reflects full EBITDA (before lease rent) rather than pre-116 EBITDA—otherwise you penalise leasing retailers twice.

A practical **five-point Ind AS footnote checklist** catches over 90% of hidden leverage before it reaches an investment committee memo:
- **Borrowings Note**: add long-term debt, short-term cash credit, commercial paper, and current maturities of long-term debt (often shown separately under other financial liabilities).
- **Lease Liabilities Note (Ind AS 116)**: sum both current and non-current lease liabilities; check the weighted-average incremental borrowing rate footnote for plausibility.
- **Trade Payables & Acceptances Note**: identify LC-backed bills payable, channel financing, or supplier credit extensions beyond normal industry terms.
- **Employee Benefits Note (Ind AS 19)**: calculate present value of defined-benefit obligation minus fair value of plan assets for gratuity, pension, and leave encashment; apply `(1 − tax rate)` for enterprise-value adjustments.
- **Cash & Bank Balances Note**: exclude fixed deposits marked under lien, DSRA accounts, margin money, unclaimed dividends, and cash held in restricted escrow accounts.

Review the complete EV bridge in [EV vs market cap adjustments](/blog/ev-vs-market-cap-debt-cash-adjustments/), inspect how capital structure amplifies earnings volatility in [operating vs financial leverage math](/blog/operating-leverage-vs-financial-leverage-math/), and verify lender covenants directly inside the Notes to Accounts before trusting any headline "debt-free" label.
