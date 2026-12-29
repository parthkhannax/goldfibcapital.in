---
slug: rsu-espp-foreign-dividend-taxation-india
title: 'RSU, ESPP and Foreign Dividend Taxation for Indian Residents'
seo_title: 'RSU, ESPP & Foreign Dividend Tax Rules in India (2026)'
short: RSU, ESPP and foreign dividends
description: How Indian resident employees are taxed on vested RSUs, ESPP discounts,
  foreign dividends, capital gains, DTAA credits, and Schedule FA reporting.
cluster: investor-tax
level: intermediate
order: 42
date: '2026-12-23'
keywords:
- rsu taxation india income tax act 2025
- espp tax rules india perquisite capital gain
- foreign dividend tax credit form 67 india
- schedule fa rsu reporting penalty
- us stock withholding tax 25 percent india
- foreign equity ltcg 24 months india
answer: For Indian tax residents, Restricted Stock Units (RSUs) and Employee Stock
  Purchase Plan (ESPP) discounts are taxed twice in sequence—first as salary perquisite
  at vesting or purchase, and later as capital gains on sale using the taxed fair
  market value as cost. Foreign dividends are taxed at slab rates, with US withholding
  credit claimed via Form 67 under DTAA.
takeaways:
- Vesting of RSUs and the discount portion of an ESPP are taxed immediately as salary
  perquisite at your slab rate, often with sell-to-cover withholding.
- Foreign unlisted or overseas-listed shares generally qualify as long-term capital
  assets after 24 months, taxed under Section 197 (old Section 112) without indexation.
- Foreign dividends are taxed at slab rates in India; claim Foreign Tax Credit (FTC)
  for US 25% withholding by filing Form 67 on time.
- Every vested foreign RSU, ESPP share, and overseas brokerage cash balance must be
  disclosed in Schedule FA of your Indian ITR to avoid Black Money Act penalties.
faq:
- q: Is an RSU taxed when granted or when it vests?
  a: Grant creates no immediate tax liability. Tax triggers upon vesting, when the
    fair market value (FMV) on the vesting date is added to your salary as a perquisite
    under the Income-tax Act, 2025 (and corresponding 1961 Act rules for prior years).
- q: What is the cost basis when I sell vested RSUs or ESPP shares?
  a: Your cost of acquisition for capital gains is the FMV already taxed as a salary
    perquisite at vesting (for RSUs) or purchase (for ESPP). This prevents double
    taxation on the initial value.
- q: How long must I hold US RSUs for long-term capital gains in India?
  a: Overseas-listed equity shares do not receive the 12-month Indian listed equity
    period. Generally, a holding period exceeding 24 months from the vesting or purchase
    date is required for long-term treatment. Verify current holding rules with your
    CA.
- q: Do I have to report vested RSUs in Schedule FA even if I earned zero dividends?
  a: Yes. Schedule FA requires calendar-year disclosure of peak balance, closing balance,
    and gross proceeds for foreign assets held by a resident and ordinarily resident
    (ROR) taxpayer, regardless of whether any income was generated.
cta:
  heading: Reconciling RSU vests, ESPP lots, and Form 67 credits?
  body: We prepare lot-level foreign equity trackers that align broker 1042-S statements,
    SBI TT buying rates, and Schedule FA disclosures for review by your chartered
    accountant.
  subject: RSU and Schedule FA reconciliation
sources:
- title: Income Tax Department of India — Foreign Tax Credit & ITR Rules
  url: https://www.incometaxindia.gov.in
- title: IRS — Tax Treaties and Form W-8BEN Guidance
  url: https://www.irs.gov
- title: Reserve Bank of India — LRS & Foreign Exchange Guidelines
  url: https://www.rbi.org.in
---

Indian professionals working for global technology, finance, and consulting firms frequently hold a large share of personal net worth in US-listed RSUs and ESPPs. Yet overseas equity compensation follows a dual-event tax system in India—taxed once as employment income and again as a capital asset on exit—while simultaneously triggering foreign reporting rules.

From 1 April 2026, domestic tax provisions operate under the **Income-tax Act, 2025** (with the 1961 Act governing income up to 31 March 2026). Because cross-border rules, exchange rates, and treaty procedures change, this guide is educational and not tax advice. Always verify RSU filings and Foreign Tax Credit (FTC) claims with a chartered accountant.

## The two-stage tax timeline for RSUs and ESPPs

The biggest source of confusion is treating the entire sale price of a US share as capital gain. In reality, Indian tax law splits the economic journey into two distinct events: **acquisition (perquisite)** and **exit (capital gain)**.

At vesting (for RSUs) or purchase (for ESPP), the fair market value minus any price you paid is taxed as salary perquisite. Your employer typically runs a "sell-to-cover" transaction automatically to remit Indian TDS. From that moment onward, you hold the net shares as a capital asset whose cost of acquisition equals the FMV already taxed in salary.

```viz
type: timeline
title: "Lifecycle taxation of a foreign RSU or ESPP lot"
events:
  - {when: "Grant", title: "No tax event", sub: "RSU award granted; only contractual right to future shares."}
  - {when: "Vest / Buy", title: "Salary perquisite taxed", sub: "FMV minus purchase price added to salary at slab rate; sets cost basis.", hl: true}
  - {when: "Hold", title: "Dividends & Schedule FA", sub: "US withholds 25% (with W-8BEN); report peak/closing balance in Schedule FA."}
  - {when: "≤ 24 mo", title: "Short-term capital gain", sub: "Sale within 24 months taxed at applicable slab rate."}
  - {when: "> 24 mo", title: "Long-term capital gain", sub: "Sale after 24 months taxed under Sec 197 (old Sec 112) at 12.5% plus surcharge/cess."}
caption: "Every date uses the specified SBI TT buying rate for INR conversion as prescribed under Income-tax Rules."
```

