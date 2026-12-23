---
slug: qip-vs-preferential-allotment-vs-rights-issue
title: "QIP vs Preferential Allotment vs Rights Issue: Speed, Dilution & Floor Price"
seo_title: "QIP vs Preferential Allotment vs Rights Issue in India"
short: "QIP vs Pref vs Rights comparison"
description: "Compare QIP, Preferential Allotment, and 23-day Rights Issues in India: SEBI floor price math, lock-ins, dilution, speed, and investor signalling."
cluster: ipo
level: intermediate
order: 33
date: '2026-12-23'
keywords: [QIP vs preferential allotment, QIP vs rights issue India, SEBI QIP floor price discount 5 percent, preferential allotment 90 day VWAP, lock in period preferential allotment, capital raising instruments India]
answer: "Listed Indian companies raise fresh equity mainly via QIPs, preferential allotments, or rights issues. QIPs raise fast institutional cash at up to a 5% discount to a 2-week VWAP floor with zero lock-in. Preferential allotments target named investors using a 90/10-day VWAP floor with 6–18 month lock-ins. Rights issues offer pro-rata equity to all shareholders within 23 working days at deep issuer-chosen discounts."
takeaways:
  - "Speed champion: a QIP launches and prices overnight once an enabling shareholder resolution is in place, raising large institutional blocks with zero lock-in."
  - "Floor-price arbitrage differs sharply: QIP uses a 2-week VWAP floor (up to 5% discount allowed); preferential uses the higher of 90-day or 10-day VWAP (zero discount)."
  - "Lock-in trades off against governance: preferential shares lock non-promoters for 6 months and promoters for 18 months; QIP and rights shares trade freely on listing."
  - "Dilution signal matters: rights issues preserve existing holders' percentage ownership if subscribed; QIPs and preferential deals dilute retail shareholders directly."
faq:
  - q: "Which Indian equity raise is cheapest and fastest for a ₹1,000 crore expansion?"
    a: "A Qualified Institutions Placement (QIP) is typically fastest and cleanest for ₹500 crore to ₹5,000 crore+ raises—often opening after market close and pricing before dawn—provided the company already holds an annual enabling special resolution from shareholders."
  - q: "Why do stocks often rally on a promoter preferential warrant issue?"
    a: "Under SEBI ICDR Regulation 164, preferential allotments cannot be priced below the higher of 90-trading-day or 10-trading-day VWAP, and promoters face an 18-month lock-in. Markets interpret promoters paying full market price (with cash locked in) as a strong insider conviction signal—though investors must watch warrant-exercise optionality."
  - q: "Can retail investors participate directly in a QIP or preferential allotment?"
    a: "No for QIPs—participation is legally restricted to SEBI-defined Qualified Institutional Buyers (mutual funds, FPIs, insurers, banks). For preferential allotments, issuers may select specific non-promoter investors privately (up to regulatory limits), but broad retail shareholders cannot subscribe; only a Rights Issue or FPO grants universal retail access."
  - q: "How does the QIP 5% discount rule actually work?"
    a: "Under Regulation 176 of SEBI (ICDR) Regulations, the QIP floor price equals the average of weekly high and low closing prices over the two weeks preceding the relevant date. Issuers with prior shareholder approval may offer a discount of up to 5% below that statutory floor price."
cta:
  heading: "Evaluating dilution impact across a QIP, pref, or rights raise?"
  body: "Goldfib models EPS accretion/dilution, VWAP floor mechanics, and promoter-incentive alignment for listed-equity investors tracking secondary capital raises."
  subject: "Secondary equity raise diligence"
sources:
  - title: "SEBI (ICDR) Regulations, 2018 — Chapters V (Preferential), VI (QIP) & III (Rights)"
    url: "https://www.sebi.gov.in/legal/regulations/sep-2018/securities-and-exchange-board-of-india-issue-of-capital-and-disclosure-requirements-regulations-2018-last-amended-on-may-17-2024-_40328.html"
  - title: "SEBI Circular — Faster Rights Issue Framework (March 11, 2025)"
    url: "https://www.sebi.gov.in/legal/circulars/mar-2025/faster-rights-issue-with-a-flexibility-of-allotment-to-specific-investor-s-_92607.html"
