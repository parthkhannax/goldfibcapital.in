---
slug: anchor-book-quality-scoring-long-only-vs-hedge
title: "Anchor Book Quality Scoring: Long-Only Funds vs Hedge Funds & Flippers"
seo_title: "IPO Anchor Book Quality: Long-Only vs Hedge Funds"
short: "Anchor book quality scoring"
description: "How buy-side desks score Indian IPO anchor books: domestic mutual funds, sovereign wealth funds, long-only FPIs vs hedge funds, and lock-in expiry risks."
cluster: ipo
level: intermediate
order: 48
date: '2026-12-23'
keywords: [IPO anchor book analysis India, long only vs hedge fund anchor, SEBI anchor investor quality, domestic mutual fund anchor IPO, anchor investor lock in expiry, how to read anchor book India]
answer: "An Indian IPO anchor book publishes one working day before bidding opens, revealing who bought up to 60% of the QIB slice. High-quality books concentrate in domestic mutual funds, sovereign wealth funds, pensions, and global long-only managers holding past the 30-day and 90-day lock-ins—whereas hedge-fund-heavy books often trigger sharp post-expiry selling."
takeaways:
  - "Not all ₹100 crore anchor cheques carry equal weight: sovereign wealth funds and Indian mutual funds anchor multi-year floats, while multi-strat pods often exit on day 31."
  - "SEBI requires at least one-third of the anchor portion to be reserved for domestic mutual funds (subject to bids at or above the anchor price)."
  - "Check the ratio of unique institutional groups and minimum ticket concentration: a diversified 25-fund book beats 80 micro-allocations to syndicate friends."
  - "Score the anchor book alongside both 30-day (50% unlock) and 90-day (50% unlock) supply calendars before pricing aftermarket entry."
faq:
  - q: "Where can retail investors view an IPO's anchor book allocation list?"
    a: "On the evening of the anchor bidding day (T-1 working day before the public issue opens), the company and BRLMs file the exact investor-wise allotment sheet with NSE and BSE under corporate announcements, listing every fund name, scheme, rupee value, and percentage share."
  - q: "Why does SEBI reserve one-third of the anchor book for domestic mutual funds?"
    a: "Under SEBI (ICDR) Schedule XIII, one-third of the anchor investor portion must be reserved for domestic mutual funds, provided valid bids arrive at or above the anchor allocation price. This anchors domestic price discovery and prevents foreign short-term money from dominating allocation."
  - q: "How long are Indian IPO anchor investors locked in?"
    a: "Under current SEBI rules, 50% of every anchor investor's allotted shares are locked in for 30 calendar days from the date of allotment, and the remaining 50% are locked in for 90 calendar days."
  - q: "What is a red flag in a published anchor book?"
    a: "Major red flags include domestic mutual funds skipping the issue (falling well below the 33% allocation benchmark), heavy concentration in obscure Mauritius/Cayman hedge funds or NBFC proprietary books, or zero participation from marquee Tier-1 global long-only funds."
cta:
  heading: "Scoring an upcoming IPO's anchor sheet before placing QIB or listing bids?"
  body: "Goldfib classifies every anchor line item into Tier-1 long-only, SWF, domestic MF, insurance, and fast-money hedge buckets with a 30/90-day supply forecast."
  subject: "Anchor book quality scoring"
sources:
  - title: "SEBI (ICDR) Regulations, 2018 — Schedule XIII (Anchor Investor Rules)"
    url: "https://www.sebi.gov.in/legal/regulations/sep-2018/securities-and-exchange-board-of-india-issue-of-capital-and-disclosure-requirements-regulations-2018-last-amended-on-may-17-2024-_40328.html"
  - title: "NSE India — IPO Anchor Allocation Filings"
    url: "https://www.nseindia.com/companies-listing/corporate-filings-announcements"
  - title: "BSE India — Equity Public Issue Notices"
    url: "https://www.bseindia.com/corporates/corporate_act.aspx"
---

Every mainboard IPO prints a single, unfiltered truth one evening before retail bidding begins: the **anchor investor allotment table**. Published on NSE and BSE on T-1, that PDF names every institutional buyer, scheme, and rupee ticket taking up to **60% of the QIB bucket** (30% of a Regulation 6(1) issue or 45% under Regulation 6(2)).

Most commentators simply announce *"Anchor book fully subscribed!"* Institutional desks do something sharper: they **score the stickiness of every rupee**. A book packed with Indian large-cap mutual funds and sovereign wealth funds signals multi-year compounding appetite; a book stuffed with Cayman multi-strat hedge funds and syndicate-friendly AIFs signals a scheduled supply bomb on Day 31.

## The Five Tiers of Indian IPO Anchor Investors

Merchant bankers (BRLMs) allocate anchor shares *at their discretion*, unlike proportionate non-anchor QIB allotment. That discretion turns the anchor sheet into a transparent barometer of true institutional demand—when top-tier buyers reject valuation, bankers plug the shortfall with shorter-horizon capital. Grouping every line item into five behavioural tiers converts raw names into an actionable conviction score.