## Illustrative waterfall: vesting, holding, and selling US RSUs

Consider an **Illustrative** Indian resident employee in the 30% tax bracket (plus 4% cess, ignoring surcharge for simplicity) whose US employer vests RSUs worth ₹10.00 lakh on vesting day. Assume the employee keeps the vested shares, earns no dividend, and sells them 30 months later for ₹14.00 lakh in INR terms (so capital gain is ₹4.00 lakh).

The salary perquisite tax at vesting is ₹3.12 lakh (31.2% of ₹10.00 lakh). The subsequent long-term capital gain of ₹4.00 lakh is taxed at 12.5% plus 4% cess (13.0% effective, excluding surcharge), adding ₹0.52 lakh in tax—leaving ₹10.36 lakh net post-tax from a ₹14.00 lakh gross value.

```viz
type: waterfall
title: "Illustrative RSU payout waterfall (₹ lakh, excluding surcharge)"
prefix: "₹"
unit: " L"
decimals: 2
steps:
  - ["Gross Sale Value", 14.00]
  - ["Perquisite Tax (31.2%)", -3.12]
  - ["LTCG Tax (13.0%)", -0.52]
  - ["=Net Post-Tax Proceeds", 10.36]
caption: "Illustrative calculation using ₹10L vest FMV and ₹14L sale price after 30 months. Actual INR tax depends on exact SBI TT buying rates."
```

## Foreign dividends, W-8BEN, and Form 67 tax credits

When you hold US shares past vesting, dividends paid into your overseas brokerage account face **US withholding tax**. Submitting a valid Form W-8BEN reduces the statutory US withholding rate from 30% down to **25%** under the India–US Double Taxation Avoidance Agreement (DTAA).

In India, the gross dividend (before US tax withheld) is included under Income from Other Sources and taxed at your applicable slab rate. To avoid double taxation, claim Foreign Tax Credit (FTC) for the US tax withheld by filing **Form 67** on the income tax portal before submitting your return (or within the prescribed extended window under current rules).

| Income Component | Foreign Tax (US Example) | Indian Tax Head | Rate / Mechanism (Check Current Law) |
|---|---|---|---|
| RSU vest / ESPP discount | None (for India-only work) | Salary (Perquisite) | Slab rate; employer withholds TDS |
| US dividend (with W-8BEN) | 25% withheld (Form 1042-S) | Income from Other Sources | Slab rate; claim FTC via Form 67 |
| Capital gain (≤ 24 months) | 0% (non-US resident) | Short-Term Capital Gain | Slab rate |
| Capital gain (> 24 months) | 0% (non-US resident) | Long-Term Capital Gain | 12.5% + surcharge & cess (Sec 197 / old 112) |

::: warn Missing Schedule FA triggers severe penalties
Even when your US employer already deducted Indian TDS on RSU vesting, **Schedule FA** disclosure is strictly separate from tax payment. Resident and ordinarily resident (ROR) taxpayers must disclose every foreign brokerage account, cash balance, vested RSU, and ESPP holding on a **calendar-year basis (January–December)**—not the Indian April–March year. For a full walkthrough, read our guide to [Schedule FA foreign asset reporting in India](/blog/schedule-fa-foreign-assets-reporting-india/).
:::

## Currency conversion and compliance checklist

Small errors in currency conversion or lot matching cause most notices involving foreign equities. Indian rules require converting foreign-currency perquisites, dividends, and sale proceeds into INR using the **State Bank of India Telegraphic Transfer (TT) buying rate** on the last day of the month immediately preceding the month of the transaction—not the broker's spot rate or bank wire rate.

- **Keep broker statements by lot:** Save vest confirmation PDFs, purchase confirmations, trade confirmations, and annual Form 1042-S statements. If your broker uses FIFO (first-in, first-out) vs specific identification, ensure your Indian capital-gains working sheet matches the exact cost basis of the lots actually sold.
- **Reconcile W-8BEN expiry:** Form W-8BEN generally remains valid for three calendar years; renew it promptly so US dividend withholding does not jump back to 30%. Note that Foreign Tax Credit in India is capped at the lower of the foreign tax actually paid or the Indian tax payable on that same doubled-taxed income.
- **Check cross-border mobility:** If you worked partly in the US and partly in India during the vesting period, RSU income may need time-apportionment between countries—consult a cross-border CA so you do not overpay Indian TDS or miss treaty relief.
- **Separate dividend reinvestment plans (DRIP):** If your overseas broker automatically reinvests dividends into fractional shares, every reinvested tranche creates a brand-new purchase lot with its own date, cost basis (SBI TT buying rate), and 24-month holding-period clock, plus an updated peak balance for Schedule FA.
- **Related reading:** Compare domestic equity rates in [equity LTCG and STCG tax rules in India for 2026](/blog/equity-ltcg-stcg-tax-rules-india-2026/) and review mapped references in [Income-tax Act 2025 section numbers for investors](/blog/income-tax-act-2025-section-numbers-investors/).

Tax rules, DTAA procedures, and reporting thresholds evolve frequently. Always have a qualified chartered accountant verify your Form 67, Schedule FSI, Schedule TR, and Schedule FA filings.
