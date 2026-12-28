---
slug: ev-to-fcf-yield-valuation-framework
title: "EV/FCF Yield Framework for Indian Equities: True Cash Returns Beyond P/E and EBITDA"
seo_title: "EV/FCF Yield Valuation Guide for Indian Equities"
short: "EV/FCF yield valuation framework"
description: "Compute true EV/FCF yield in India: split maintenance vs growth capex, adjust Ind AS 116 leases, and benchmark cash returns against 10Y G-Sec yields."
cluster: research
level: intermediate
order: 49
date: '2026-12-23'
keywords:
  - EV to FCF yield India
  - free cash flow yield valuation formula
  - maintenance vs growth capex India
  - Ind AS 116 FCF lease adjustment
  - Indian equity cash yield vs G-Sec
  - EV to FCF vs PE ratio India
answer: "EV/FCF yield divides unlevered Free Cash Flow by Enterprise Value, expressing the annual pre-debt cash return an acquirer earns on the entire business. Unlike P/E or EV/EBITDA, it penalises working-capital bloat and maintenance capex automatically. For Indian equities, compare normalised FCF yield against the 10-year G-Sec yield minus expected long-term cash-flow growth."
takeaways:
  - "Use unlevered FCF in the numerator whenever Enterprise Value is in the denominator; never mix post-interest FCFE with EV."
  - "Subtract principal lease repayments under Ind AS 116 from operating cash flow—otherwise leased retailers print artificially inflated FCF yields."
  - "Separate maintenance capex from growth capex so rapid capacity expansion does not make a high-ROIC Indian compounder look temporarily cash-poor."
  - "Benchmark FCF yield against the 10-year Indian G-Sec yield: a 5%+ yield growing at 12% annually beats risk-free bonds decisively on a five-year horizon."
faq:
  - q: "What is the exact formula for EV/FCF yield?"
    a: "Unlevered EV/FCF Yield = Free Cash Flow to the Firm (FCFF) / Enterprise Value, where FCFF = Operating Cash Flow + Post-Tax Interest Expense − Lease Principal Repayments (if leases are inside EV, treat consistently) − Maintenance & Committed Capex. Many practitioners also check Levered FCF Yield = (OCF − Capex − Lease Payments) / Market Cap as a shareholder-cash screen."
  - q: "Why should Indian analysts adjust OCF for Ind AS 116 lease payments?"
    a: "Under Ind AS 116, lease rent payments moved out of Operating Cash Flow into Financing Cash Flow (principal plus sometimes interest). Failing to deduct lease repayments from OCF overstates Free Cash Flow for Indian retail, cinema, diagnostic, and QSR chains by 20% to 50%, producing deceptive double-digit FCF yields."
  - q: "What is considered a strong FCF yield in Indian equities?"
    a: "Context depends on growth and interest rates. With India's 10-year G-Sec around 6.5% to 7.5%, a mature low-growth business needs 7% to 9%+ FCF yield to compensate for equity risk, whereas a clean compounder growing FCF at 15% to 18% annually can be attractive even at 3.5% to 5.0% starting FCF yield."
  - q: "How do you estimate maintenance capex from an Indian annual report?"
    a: "Start with annual depreciation and amortisation (excluding Ind AS 116 right-of-use asset depreciation), cross-check management commentary on debottlenecking or replacement spend in the investor presentation, and inspect the 3-to-5-year trend in gross block versus revenue. Use the conservative upper bound if management refuses to split growth and maintenance capex."
cta:
  heading: "Want Ind AS 116-adjusted FCF yield rankings for your portfolio?"
  body: "Goldfib Capital separates maintenance from growth capex, adjusts lease cash outflows, and calculates true EV/FCF yields across NSE-listed mid- and large-caps."
  subject: "EV/FCF yield screening enquiry"
sources:
  - title: "CFA Institute — Free Cash Flow Valuation"
    url: "https://www.cfainstitute.org/"
  - title: "Ministry of Corporate Affairs — Ind AS 7 Statement of Cash Flows & Ind AS 116"
    url: "https://www.mca.gov.in/"
  - title: "NSE India — Corporate Filings and Annual Reports"
    url: "https://www.nseindia.com/"
