---
slug: offer-for-sale-exchange-window-ofs-mechanism
title: "Offer for Sale (OFS) Exchange Window in India: T-Day Bidding, Cut-Off & Retail Discount"
seo_title: "OFS Exchange Window India: T-Day, Cut-Off & Retail Discount"
short: "OFS exchange window mechanism"
description: "How listed Indian firms execute Offer for Sale (OFS) via NSE/BSE windows: T-1 notice, Non-Retail T-day bidding, T+1 Retail discount & allocation."
cluster: ipo
level: intermediate
order: 58
date: '2026-12-23'
keywords: [OFS exchange window India, offer for sale NSE BSE mechanism, OFS T day T+1 retail session, OFS floor price discount, minimum public shareholding OFS, SEBI OFS framework]
answer: "The Offer for Sale (OFS) exchange window lets promoters and large shareholders (≥10% stake) of listed Indian companies sell equity stakes directly on NSE and BSE over two trading sessions. Non-retail institutions bid on T-day, while retail investors (≤₹2 lakh) bid on T+1—often at a discount—with 100% upfront cash margin and no prospectus requirement."
takeaways:
  - "OFS executes inside a two-day exchange window: Non-Retail investors bid on T-day (9:15 AM–3:30 PM), and Retail investors bid on T+1."
  - "Sellers announce the OFS after market close on T-1, fixing a floor price—almost always at a 3%–8% discount to the prior closing price to clear volume."
  - "At least 10% of the OFS is reserved for retail investors (up to ₹2 lakh), who may bid at the cut-off price discovered during T-day or T+1 matching."
  - "Sellers can include an oversubscription 'greenshoe' option to offload extra shares immediately if institutional demand on T-day clears cleanly."
faq:
  - q: "How is an exchange-window OFS different from an IPO OFS?"
    a: "An IPO OFS occurs when a private company lists for the first time and requires a full DRHP/RHP prospectus and merchant banker roadshow. An exchange-window OFS is exclusively for *already-listed* companies (typically top 200 by market cap or MPS-compliant sales) and executes overnight via NSE/BSE trading terminals."
  - q: "Can retail investors participate on T-day of an OFS?"
    a: "No. Retail investors (applying up to ₹2 lakh) can only place bids on T+1. Non-retail investors—including FPIs, mutual funds, insurance firms, and HNIs—bid on T-day, and unallotted non-retail bidders can carry forward bids into T+1."
  - q: "What happens if my OFS bid is below the final cut-off price?"
    a: "You receive zero allotment, and your blocked cash margin is released back to your trading account—typically on the same evening or T+1 settlement cycle."
  - q: "Why do stocks almost always drop on the morning after an OFS announcement?"
    a: "Because the seller sets the floor price below the previous day's market close to entice large institutional buyers, the stock immediately reprices downward toward the floor price on T-day as arbitrageurs sell existing shares and bid into the discounted OFS window."
cta:
  heading: "Evaluating upcoming promoter OFS events, discounts, and overhang clearance?"
  body: "Goldfib models MPS compliance calendars, historical OFS cut-off spreads, and post-sale liquidity recovery across Indian large- and mid-caps."
  subject: "OFS event & floor-price note"
sources:
  - title: "SEBI Master Circular on Comprehensive Framework on Offer for Sale (OFS) of Shares through Stock Exchange Mechanism"
    url: "https://www.sebi.gov.in/legal/master-circulars/jul-2023/master-circular-for-stock-exchanges-and-clearing-corporations_73495.html"
  - title: "NSE — Offer for Sale (OFS) Mechanism & Participant Guidelines"
    url: "https://www.nseindia.com/products-services/equity-market-offer-for-sale-ofs"
  - title: "BSE — Offer for Sale (OFS) Bidding & Settlement Framework"
    url: "https://www.bseindia.com/markets/PublicIssues/OFS.aspx"
---

When a promoter or government entity needs to pare a massive stake in an already-listed Indian company—often to meet the **75% Minimum Public Shareholding (MPS)** limit or trim holdings after a [SEBI SAST open offer](/blog/sebi-sast-open-offer-triggers-reg-3-4-26/)—running a regular market sale would crush the share price. Instead, they trigger the **Offer for Sale (OFS) exchange window** on NSE and BSE.

Unlike an [IPO Offer for Sale](/blog/offer-for-sale-ofs-vs-fresh-issue-ipo-signals/), which requires months of DRHP review, an exchange-window OFS announces **after market close on T-1** and settles millions of shares over **two trading days** with zero prospectus friction.

## The T-1 to T+2 OFS Execution Calendar

SEBI reserves the OFS mechanism for **promoters/promoter group entities** and **non-promoter shareholders holding ≥10%** (with relaxed eligibility in select MPS/divestment situations). Every OFS follows a disciplined two-day split between institutions and retail participants.

```viz
type: timeline
title: "Exchange-window Offer for Sale (OFS) two-day execution timeline"
events:
  - when: "T-1 (After Close)"
    title: "Notice & floor price announced"
    sub: "Seller files OFS size, optional oversubscription (greenshoe) tranche, floor price, and any retail discount (typically 3%–5%)."
  - when: "T-Day (09:15–15:30)"
    title: "Non-Retail bidding window"
    sub: "Mutual funds, FPIs, insurers, and HNIs bid with 100% margin (or 0% margin for qualifying institutional custodians). Cut-off discovered."
    hl: true
  - when: "T+1 (09:15–15:30)"
    title: "Retail & carry-forward window"
    sub: "Retail investors (≤₹2 lakh) bid at cut-off or limit price. Unallotted T-day non-retail bids may carry forward."
  - when: "T+1 / T+2"
    title: "Allotment & share credit"
    sub: "Allotted shares credit directly to demat accounts; excess cash margin released immediately."
caption: "Standard SEBI comprehensive OFS framework across NSE and BSE trading terminals."
```