---

When an already-listed Indian company needs fresh equity—to cut debt, fund a new plant, or buy a competitor—the CFO does not launch another IPO. Instead, the board picks among **three ICDR instruments**: a **QIP (Qualified Institutions Placement)**, a **Preferential Allotment**, or a **Rights Issue** (and occasionally a public [Follow-on Public Offer (FPO)](/blog/follow-on-public-offer-fpo-mechanics-india/)).

Each instrument allocates **price discounts, lock-ins, dilution, and institutional signalling** completely differently. For shareholders, reading *which* route management selected reveals almost as much as reading the balance sheet itself.

## Full Comparison Matrix: QIP vs Preferential vs Rights Issue

| Dimension | QIP (Chapter VI) | Preferential Allotment (Chapter V) | Fast-Track Rights Issue (Reg 85) |
|---|---|---|---|
| **Eligible buyers** | QIBs only (MFs, FPIs, insurers) | Named investors (promoters / PE / HNI) | All existing shareholders (+ specific renounces) |
| **Shareholder approval** | Special resolution (valid 1 year) | Special resolution (EGM/postal ballot) | Board approval only (unless convertibles) |
| **SEBI floor price** | **2-week avg** weekly high/low close | **Higher of 90-day or 10-day VWAP** | **No statutory floor** (issuer picks discount) |
| **Max discount to floor** | Up to **5%** (with shareholder nod) | **0%** (must be ≥ floor price) | Unlimited (typically 15%–50% below spot) |
| **Lock-in post-allotment** | **Nil** (freely tradable immediately) | **6 months** (non-promoter) / **18 months** (promoter) | **Nil** (freely tradable on listing) |
| **Typical speed** | **1–3 days** launch (after SR) | **30–45 days** (incl. EGM) | **23 working days** (since Apr 2025) |
| **Dilution to retail** | Yes (pro-rata drop) | Yes (pro-rata drop) | **Zero** if shareholder subscribes |

```viz
type: quadrant
title: "Choosing an Indian secondary equity raise: speed vs existing-shareholder protection"
quadrants: ["FAST BUT DILUTIVE", "FAST & PRO-RATA", "SLOW & DILUTIVE", "BALANCED"]
x_label: "Protection against retail dilution"
y_label: "Execution speed once triggered"
points:
  - {label: "QIP (overnight book)", x: 0.22, y: 0.88, hl: true}
  - {label: "23-Day Rights Issue", x: 0.86, y: 0.72, hl: true}
  - {label: "Preferential Allotment", x: 0.25, y: 0.35}
  - {label: "Warrant Pref (18m opt.)", x: 0.14, y: 0.28}
  - {label: "FPO (Public Book-Build)", x: 0.56, y: 0.25}
caption: "Conceptual trade-off mapping execution speed against dilution protection for existing public shareholders."
```

## Worked Floor-Price Example: Spot Price vs Statutory Minimums

Notice how sharply pricing math diverges when a stock has just rallied 40% in a month versus drifted sideways for a quarter.

::: example Illustrative Pricing on a Volatile Mid-Cap Stock
Assume Company A trades at **₹500 spot**, with a **90-trading-day VWAP of ₹410**, **10-trading-day VWAP of ₹490**, and **2-week average weekly high/low close of ₹485**.
- **QIP floor price**: `₹485`. With the permitted **5% discount**, institutions can enter at **`₹460.75`** (`7.9%` below spot ₹500)—with **zero lock-in**!
- **Preferential allotment floor**: Higher of `₹410` (90-day) and `₹490` (10-day) = **`₹490`** (`2.0%` below spot), with **6-month / 18-month lock-ins**.
- **Fast-track Rights Issue**: Issuer sets price freely—say **`₹350`** (`30%` below spot)—giving existing holders the choice to buy or sell Rights Entitlements under the [23-working-day framework](/blog/sebi-fast-track-rights-issue-23-days-rules/).
:::

