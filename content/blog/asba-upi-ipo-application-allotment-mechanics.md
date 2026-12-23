---
slug: asba-upi-ipo-application-allotment-mechanics
title: "ASBA & UPI IPO Applications: Mandate Blocking and Lottery Allotment Mechanics"
seo_title: "ASBA & UPI IPO Application: Mandate & Allotment Guide"
short: "ASBA, UPI & allotment mechanics"
description: "How ASBA and UPI IPO applications work in India: mandate blocking, cut-off bidding, T+3 listing timelines, and exact retail lottery allotment math."
cluster: ipo
level: beginner
order: 26
date: '2026-12-23'
keywords: [ASBA IPO process India, UPI IPO mandate blocking, IPO lottery allotment mechanics, cut off price IPO retail, T+3 IPO listing timeline, SEBI ASBA UPI 5 lakh limit]
answer: "ASBA (Application Supported by Blocked Amount) keeps IPO application money inside your own bank account—earning savings interest—until allotment is finalised. Retail investors applying up to ₹5 lakh typically use UPI mandates, while larger NII bids use net-banking ASBA. If oversubscribed, retail shares are allotted by computerised lottery of one minimum lot per winner."
takeaways:
  - "Zero float loss: under ASBA and UPI, application cash stays blocked in your bank account rather than transferred out, earning interest until debit on allotment."
  - "UPI ceiling: retail and individual NII bids up to ₹5 lakh can use UPI mandates, whereas applications above ₹5 lakh must route through bank ASBA or approved clearing channels."
  - "Always bid at cut-off for retail: ticking the cut-off box keeps the bid valid at whatever final price within the band book-building discovers."
  - "One PAN, one lot rule: in an oversubscribed retail book, bidding for 10 lots carries the exact same lottery probability as bidding for 1 lot."
faq:
  - q: "What happens if my UPI mandate is blocked but I do not receive IPO allotment?"
    a: "The registrar instructs your sponsor bank and issuer bank to release the lien after basis-of-allotment finalisation on T+1. Because the money never left your account, there is no refund transfer—only an unblock. If funds stay blocked past T+3 listing, raise a grievance with the Registrar to the Issue (RTA) using your application number and UPI UMRN."
  - q: "Why should retail investors apply for just one lot in a heavily oversubscribed IPO?"
    a: "Under SEBI ICDR allotment rules, when the retail portion is oversubscribed, the maximum number of valid applicants each receive one minimum lot via computerised lottery. Extra lots applied on the same PAN do not improve your odds—deploying capital across distinct family members' PANs is the only legal way to enter multiple lottery tickets."
  - q: "What is the cut-off price option in an Indian IPO?"
    a: "The cut-off checkbox lets retail investors (applying up to ₹2 lakh) agree to buy at whatever final issue price the issuer and merchant bankers fix within the published price band. If you manually enter the lower price band and demand clears at the upper price band, your bid is automatically rejected."
  - q: "Can I use multiple demat accounts linked to the same PAN to apply?"
    a: "No. Registrars aggregate and reject duplicate applications submitted under the same Permanent Account Number (PAN), even if routed through different brokers, bank accounts, or demat IDs. Only the first valid bid—or in some technical-rejection scenarios, none of the duplicate bids—survives scrutiny."
cta:
  heading: "Want institutional diligence before blocking capital in primary issues?"
  body: "Goldfib issues concise pre-IPO allocation memos covering valuation bands, peer multiples, and demand-book quality for family offices and HNW desks."
  subject: "Pre-IPO allocation diligence memo"
sources:
  - title: "SEBI Circular on Reduction of Timeline for Listing of Shares in Public Issue (T+3 Framework)"
    url: "https://www.sebi.gov.in/legal/circulars/aug-2023/reduction-of-timeline-for-listing-of-shares-in-public-issue-from-existing-t-6-days-to-t-3-days_75083.html"
  - title: "SEBI (ICDR) Regulations, 2018 — Application and Allotment Provisions"
    url: "https://www.sebi.gov.in/legal/regulations/sep-2018/securities-and-exchange-board-of-india-issue-of-capital-and-disclosure-requirements-regulations-2018-last-amended-on-may-17-2024-_40328.html"
