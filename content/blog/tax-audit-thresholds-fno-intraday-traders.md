---
slug: tax-audit-thresholds-fno-intraday-traders
title: 'Tax Audit Thresholds for F&O and Intraday Traders in India'
seo_title: 'Tax Audit Rules & Turnover for F&O, Intraday Traders'
short: Tax audit thresholds for F&O traders
description: How to compute F&O and intraday trading turnover under ICAI guidance,
  when tax audit triggers at ₹10 crore digital limits, and loss carry-forward rules.
cluster: investor-tax
level: intermediate
order: 46
date: '2026-12-23'
keywords:
- f&o trading turnover calculation icai
- tax audit limit 10 crore f&o traders
- intraday equity speculative business tax
- income tax act 2025 tax audit
- section 44ab digital transactions 95 percent
- f&o loss carry forward 8 years india
answer: Futures and options (F&O) trades are treated as non-speculative business income,
  while intraday equity trades are speculative. Turnover is calculated as the sum
  of absolute profits and losses (plus option premium received on sales). Because
  exchange trades are digital, tax audit under the Income-tax Act, 2025 (old Section
  44AB) generally applies above ₹10 crore turnover, unless presumptive taxation rules
  trigger an audit.
takeaways:
- F&O turnover is NOT contract value—under ICAI guidance, it is the sum of absolute
  values of positive and negative differences per trade (plus option premiums where
  applicable).
- Because over 95% of exchange-settled trading receipts and payments are digital,
  the headline tax audit threshold is typically ₹10 crore rather than ₹1 crore.
- Trading losses—even below the audit threshold—can only be carried forward (8 years
  for F&O; 4 years for intraday) if your ITR is filed on or before the due date.
- Claiming profit below 6% presumptive margins may still trigger a tax audit if total
  income exceeds the basic exemption limit; verify current wording with a CA.
faq:
- q: Is F&O contract value counted toward tax audit turnover?
  a: No. Buying or selling a futures contract worth ₹10 lakh and closing it for a
    ₹5,000 profit adds only ₹5,000 to F&O turnover, not ₹10 lakh or ₹20 lakh.
- q: What is the difference between F&O losses and intraday equity losses?
  a: F&O is non-speculative business income, so losses can offset other business income
    and carry forward for 8 years. Intraday equity is speculative business income,
    so losses can only offset speculative profits and carry forward for 4 years.
- q: Do I need a tax audit if I have an F&O loss and ₹1.5 crore turnover?
  a: Usually no if your cash receipts/payments are under 5% and your total income
    is below the basic exemption limit, OR if you are not opting out of an earlier
    presumptive declaration. Because audit triggers on loss cases are nuanced, always
    confirm with a chartered accountant.
- q: Which ITR form applies to F&O traders?
  a: Individuals reporting business income from F&O or intraday trading typically file
    ITR-3 (or ITR-4 if validly using presumptive taxation without capital gains/brought-forward
    losses). Verify current return forms for tax year 2026-27.
cta:
  heading: Reconciling broker P&L, absolute turnover, and audit triggers?
  body: We help active traders consolidate multi-broker contract notes into clean F&O
    and intraday turnover schedules ready for review by your chartered accountant.
  subject: F&O turnover reconciliation
sources:
- title: Income Tax Department of India — Tax Audit Provisions
  url: https://www.incometaxindia.gov.in
- title: Press Information Bureau — Income-tax Act, 2025 Overview
  url: https://www.pib.gov.in
---

Active retail and proprietary traders frequently discover that their tax filing obligations look very different from delivery equity investors. Futures and options (F&O) trading is classified as **non-speculative business income**, while intraday equity trading is **speculative business income**—meaning business turnover, expense deductions, and tax audit rules apply even if you trade from a single laptop.

From 1 April 2026, tax audit provisions sit under the **Income-tax Act, 2025** (replacing the 1961 Act, including the familiar **Section 44AB** threshold and **Section 44AD** presumptive rules). Because ICAI guidance notes and statutory provisions update periodically, always confirm your audit status with a chartered accountant—this article is educational, not tax advice.

## How F&O and intraday turnover is calculated

Brokerage contract notes often show "notional turnover" running into tens of crores—a number that panics first-time traders. For **income tax audit purposes**, the Institute of Chartered Accountants of India (ICAI) Guidance Note specifies a completely different method based on **absolute profit and loss** (favourable plus unfavourable differences).

```viz
type: columns
title: "Illustrative turnover: Notional vs Tax Audit method (5 F&O trades)"
prefix: "₹"
unit: " L"
decimals: 2
data:
  - ["Notional Value (Wrong)", 85.00]
  - ["Sum of Abs. P&L (ICAI)", 1.35]
  - ["Net Realised Profit", 0.45]
highlight: ["Sum of Abs. P&L (ICAI)"]
caption: "Illustrative example: 5 trades with ₹85L notional value, profits of +₹90k and losses of -₹45k produce ₹1.35L tax turnover, not ₹85L."
```

In this **Illustrative** set of five trades—say gains of ₹30,000, ₹40,000, and ₹20,000, plus losses of ₹25,000 and ₹20,000:
- **Net taxable profit** = ₹90,000 − ₹45,000 = **₹45,000**.
- **Tax audit turnover (absolute sum)** = ₹30,000 + ₹40,000 + ₹20,000 + ₹25,000 + ₹20,000 = **₹1,35,000**.
- For options trading, ensure you confirm with your CA whether your broker report adds **premium received on sold options** separately under the current ICAI guidance note.