---

Accounting earnings tell you what a business *booked*; Free Cash Flow (FCF) tells you what remained in the bank after keeping the lights on, collecting receivables, and replacing worn-out machinery. Pairing FCF with Enterprise Value via **EV/FCF yield** gives Indian equity allocators the cleanest bridge between operating fundamentals and bond-like return math.

Yet headline screener FCF numbers in India frequently break under **Ind AS 116** lease accounting, lumpy greenfield capex, and one-time working-capital releases. This framework standardises the formula and demonstrates how to separate durable cash compounders from temporary FCF spikes.

## EV/FCF yield formula and numerator-denominator consistency

Enterprise Value captures both debt and equity claims on the business, so its cash-flow numerator must represent cash available *before* paying lenders or equity holders—or, for a quick equity-holder check, pair levered FCF strictly with Market Cap. Mixing the two creates silent valuation errors in leveraged firms.

- `EV/FCF Yield (%) = (FCFF / Enterprise Value) × 100`
- `FCFF = OCF + Interest Paid × (1 − Tax Rate) − Lease Outflows − Maintenance/Total Capex`
- `Equity FCF Yield (%) = (OCF − Lease Principal − Total Capex) / Market Cap`

| Metric | Numerator | Denominator | Best Use Case | Primary Trap in India |
| --- | --- | --- | --- | --- |
| EV/FCF Yield (total) | Unlevered FCF (after total capex) | Enterprise Value | Mature cash cows, IT, FMCG | Penalises high-ROIC expansion capex |
| EV/Owner Earnings Yield | Unlevered FCF (after maint. capex) | Enterprise Value | Capital-heavy industrials, telecom | Management understates maint. capex |
| Levered FCF Yield | OCF − Capex − Lease Principal | Market Cap | Low-debt shareholder cash return | Overstates yield if debt matures soon |
| Dividend + Buyback Yield | Actual cash paid to shareholders | Market Cap | PSU / IT capital-return screens | Ignores debt-funded payouts |

To double-check whether operating profit actually converts into cash before capex, pair this framework with our [OCF-to-EBITDA conversion guide](/blog/ocf-to-ebitda-conversion-quality-indian-stocks/).

## From reported EBITDA to true owner FCF: rupee bridge

Headline EBITDA routinely looks generous compared with real cash arriving in shareholders' pockets. Cash taxes, working-capital absorption (common in fast-growing B2B manufacturing and EPC), Ind AS 116 lease cash outflows, and recurring plant replacement can consume half or more of operating profit.

```viz
type: waterfall
title: "Illustrative FY26 bridge from reported EBITDA to true unlevered FCF (₹ crore)"
steps:
  - ["EBITDA", 1200]
  - ["Cash taxes", -240]
  - ["WC build", -130]
  - ["Lease outflow", -110]
  - ["Maint. capex", -180]
  - ["Growth capex", -160]
  - ["=Unlevered FCF", 0]
prefix: "₹"
unit: " Cr"
decimals: 0
caption: "Illustrative Indian specialty consumer-industrial company (₹8,000 crore EV). Out of ₹1,200 crore EBITDA, true FCF after all capex is ₹380 crore (4.8% EV/FCF yield), while Owner Earnings before growth capex is ₹540 crore (6.8% yield)."
```

:::example Illustrative rupee worked example: 4.8% headline FCF yield vs 6.8% owner yield
Take the illustrative **₹8,000 crore EV** company above (**₹7,400 crore** market cap, **₹600 crore** net debt excluding leases, **₹1,200 crore** reported EBITDA—screening at a tempting **6.7x EV/EBITDA**).

After paying ₹240 crore in cash taxes, funding ₹130 crore of incremental receivables and inventory, disbursing ₹110 crore in Ind AS 116 lease payments, and spending ₹180 crore on maintenance capex, **owner-earnings cash flow is ₹540 crore (6.8% EV yield)**. Deducting ₹160 crore of optional greenfield growth capex (earning 22% incremental ROIC) drops total unlevered FCF to **₹380 crore (4.8% EV/FCF yield)**. Notice how ignoring leases and taxes would have produced a misleadingly high double-digit "cash yield."
:::