## Category Allocation & Pricing Priority

Exchanges enforce two reservation buckets inside every OFS: **at least 10% for retail investors** (applying up to ₹2 lakh) and up to **90% for non-retail bidders** (with a mandatory minimum 25% share inside the book reserved for **Mutual Funds and Insurance companies** if valid bids arrive at or above the floor price).

```viz
type: donut
title: "Statutory minimum OFS reservation split (% of base issue)"
center: "100%"
center_sub: "Base OFS Size"
data:
  - ["Retail Investors (≤₹2 lakh)", 10]
  - ["Mutual Funds & Insurers (min)*", 25]
  - ["FPIs, HNIs & Other Non-Retail", 65]
unit: "%"
caption: "*25% of the OFS is reserved for Mutual Funds and Insurance companies within the non-retail pool; unsubscribed portions spill over."
```

| Allocation Mode | Bidding Mechanism | Ideal For | Key Risk |
|---|---|---|---|
| **Price Priority** | Highest bid price filled first | Must-own institutional blocks | Paying above clearing floor |
| **Proportionate (Single Price)** | Uniform clearing price across winners | Standard promoter divestments | Heavy scaling-down on high demand |
| **Retail Cut-Off** | Matches T-day clearing price (less discount) | Long-term retail accumulation | Stock fades below floor on T+1 |

::: example Illustrative Retail Discount Math on a ₹500 Stock
Suppose a PSU bank closes at **₹500** on T-1 and the government announces a 4% OFS at a **₹470 floor price** (**6% discount**) plus an additional **₹10 retail discount**. Institutional T-day demand clears at **₹476**. A retail investor bidding **cut-off** on T+1 pays **₹466/share** (`₹476 − ₹10`)—roughly **6.8% below** the T-1 close. However, if weak sentiment pushes the live NSE price to **₹462** by T+1 afternoon, buying on the open market beats the OFS bid.
:::

## Tactical Trading Playbook Around OFS Announcements

Because every OFS injects sudden free-float supply, price action typically follows a **three-stage arc**:

1. **Gap-down repricing (T-Day Open):** The stock gaps sharply down toward the floor price. Avoid catching the falling knife at 9:15 AM before checking **live cumulative non-retail subscription** published hourly on the NSE/BSE OFS tracker.
2. **Oversubscription barometer:** If the non-retail book reaches **>1.5x–2.0x coverage by 2:00 PM on T-day** *at prices above the floor*, institutional absorption is genuine—and the overhang often clears swiftly once the greenshoe settles.
3. **Post-clearance relief bounce:** Stocks burdened for months by known MPS sell-down deadlines frequently rebound **5%–10% within 2–4 weeks** after the OFS completes, since the predictable seller is finally off the tape. Compare this single-price clearing dynamic with institutional book-building mechanics in our [QIB, NII & retail IPO book-building guide](/blog/qib-nii-retail-ipo-book-building-india/).

::: note No Short-Term Derivatives Hedging Trap
Notice that **unconfirmed T-day bids** cannot always be hedged cleanly by retail investors without futures exposure. Verify whether the stock trades in the F&O segment—and remember that you pay full **100% cash margin** upfront for retail OFS orders through your broker's OFS portal.
:::

## OFS vs Block Deal vs QIP: Choosing the Secondary Exit Channel

Corporate boards and large shareholders rely on three distinct mechanisms to redistribute equity in listed Indian companies. **Block deals** execute in dedicated 15-minute exchange windows (8:45–9:00 AM and 2:05–2:20 PM) at ±1% around reference prices—ideal when institutional buyers are already lined up privately by an investment bank. **Qualified Institutional Placements (QIPs)** raise *fresh primary equity* from QIBs exclusively. By contrast, an **exchange-window OFS** is the gold standard for **large secondary stake reductions** where transparency, retail inclusion, and regulatory MPS compliance matter more than secrecy.

| Feature | Exchange-Window OFS | Block Deal Window | QIP (Primary) |
|---|---|---|---|
| Capital Type | Secondary (existing shares) | Secondary (existing shares) | **Primary** (fresh equity) |
| Retail Participation | **Yes (≥10% reserved)** | No (institutional matched) | No (QIBs only) |
| Execution Window | T-day & T+1 (full hours) | 15-minute morning/afternoon | Overnight book-build |
| Typical Price Discount | **3%–8%** below close | 0%–4% below close | Up to 5% SEBI floor |
| Seller Eligibility | Promoters / ≥10% holders | Any large shareholder | Listed company itself |

## Post-OFS Supply Hygiene & Technical Watchpoints

When analysing whether to participate in an OFS or wait for open-market entry on T+2, inspect **who is selling and why**. Mandatory MPS trim-downs or steady sovereign PSU divestments (DIPAM) represent **predictable, non-fundamental supply**—often absorbed rapidly by domestic mutual funds and insurers. Conversely, repeated OFS exits by an operating private promoter right after a sharp margin-expansion cycle deserve deeper valuation scrutiny. Confirm whether the OFS notice includes a **lock-in undertaking** (typically 60–90 days against further promoter selling); a formal lock-in often acts as the green light that lets institutional buyers step back in confidently.

Finally, track whether the stock enters MSCI, FTSE, or Nifty index weight-rebalance territory immediately after float expansion. Higher public free float following a large promoter OFS mechanically raises index investability weight factors (IWF), frequently pulling passive institutional inflows into the stock during the very next quarterly index review.
