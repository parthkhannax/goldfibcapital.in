---
slug: treasury-cash-yield-audit-indian-companies
title: "Treasury Cash Yield Audit for Indian Companies: Verifying Real Cash, Liens and Returns"
seo_title: "Treasury Cash Yield Audit: Verify Real Cash in India"
short: "Treasury cash yield forensic audit"
description: "Audit whether cash on Indian balance sheets is real and free using implied treasury yield, lien deposit checks, and Ind AS 7 cash interest reconciliation."
cluster: research
level: intermediate
order: 57
date: '2026-12-23'
keywords:
  - cash yield audit Indian companies
  - fake cash detection balance sheet
  - restricted cash lien deposits India
  - Ind AS 109 treasury investments audit
  - net cash Enterprise Value adjustment
  - other income treasury yield check
answer: "A treasury cash yield audit tests whether cash, bank balances, and current investments reported on an Indian balance sheet genuinely exist, earn market returns, and are freely available to shareholders. Calculate `Implied Yield = Cash Treasury Income / Avg. Cash & Liquid Investments`. Yields persistently below 4.5% to 5.5% in India flag year-end window dressing, idle current accounts, restricted escrow liens, or missing cash."
takeaways:
  - "Compare implied pre-tax treasury yield against India's benchmark liquid mutual fund and 1-year bank FD rates (typically 6.5% to 7.8% in normal rate regimes)."
  - "Always separate free cash from restricted bank balances—margin money under lien, unpaid dividend accounts, and statutory escrows cannot be deducted in Enterprise Value."
  - "Flag the classic Indian paradox of high reported cash *alongside* high-cost borrowings (e.g., 10%+ term debt while earning 4% on cash)—verify geographic trapping or liens."
  - "Match P&L treasury income (stripping unrealised Ind AS 109 MTM gains) directly against actual 'Interest Received' in the Ind AS 7 cash-flow statement."
faq:
  - q: "What is the exact formula for implied treasury cash yield?"
    a: "Implied Treasury Yield = (Interest Income on Bank Deposits & Bonds + Realised Liquid MF Gains) ÷ Average (Cash & Cash Equivalents + Other Bank Balances + Current Liquid Investments). Use the average of opening and closing balances—and check quarterly averages where available—to detect temporary March-31 cash spikes."
  - q: "What treasury yield is normal for Indian listed companies?"
    a: "In a normal Indian interest-rate environment where repo rates hover near 6% to 6.5%, well-managed corporate treasuries parked in overnight/liquid mutual funds, T-bills, and term FDs typically earn 6.2% to 7.5% pre-tax. Persistent yields below 4.5% warrant immediate investigation into window dressing, non-interest current accounts, or fictitious balances."
  - q: "Which cash balances should be excluded from 'Net Cash' in Enterprise Value?"
    a: "Exclude all items sitting in 'Other Bank Balances' or Notes restricted for use: margin money deposits pledged against bank guarantees/LCs, debt-service reserve accounts (DSRA), unclaimed dividend accounts, IPO/escrow balances, and overseas subsidiary cash trapped under repatriation limits or tax friction."
  - q: "Why does unrealised mutual fund gain distort a cash yield audit?"
    a: "Under Ind AS 109, investments classified as Fair Value Through Profit & Loss (FVTPL)—including debt and arbitrage mutual funds—recognise unrealised mark-to-market gains inside Other Income even before redemption. Separate realised cash interest from unrealised MTM swings so a bull-market equity-fund punt does not mask low-yielding bank cash."
cta:
  heading: "Want verified free-cash and treasury yield checks across your watchlist?"
  body: "Goldfib Capital separates lien-marked balances, checks Ind AS 7 cash interest, and audits liquid-investment quality to compute true Net Cash and EV."
  subject: "Treasury cash yield audit enquiry"
sources:
  - title: "Ministry of Corporate Affairs — Ind AS 7 Cash Flows & Ind AS 109 Financial Instruments"
    url: "https://www.mca.gov.in/"
  - title: "Institute of Chartered Accountants of India — Ind AS Technical Resources"
    url: "https://www.icai.org/"
  - title: "NSE India — Corporate Filings and Annual Reports"
    url: "https://www.nseindia.com/"