| Anchor Tier | Typical Entities | Avg Holding Horizon | Signal Weight | Lock-In Exit Risk |
|---|---|---|---|---|
| **Tier 1: Domestic MFs** | Top 10 Indian AMCs (Core Equity/Midcap schemes) | 18–36+ months | **Very High** | Low (often buy dips post-listing) |
| **Tier 1: SWFs & Pensions** | GIC, Abu Dhabi IA, CPPIB, Norges, Temasek | 3–5+ years | **Very High** | Very Low (structural index/core) |
| **Tier 2: Long-Only FPIs & Insurers** | Fidelity, Capital Group, T. Rowe, LIC, SBI Life | 12–36 months | **High** | Low–Moderate (valuation disciplined) |
| **Tier 3: Domestic AIFs / PMS** | Cat II/III equity AIFs, family office funds | 6–18 months | **Moderate** | Moderate (performance-fee sensitive) |
| **Tier 4: Multi-Strat / Hedge Funds** | Event-driven pods, offshore LP structures | 30–90 days | **Low / Negative** | **High** (systematic Day 31/91 exits) |

```viz
type: quadrant
title: "Anchor investor quality map: capital stickiness vs valuation discipline"
quadrants: ["STICKY BUT UNPROVEN", "HIGH-CONVICTION CORE", "FAST MONEY / FLIPPERS", "TACTICAL ARBITRAGE"]
x_label: "Price & fundamental diligence rigor"
y_label: "Post-lock-in holding stickiness"
points:
  - {label: "Sovereign Wealth & Pensions", x: 0.78, y: 0.90, hl: true}
  - {label: "Top-10 Domestic Mutual Funds", x: 0.86, y: 0.82, hl: true}
  - {label: "Global Long-Only FPIs", x: 0.80, y: 0.72, hl: true}
  - {label: "Domestic Life Insurers", x: 0.65, y: 0.78}
  - {label: "Long/Short Domestic AIFs", x: 0.60, y: 0.44}
  - {label: "Syndicate-Placed Micro Funds", x: 0.24, y: 0.22}
  - {label: "Multi-Strat Hedge Pods", x: 0.56, y: 0.16}
caption: "Conceptual positioning of Indian IPO anchor investor categories by holding duration and fundamental diligence depth."
```

## Dissecting an Illustrative ₹1,000 Crore Anchor Book

Numbers clarify quality instantly. Below is an **illustrative** benchmark for a ₹1,000 crore anchor allocation that institutional desks classify as "institutional-grade" versus one flagged as "fragile." Remember SEBI's **one-third domestic mutual fund reservation** rule: if domestic MFs take less than 33% despite ample supply, ask *why* local managers who know the promoters and channel checks best stayed away.

```viz
type: donut
title: "Illustrative high-quality ₹1,000 crore anchor book composition"
center: "68%"
center_sub: "Long-only core share"
data:
  - ["Domestic Mutual Funds (Core)", 380]
  - ["Global Long-Only & SWFs", 300]
  - ["Domestic Life Insurers", 120]
  - ["Cat III AIFs & PMS", 110]
  - ["Offshore Hedge / Event Funds", 90]
prefix: "₹"
unit: " cr"
caption: "Illustrative ₹1,000 crore anchor allocation showing healthy 68% core long-only anchoring (38% domestic MF + 30% global long-only/SWF)."
```

::: example Illustrative Composite Anchor Score (0–100 Scale)
Assign heuristic stickiness weights: Tier-1 SWF/Domestic MF = **1.0**, Long-Only FPI/Insurer = **0.8**, AIF/PMS = **0.45**, and Hedge/Multi-Strat = **0.1**.
- **Strong Book (Illustrative)**: `₹380 cr MF + ₹300 cr SWF/LO` (1.0/0.8), `₹120 cr Insurer` (0.8), `₹110 cr AIF` (0.45), `₹90 cr Hedge` (0.1) → weighted score ≈ **77.5 / 100**.
- **Weak Book (Illustrative)**: `₹180 cr MF` (below 33% norm), `₹150 cr LO`, `₹220 cr AIF`, `₹450 cr Offshore Hedge` → weighted score ≈ **44.4 / 100**, signalling acute Day-31 overhang risk.
:::

## Sub-Scheme Diagnostics and Hidden Signals

Do not stop at AMC brand names on the exchange filing. One fund house can deploy ₹50 crore from its flagship **Large Cap / Flexi Cap** scheme (strong long-term signal) or tuck ₹5 crore across eight thematic/momentum schemes (weaker conviction). Check three subtle clues:
- **Scheme breadth inside top AMCs**: Four or five core schemes taking sizeable equal tickets indicate firm CIO-level endorsement.
- **Zero-overlap versus existing pre-IPO holders**: Confirm whether anchor buyers already held stakes or hold affiliate relationships with the selling PE sponsors, avoiding circular support optics.
- **Average ticket dispersion**: Under SEBI rules, anchor minimum application is ₹10 crore per investor. A ₹1,000 crore book spread across 22 anchor groups (₹45 crore average) signals deeper underwriting conviction than 75 tiny ₹12 crore tickets.

## Connecting Anchor Quality to Lock-In Supply Events

Remember that anchor shares do not unlock simultaneously. **50% unlock after 30 calendar days** and the remaining **50% after 90 calendar days**—a calendar mapped in detail in our [anchor investor lock-in trading guide](/blog/anchor-investor-lock-in-period-india-trading-impact/). Hedge funds that bought aggressively on Day 0 frequently hedge or exit their first tranche immediately upon the Day-30 bell if the stock trades 20%+ above issue price.

Conversely, when a high-scoring book trades *flat or slightly below* issue price into Day 30, domestic mutual funds and SWFs often *add* to positions rather than liquidate. Combine anchor scoring with final [non-anchor QIB subscription depth](/blog/ipo-subscription-numbers-qib-nii-traps/) on Day 3 before committing aftermarket capital.
