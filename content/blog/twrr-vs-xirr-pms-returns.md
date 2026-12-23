---
slug: twrr-vs-xirr-pms-returns
title: 'TWRR vs XIRR: Why Your PMS Return and Your Own Return Differ'
seo_title: 'TWRR vs XIRR: Reading Your PMS Return Correctly'
short: TWRR vs XIRR for PMS clients
description: 'TWRR vs XIRR with a worked ₹ example: how a portfolio manager can report 8% in a year when
  the client lost money, and which number to use for each question.'
cluster: family-office
level: beginner
order: 3
date: '2026-12-23'
keywords:
- twrr vs xirr
- pms returns calculation
- time weighted rate of return india
- xirr portfolio
- how to read pms performance
- money weighted return
answer: TWRR removes the effect of money you add or withdraw, so it measures the manager. XIRR includes
  the timing of your cash flows, so it measures your own result. In our example the manager earns a TWRR
  of 8% while the client has an XIRR of about -1.3%. Both are correct.
takeaways:
- Use TWRR to compare one manager with another or with an index.
- Use XIRR to see what your own money earned.
- A large gap between them means the timing of your deposits or withdrawals mattered.
- Ask for both numbers, after fees, for the same dates.
faq:
- q: Is TWRR or XIRR better for a PMS?
  a: They answer different questions. TWRR is better for judging the manager, who does not control when
    you add money. XIRR is better for judging your own outcome.
- q: Why is my XIRR lower than the PMS return?
  a: Usually because you added money before a weak period or withdrew before a strong one. Fees can add
    to the gap if the published return is before fees and yours is after.
- q: How do I calculate XIRR?
  a: List every deposit as a negative number and every withdrawal as a positive number, with dates. Add
    the current value as a final positive number. Then use the XIRR function in Excel or Google Sheets.
cta:
  heading: Want one return number you can trust across managers?
  body: We build a monthly report that calculates TWRR and XIRR from your own statements, on the same
    dates and after fees.
  subject: Portfolio return reporting
sources:
- title: SEBI (Portfolio Managers) Regulations, 2026 explained, CorpLawUpdates
  url: https://www.corplawupdates.in/updates/sebi-portfolio-managers-regulations-2026-pms-prim
---

A portfolio manager reports a return of 8% for the year. You check your account and you have less money than you put in. Nobody has made a mistake.

The manager used the time-weighted rate of return, or TWRR. You are thinking about your own money, which is closer to XIRR.

## A worked example

You start the year with ₹100 lakh.

- **January to June:** the portfolio rises 20%, to ₹120 lakh.
- **1 July:** you are pleased, so you add ₹100 lakh. The account is now ₹220 lakh.
- **July to December:** the portfolio falls 10%, to ₹198 lakh.

You put in ₹200 lakh and have ₹198 lakh. You lost ₹2 lakh.

```viz
type: columns
title: "Same account, same year"
data:
  - ["Manager's TWRR", 8.0]
  - ["Your XIRR", -1.3]
unit: "%"
decimals: 1
caption: "Worked example: ₹100 lakh at the start, +20%, ₹100 lakh added mid-year, then -10%."
```

**TWRR** links the two periods and ignores how much money was there:

(1 + 20%) × (1 − 10%) − 1 = **8%**

**XIRR** finds the single yearly rate that turns your deposits into ₹198 lakh. With ₹100 lakh invested for a full year and ₹100 lakh for half a year, that rate is about **−1.3%**.

More of your money was in the account during the bad half. TWRR leaves that out because the manager did not choose the date of your deposit.

## Which number answers which question

| Your question | Use |
|---|---|
| Did this manager beat the index? | TWRR |
| Is manager A better than manager B? | TWRR, same dates, after fees |
| What did my family's money earn? | XIRR |
| Was adding money in July a good decision? | Compare XIRR with TWRR |
| How did a private equity fund do? | IRR, because the fund controls the cash flows |

The last row surprises people. In a private fund, the manager decides when to call and return money. Its timing is part of its skill, so IRR is a fair measure. See [how to assess a VC or PE fund](/blog/family-office-lp-due-diligence-vc-pe/).

## Four ways the comparison goes wrong

**Different dates.** A return "since inception" for one manager may start at a market low, and for another at a high. Use the same start and end dates.

**Before and after fees.** Ask whether the figure is after the fixed fee, the performance fee and expenses. [Fee structure](/blog/pms-fixed-fee-vs-performance-fee-india/) can change the ranking.

**The model portfolio.** Some presentations show a strategy or a composite, not your account. Ask for your account.

**Short periods made annual.** XIRR gives a yearly rate. A 5% gain in one month becomes roughly 80% a year, which tells you very little. For periods under a year, use the simple return.

## How to calculate both in a spreadsheet

```viz
type: flow
title: "From statement to two return figures"
steps:
  - {title: "List the cash flows", sub: "Date and amount of every deposit and withdrawal. Fees paid from outside the account count as deposits."}
  - {title: "Get the value on each date", sub: "You need the portfolio value just before every deposit or withdrawal."}
  - {title: "TWRR", sub: "Calculate the return for each gap between cash flows, then multiply (1 + return) across all of them and subtract 1."}
  - {title: "XIRR", sub: "Deposits negative, withdrawals positive, closing value positive. Use =XIRR(values, dates)."}
  - {title: "Explain the gap", sub: "If the two differ by more than a point or two, write one line on which cash flow caused it."}
caption: "TWRR needs valuations on cash flow dates. If you only have month-end values, the result is an approximation."
```

## What to ask your manager for

Ask for one page each quarter with TWRR after fees, XIRR after fees, the benchmark return for the same dates, and the list of cash flows used. SEBI's new [portfolio manager regulations](/blog/sebi-portfolio-managers-regulations-2026-pms-investors/) require discretionary managers to publish three years of time-weighted returns in the disclosure document. Your own XIRR is something you usually have to ask for or calculate.

If you use several managers, put them in the same table with the same dates. Our [monthly family office report template](/blog/family-office-monthly-report-template/) has a layout for this.