---

Every Indian primary issue runs on a single settlement principle: **your cash should never sit idle in an issuer's escrow account while you wait for a lottery.** Before SEBI made ASBA universal in 2016, applicants wrote cheques, lost weeks of bank interest, and chased delayed refund warrants whenever an issue was heavily oversubscribed.

Today, ASBA (Application Supported by Blocked Amount) and its mobile cousin, UPI mandate blocking, settle mainboard IPOs from issue close to exchange listing in **three working days (T+3)**. Understanding how the plumbing moves—and where applications get silently rejected—protects both retail applicants and larger HNI desks.

## How ASBA and UPI Mandate Blocking Actually Move Money

When you submit an IPO bid through your broker or bank, no rupee leaves your savings account. Instead, your Self-Certified Syndicate Bank (SCSB) places a temporary lien equal to `shares bid × bid price`. That blocked balance remains ineligible for withdrawal or card payments, yet continues earning regular savings-account interest until either debit (if allotted) or release (if unallotted).

| Feature | Retail UPI Mandate | Net-Banking ASBA | HNI / QIB Institutional ASBA |
|---|---|---|---|
| Typical applicant | Retail (≤ ₹2 lakh) & sNII (₹2–5 lakh) | Retail, sNII, bNII, Employee | bNII (> ₹10 lakh) & QIBs |
| Maximum bid via channel | ₹5 lakh (UPI IPO ceiling) | Bank account balance / limit | Account balance / institutional line |
| Blocking confirmation | Accept collect request in UPI app | Instant inside bank portal | Instant / SCSB branch processing |
| Cut-off option allowed | Yes, up to ₹2 lakh (retail only) | Yes, up to ₹2 lakh (retail only) | No — must specify exact price |
| Interest during block | Continues in savings account | Continues in savings account | Continues in bank account |
| Typical failure point | Expired/missed UPI approve pin | Wrong demat DP/Client ID | Late bid after 4 PM cutoff |

```viz
type: flow
title: "T+3 Indian IPO application-to-listing pipeline"
steps:
  - title: "T-0 (Issue Close): Bid Capture & Mandate Block"
    sub: "Exchanges close bidding (typically 5 PM for retail/NII). UPI mandates must be approved before the 5 PM deadline to count as valid bids."
    tag: "Day 0"
  - title: "T+1: Bid Reconciliation & Basis of Allotment"
    sub: "Registrar to the Issue (RTA) matches exchange bids against bank-blocked funds, weeds out duplicate PANs, and runs the allotment lottery."
    tag: "Day 1"
  - title: "T+2: Debit / Unblock & Demat Credit"
    sub: "SCSBs debit exact allotment value for winners and release liens for non-allottees; CDSL/NSDL credit allotted shares to demat accounts."
    tag: "Day 2"
  - title: "T+3: Secondary Market Listing at 10:00 AM"
    sub: "Pre-open price discovery runs 9:00–9:45 AM; continuous trading begins at 10:00 AM IST on NSE and BSE."
    tag: "Listing"
caption: "Source: SEBI T+3 listing framework circular (August 2023). Mandate release typically reflects by T+2 evening or T+3 morning."
```

## Technical Rejections: Where Valid Capital Loses Before the Lottery

Every heavily subscribed issue throws away tens of thousands of applications before the lottery even begins. Because the RTA runs automated validations matching three independent databases—exchange bid file, sponsor bank mandate file, and depository (NSDL/CDSL) demat record—a single mismatch disqualifies the bid.

Common technical rejection triggers include:
- **Third-party bank accounts**: Applying from a spouse's or parent's bank account or UPI ID rather than an account held by the demat PAN holder.
- **Unapproved UPI mandate**: Submitting the bid on the broker app but forgetting to enter the UPI PIN in BHIM, GPay, or PhonePe before 5:00 PM on issue close day.
- **Duplicate PAN bids**: Placing two retail applications under the same PAN across two different brokers.
- **Name or DP/Client ID mismatch**: Outdated demat records where PAN linkage or KYC status is inactive.

::: warn Don't Trust "Application Submitted" Screenshots
A broker confirmation screen only confirms that your order reached the stock exchange bidding server. An application is **not** valid until the bank places an actual lien and sends a matched mandate confirmation back to the registrar. Always check the UPI app's "Mandate/Autopay Active" status before the close deadline.
:::