---

"Cash on the balance sheet" creates a comforting margin of safety—until an investor discovers that half the balance is pledged against bank guarantees, a third sits in an overseas escrow, and the remainder only appeared for three days over March 31.

In India's corporate history, **fictional or restricted cash** has wiped out billions in equity value across frauds where P&L profits never reached a real bank account. A disciplined **treasury cash yield audit** takes less than ten minutes per annual report and exposes phantom liquidity immediately.

## The treasury cash yield formula and free-cash test

Start by reconciling every cash-like line on the balance sheet—`Cash & Cash Equivalents`, `Bank Balances other than CCE`, `Current Investments`, and `Non-Current Term Deposits`—against the **Other Income** and **Ind AS 7 Cash Flow** notes.

- `Implied Cash Yield (%) = (Realised Treasury Interest & Dividend) / Avg. Total Cash & Liquid Investments × 100`
- `Free Cash for EV = Total Cash & Liquid Investments − Lien/Margin Deposits − Escrow/Unpaid Dividends − Working-Capital Cash (~2% of Sales)`

| Implied Pre-Tax Yield | Forensic Interpretation | Typical Indian Cause | Valuation Action |
| --- | --- | --- | --- |
| 6.5% – 7.8% | Normal / Verified | Liquid MFs, T-bills, corporate FDs | Deduct free cash in EV |
| 4.5% – 6.4% | Mild Drag / Check | High current-account float, low-rate FX | Inspect currency mix & notes |
| Below 4.5% | Red Flag (Verify) | Window dressing, phantom cash, non-interest | Haircut cash 50%–100% |
| Above 9.5% | Risk-Taking / ICD Alert | Credit-risk funds, ICDs, equity MTM | Strip MTM & audit counterparty |

Notice the symmetry: **too low** a yield signals missing or window-dressed cash, while **too high** a yield signals hidden credit risk inside unlisted bonds, equities, or [related-party ICDs](/blog/related-party-loans-icds-forensic-check/).

## Dissecting "headline cash" before deducting it from debt

Not every rupee sitting under Current Assets can repay lenders or pay dividends. Inspect the `Other Bank Balances` note mandated under **Companies Act 2013 Schedule III** to break headline cash into truly unrestricted liquidity versus trapped deposits.

```viz
type: donut
title: "Illustrative breakup of ₹1,000 crore reported cash & investments"
prefix: "₹"
unit: " Cr"
decimals: 0
center: "₹460 Cr"
center_sub: "truly free cash"
data:
  - ["Free liquid MFs & FDs", 460]
  - ["Margin money (BG/LC lien)", 240]
  - ["DSRA & escrow balances", 150]
  - ["Trapped overseas sub cash", 100]
  - ["Unclaimed dividend / ops", 50]
caption: "Illustrative Indian EPC/industrial company reporting ₹1,000 Cr headline cash. Only ₹460 Cr (46%) is freely available to reduce Enterprise Value; deducting the full ₹1,000 Cr understates true EV by ₹540 Cr."
```

:::example Illustrative rupee worked example: catching year-end cash window dressing
Consider an illustrative NSE mid-cap electrical company reporting **₹500 crore** average headline cash (FY25: ₹460 Cr; FY26: ₹540 Cr), zero long-term debt, and only **₹16.5 crore** of treasury interest booked in Other Income.