## Benchmarking FCF yield against India's G-Sec yield and growth

An equity FCF yield never exists in a vacuum—it competes directly against risk-free Indian sovereign debt over multi-year compounding windows. Think of **total expected equity return** conservatively as `Starting EV/FCF Yield + Sustainable FCF Growth Rate` assuming your exit valuation multiple stays flat across the entire holding period.

A utility yielding 7.5% FCF while growing 3% offers ~10.5% implied return—modest spread over a 7.0% 10-year G-Sec. Conversely, a capital-light franchise yielding 4.0% FCF that compounds cash flows at 14% annually offers ~18% implied return if held over a full cycle.

```viz
type: columns
title: "Illustrative implied 5-year total return vs Indian 10Y G-Sec (%)"
unit: "%"
decimals: 1
highlight:
  - "Compounder (4% + 14%)"
  - "10Y G-Sec benchmark"
data:
  - ["10Y G-Sec benchmark", 7.0]
  - ["Value trap (9% - 1%)", 8.0]
  - ["Mature cow (7% + 4%)", 11.0]
  - ["GARP peer (5% + 10%)", 15.0]
  - ["Compounder (4% + 14%)", 18.0]
caption: "Illustrative steady-state return comparison (Starting FCF Yield + Sustainable FCF Growth, flat exit multiple). High starting FCF yield fails when underlying business cash flows stagnate or erode."
```

## Forensic red flags in Indian cash flow statements

Under **Ind AS 7** (Statement of Cash Flows), Indian listed companies retain important classification flexibility around interest received, supplier financing, and capitalised expenditure that can temporarily flatter Free Cash Flow. Inspect four recurring footnote lines before trusting any headline yield screened from aggregator feeds or broker summaries.

- **Supplier bill discounting / reverse factoring:** Stretching payable days by shifting supplier invoices onto bank factoring lines boosts single-year OCF temporarily; reverse abnormal payable spikes over a three-year cumulative window.
- **Interest received vs financing classification:** Check whether interest income on treasury deposits sits inside Operating Cash Flow (inflating OCF for cash-rich corporates) instead of Investing Cash Flow.
- **Deferred maintenance capex:** Management cutting replacement capex below depreciation for two years creates a fake FCF windfall right before unexpected plant shutdowns or market-share losses.
- **Capitalised CWIP surprises:** Under **Companies Act 2013** Schedule III disclosures, check whether cash outflows for Capital Work-in-Progress (CWIP) match reported fixed-asset additions and verify pending capital commitments in the notes.

:::warn Red flag: single-year FCF yield spikes
Never value an Indian cyclical or capital-goods firm on one-year FCF yield alone. Large customer mobilisation advances or inventory liquidation in a single quarter can double trailing FCF transiently. Always average unlevered FCF over three to five years and verify against [DCF valuation assumptions](/blog/dcf-valuation-indian-companies/) and [treasury cash yield audits](/blog/treasury-cash-yield-audit-indian-companies/).
:::

## Five-step EV/FCF underwriting checklist before sizing positions

Before deploying institutional capital on the back of an attractive cash yield, run every finalist through five standard consistency gates so growth investments, leases, and minority claims stay aligned across numerator and denominator.

1. **Match lease treatment symmetrically:** Deduct principal and interest lease outflows from operating cash flow whenever lease liabilities remain inside Enterprise Value under Ind AS 116.
2. **Use three-year cumulative working-capital cash flow:** Smoothing receivable, inventory, and payable swings prevents mistaking a temporary working-capital release for durable cash earning power.
3. **Verify maintenance capex conservatively:** Compare management's stated replacement capex against historical PPE depreciation (excluding right-of-use assets) and inflation-adjusted replacement costs.
4. **Adjust for minority cash leakage:** If a 60%-owned subsidiary generates half the consolidated FCF, deduct the 40% non-controlling share of cash flow—or include the minority stake at fair market value inside EV.
5. **Test reinvestment rate vs ROIC:** A 3% starting FCF yield is genuinely cheap *only* when retained cash earns 20%+ incremental ROIC; if excess capital sits idle in low-yield deposits, discount the cash yield accordingly.