## Retail Lottery Math: Why 1 Lot Beats 10 Lots on One PAN

Once invalid bids are purged, the registrar determines the **retail allotment ratio**. Under SEBI ICDR rules, the retail category (35% of net issue in a standard Regulation 6(1) mainboard IPO) cannot grant more than one lot to any applicant if valid retail applications exceed the number of lots available.

::: example Illustrative Retail Lottery Worked Example
Suppose a mainboard IPO offers **₹1,000 crore** total, with a **35% retail quota = ₹350 crore**. Each retail lot costs **₹15,000** (say 30 shares at ₹500 cut-off price).
- **Available retail lots**: `₹350 crore ÷ ₹15,000 = 2,33,333 lots`.
- **Valid retail applications received**: `11,66,665` unique PAN applications (each applying for 1 lot or more).
- **Effective application-wise subscription**: `11,66,665 ÷ 2,33,333 = 5.0x`.
- **Exact odds per valid PAN**: `1 in 5` (**20%** chance of receiving 1 lot of ₹15,000).

If you apply for **10 lots (₹1,50,000)** on a single PAN, you lock ₹1.5 lakh of cash—yet the lottery still treats you as **one single ticket** with a 20% probability of winning **one lot** (₹15,000). By contrast, applying for 1 lot blocks only ₹15,000 for the identical 20% chance, freeing the remaining ₹1.35 lakh for other opportunities or T-bills.
:::

```viz
type: funnel
title: "Illustrative retail application funnel in a 5x oversubscribed IPO"
stages:
  - ["Submitted bids", 1250000, "Raw bids captured on NSE/BSE"]
  - ["Mandate approved", 1190000, "60k dropped (unapproved UPI / third-party)"]
  - ["KYC & PAN clean", 1166665, "23k dropped (duplicate PAN / DP error)"]
  - ["Lottery winners", 233333, "Each allotted exactly 1 lot (₹15,000)"]
unit: ""
caption: "Illustrative funnel showing ~6.7% attrition from technical rejections before the computerised lottery runs."
```

Notice how **oversubscription headlines mislead**: news tickers often report "Retail subscribed 9x" using *share-weighted* bids (because some applicants bid 5–13 lots), even when *application-wise* oversubscription—the only number determining lottery odds—is just 5x. To see how Retail compares against sHNI, bHNI, and QIB buckets, read our guide to [QIB, NII & Retail IPO quotas](/blog/qib-nii-retail-ipo-book-building-india/).

## Strategic Application Discipline for Primary Investors

Before clicking submit on your next mandate, run a disciplined pre-bid workflow rather than chasing unofficial quotes like [grey market premium (GMP)](/blog/ipo-grey-market-premium-gmp-truth-vs-myth/). Even the cleanest operational plumbing cannot turn an overpriced issue into a compounding investment.

1. **Always check live *application-wise* retail subscription** on Day 3 afternoon to judge real lottery odds, not share-weighted ratios inflated by multi-lot retail bids.
2. **Submit bids on Day 2 or Day 3 morning** rather than the final hour so sponsor-bank UPI latency, throttled payment gateways, or forgotten PIN approvals never strand your mandate.
3. **Verify blocked status on both ends**: confirm the broker displays an exchange application number *and* your bank or UPI app displays an active lien matching the exact rupee amount.
4. **Never confuse short-term listing odds with fundamental conviction**—if you miss the lottery, post-listing supply events like [anchor lock-in expiries](/blog/anchor-investor-lock-in-period-india-trading-impact/) often create cleaner secondary entries with zero lottery noise.

For family offices deploying larger pools above ₹5 lakh via net-banking ASBA, coordinate cut-off times directly with your relationship bank: most Self-Certified Syndicate Banks stop accepting same-day ASBA modifications before the 5:00 PM exchange close, leaving zero room to revise price bands at the last minute. Remember also that cash blocked in a savings account yields far less than short-term Treasury bills or liquid funds during heavy IPO clusters—so selectively funding high-conviction issues beats reflexively locking capital in every weekly calendar launch.