- `Implied Cash Yield = 16.5 / 500 = 3.3%` *(far below India's 6.8% liquid-fund benchmark)*

Reading deeper reveals two clues:
1. Actual **cash interest received** in the Ind AS 7 statement is just **₹11.0 crore** (the extra ₹5.5 Cr is accrued but uncollected).
2. Notes show ₹320 crore sits in "bank current accounts and short-term deposits placed in late March," while **Finance Costs** inexplicably total **₹22.0 crore** on working-capital overdrafts drawn heavily during the year.

At a genuine 6.8% yield, ₹500 crore should earn **₹34 crore** annually—nearly triple reported interest. That ₹17.5 crore yield gap indicates peak-versus-average cash distortion, where year-end collections briefly fill bank balances before draining back out in April.
:::

## Benchmarking corporate treasury yield against Indian instruments

Comparing a company's implied yield directly against standard Indian treasury options immediately highlights outliers—whether overly conservative (trapped cash) or aggressively reaching for yield (promoter-linked debt or equity speculation).

```viz
type: bars
title: "Illustrative pre-tax cash yield benchmark comparison in India (%)"
unit: "%"
decimals: 1
highlight:
  - "Flagged mid-cap (window dress)"
  - "Blue-chip IT treasury"
data:
  - ["Overnight / Liquid MF", 6.7]
  - ["1Y AAA Bank FD", 7.1]
  - ["Blue-chip IT treasury", 7.0]
  - ["Exporting pharma (USD mix)", 5.1]
  - ["Flagged mid-cap (window dress)", 3.3]
  - ["Aggressive co. (ICD heavy)", 11.4]
caption: "Illustrative pre-tax annualised yields. Healthy Indian corporate treasuries cluster tightly around liquid-MF and bank-FD benchmarks (6.5%–7.2%), while both extremes signal forensic items requiring note-level checks."
```

## Four Indian forensic checks inside cash and investment notes

Under **Ind AS 109**, **Ind AS 7**, and **CARO 2020**, check four specific footnotes whenever reported treasury balances exceed **15% of market cap** or **20% of total assets**. Cash verification matters most in high-margin exporters, EPC contractors, and asset-light digital firms where investors implicitly deduct balance-sheet liquidity from EV.

1. **Schedule of investments (mutual fund / bond holdings):** Verify whether "Current Investments" hold AAA liquid schemes or obscure Category-II AIFs, unquoted promoter-group NCDs, or volatile small-cap equities.
2. **Bank confirmation & auditor remarks:** Check whether the statutory auditor issued any qualification or emphasis of matter regarding unconfirmed bank balances or overseas subsidiary cash audited by small local firms.
3. **Capital-allocation discipline (cash drag):** Chronic cash hoarding earning 4.5% post-tax depresses ROE and invites value-destroying M&A—check dividend payout/buyback history via our [management governance scorecard](/blog/management-governance-scorecard-india-equities/).
4. **High-cash + high-debt paradox:** Whenever a company pays 9%–11% on ₹300+ crore borrowings while sitting on ₹300+ crore "cash," check whether the cash is genuinely unencumbered using our [debt-to-equity stress test](/blog/debt-to-equity-interest-coverage-stress-test/) and [forensic accounting checklist](/blog/forensic-accounting-checklist-indian-equities/).

:::note Check tax efficiency on treasury gains
Remember that post-April 2023 tax changes removed indexation benefits for Indian debt mutual funds, aligning corporate treasury returns closer to marginal corporate tax rates (`25.17%` under Section 115BAA). Compare *post-tax* treasury yield (`~5.1%`) against the company's marginal cost of borrowing before praising cash-rich balance sheets.
:::

## Standard treasury audit worksheet for annual report reviews

Before subtracting cash from debt in any Indian valuation model, record six concrete figures side by side in your research sheet. If any row fails reconciliation against **Ind AS 7** cash flows or **Schedule III** bank notes, apply a conservative EV haircut until management provides explicit written clarity.

- **Average balance-sheet cash + liquid investments** across opening, H1, and closing dates (catches March-31 window dressing).
- **Cash interest & dividend actually received** from Investing Cash Flows (excludes unrealised FVTPL mark-to-market noise).
- **Lien-marked & statutory balances** from Note on Other Bank Balances (BG/LC margins, DSRA, escrow, unpaid dividends).
- **Minimum operating cash buffer** estimated at ~2% of annual revenue (needed day-to-day to clear payroll and GST).
- **Entity location & repatriation tax** separating Indian parent cash from trapped foreign subsidiaries.
- **Implied yield verdict:** Verified market yield (6.5%–7.5% pre-tax), mild drag (4.5%–6.4%), or red-flag outlier (<4.5% or >9.5%).