```viz
type: columns
title: "Illustrative minimum effective issue price vs ₹500 spot price (₹/share)"
data:
  - ["Rights Issue (30% disc.)", 350]
  - ["QIP (-5% off 2w floor)", 461]
  - ["Preferential (10d VWAP)", 490]
  - ["Prevailing Spot Price", 500]
highlight: ["QIP (-5% off 2w floor)", "Preferential (10d VWAP)"]
prefix: "₹"
caption: "Illustrative comparison showing why QIPs allow slightly cheaper zero-lock-in institutional entry than preferential deals."
```

## Reading the Signalling Message Behind Each Raise

Beyond legal mechanics, markets price **management motive**—and seasoned allocators grade secondary equity raises sharply differently depending on *who* signs the cheque and *how often* the company returns to the market:
- **Overnight QIP to blue-chip mutual funds**: Usually absorbed cleanly if capital funds high-ROIC capacity or deleveraging—and expands institutional float for index inclusion. Watch for **serial QIP addiction**: companies diluting 8%–10% every 18 months to plug weak cash conversion permanently erode per-share compounding.
- **Preferential equity to promoters (or warrants)**: Cash-upfront equity locked for 18 months signals real conviction. Be more cautious with **18-month convertible warrants** (only 25% paid upfront): if the stock rallies, promoters convert cheaply; if it crashes, they can forfeit the 25% deposit—an asymmetric free option.
- **Strategic preferential allotment to industry partners**: When a global customer or OEM takes a 5%–10% stake at the 90/10-day VWAP floor with a six-month lock-in, validate whether multi-year supply agreements accompany the equity check.
- **Discounted Rights Issue**: Friendly to existing holders when priced modestly to protect ownership; punitive if a debt-stressed promoter uses a deep discount to force retail cash into a distressed balance sheet.

## Practical Checklist: Four Questions After Any Dilution Announcement

Before reacting to an NSE/BSE board-approval filing for fresh equity, walk through four quick numbers:
1. **What is the exact post-issue fully diluted share count?** Always include outstanding ESOP pools and convertible warrants—not just newly issued basic shares.
2. **Who absorbed the allocation?** Domestic long-only mutual funds and sovereign funds behave differently from short-term hedge funds flipping QIP allocations within five trading sessions for a 3%–5% spread.
3. **Is the cash deployed inside 12 months?** Equity raised "for general corporate purposes" or vague M&A optionality suppresses ROCE immediately while leaving investors carrying idle treasury yield.
4. **How does the issue price compare to intrinsic value?** Issuing equity at 45x earnings to build 18% ROCE factories creates huge per-share value; issuing equity at 10x earnings to cover working-capital losses transfers wealth straight from existing holders to incoming buyers.

::: note Always Run EPS Breakeven Math
A **10% equity dilution** demands **11.1% incremental PAT** merely to keep EPS flat (`1 / 0.90 = 1.111`). If a company raises ₹1,000 crore via QIP at 30x P/E merely to repay 8.5% rupee debt (saving ~₹64 crore post-tax vs ₹33 crore baseline earnings? Accretive!)—versus raising at 10x P/E to repay 8.5% debt (dilutive!)—the *ratio of P/E multiple to after-tax debt cost* determines whether dilution creates or destroys shareholder value.
:::

Also monitor **post-raise execution** through quarterly filings and [Monitoring Agency Reports](/blog/monitoring-agency-report-ipo-proceeds-audit/) (mandatory for rights issues and QIPs exceeding ₹100 crore under SEBI ICDR rules) so promised capex and debt-reduction timelines translate cleanly into operating cash flow rather than recurring equity dilution. Strong managements raise equity infrequently, price cleanly near institutional demand, and deploy every rupee into incremental projects exceeding cost of capital—turning temporary dilution into durable per-share earnings compounding over a three- to five-year holding period. Remember that the cleanest indicator of capital-allocation discipline is rarely the press release on launch day, but Return on Incremental Invested Capital two years later.