## Decision flow: Does a tax audit trigger?

Because stock-exchange trades settle electronically through clearing corporations, almost every active trader satisfies the **95% digital transaction condition** (cash receipts ≤5% and cash payments ≤5%). That lifts the standard headline turnover limit from ₹1 crore to **₹10 crore**.

```viz
type: flow
title: "Tax audit check for F&O and intraday traders"
steps:
  - title: "Compute absolute turnover"
    sub: "Sum absolute profits and losses separately for F&O (non-speculative) and intraday equity (speculative)."
    tag: "Step 1"
  - title: "Check digital transaction ratio"
    sub: "If cash receipts and cash payments are each ≤ 5% of total, the ₹10 crore threshold applies (else ₹1 crore)."
    tag: "Step 2"
  - title: "Test presumptive opt-out trap (old 44AD/44AB)"
    sub: "If previously using presumptive taxation and opting out within 5 years while income exceeds basic exemption, audit can trigger."
    tag: "Step 3"
  - title: "Check return filing due date"
    sub: "Non-audit ITRs are typically due 31 July; tax audit reports are typically due 30 September (ITR 31 October)."
    tag: "Step 4"
caption: "Always verify loss-year audit requirements with a chartered accountant before skipping an audit."
```

## Comparing delivery equity, intraday, and F&O taxation

| Trading Segment | Tax Classification | Turnover Formula | Loss Carry-Forward | Offset Allowed Against |
|---|---|---|---|---|
| Delivery equity (STT paid) | Capital Gains (STCG / LTCG) | Not applicable (sale value reported) | 8 years (Sec 111 / old 74) | Capital gains only (LTCL vs LTCG) |
| Intraday equity | Speculative Business | Sum of absolute P&L | 4 years (Sec 113 / old 73) | Speculative profit only |
| Equity & index F&O | Non-Speculative Business | Sum of absolute P&L (per ICAI note) | 8 years (Sec 112 / old 72) | Business income (not salary) |

::: warn Never miss the due date in a loss year
Even if you owe ₹0 tax because you incurred a net F&O loss of ₹5 lakh, **you lose the right to carry that loss forward** if you file your return late. Timely filing on or before the statutory due date preserves your 8-year non-speculative (or 4-year speculative) loss shield.
:::

## Expenses traders can legitimately claim

Unlike delivery equity investors—who cannot deduct internet bills or software subscriptions from capital gains—traders declaring business income under ITR-3 can deduct **wholly and exclusively business-related expenses**. Maintaining clean bank trails and preserving tax invoices against every deduction is essential, particularly if an assessment notice requests supporting schedules.

- **Direct trading costs:** Brokerage, exchange transaction charges, GST on brokerage, SEBI turnover fees, stamp duty, and Securities Transaction Tax (STT) paid on F&O or intraday trades. (Note that STT on delivery capital gains is never deductible, whereas STT on business F&O trades is an allowable business expense.)
- **Technology and data feeds:** Real-time market data feeds, charting software subscriptions, algorithmic execution APIs, dedicated broadband/phone bills, and depreciation on laptops, monitors, or servers.
- **Professional and workspace costs:** Reasonable accounting, advisory, and tax audit fees supported by invoices, plus pro-rata electricity or co-working desk rent where genuinely tied to trading operations.

### Common reconciliation mistakes before filing

Most notices involving retail F&O traders arise from mismatched broker summaries rather than aggressive tax positions. Before handing files to your chartered accountant, verify three basic items across **every broker account** linked to your PAN—including dormant accounts opened for promotional IPOs or secondary strategies.

1. **Do not net across segments:** Keep F&O (non-speculative) turnover and intraday equity (speculative) turnover in separate buckets. Never merge delivery equity sales into business turnover unless you formally classify your entire portfolio as stock-in-trade.
2. **Reconcile corporate actions and physical settlement:** Stock futures or options settled via physical delivery create both derivative and equity-delivery legs; ensure your contract-note parser does not double-count the same value.
3. **Check quarterly advance tax:** Profitable traders must pay quarterly instalments just like any other business—review [advance tax calendar and interest penalty math](/blog/advance-tax-calendar-interest-penalty-math/) to avoid 1% monthly interest leakage.
4. **Maintain books of account:** Even below the ₹10 crore audit limit, maintain a basic P&L statement, balance sheet, and capital account whenever business income or turnover exceeds statutory thresholds.

Keep separate ledgers for delivery investments versus F&O trading so tax officers do not reclassify long-term investments as business stock-in-trade. If you trade across multiple family PANs—such as a spouse account or an HUF—remember that turnover and audit thresholds are tested separately for **each taxable entity**, while intra-family funding remains subject to clubbing rules. For related guides, read [equity LTCG and STCG tax rules in India for 2026](/blog/equity-ltcg-stcg-tax-rules-india-2026/) and [Income-tax Act 2025 section numbers for investors](/blog/income-tax-act-2025-section-numbers-investors/). Always confirm audit applicability, ICAI option-turnover rules, and filing deadlines with a qualified chartered accountant.
