---
slug: sebi-fixed-price-delisting-rules-floor-price
title: "SEBI Fixed-Price Delisting Rules: Regulation 19A Floor Price & 15% Premium"
seo_title: "SEBI Fixed-Price Delisting: Reg 19A Floor & 15% Rule"
short: "Fixed-price delisting rules"
description: "SEBI Regulation 19A and 20A fixed-price delisting rules: Adjusted Book Value floor math, 15% premium rule, 90% success threshold, and counter-offers."
cluster: ipo
level: advanced
order: 35
date: '2026-12-23'
keywords: [SEBI fixed price delisting rules, Regulation 19A floor price delisting, Regulation 20A delisting 15 percent, Adjusted Book Value delisting India, reverse book building vs fixed price, voluntary delisting India 90 percent]
answer: "Under SEBI's Delisting Amendment Regulations (effective September 25, 2024), promoters of frequently traded companies can bypass Reverse Book Building (RBB) using the Fixed-Price Delisting route under Regulation 20A. The offer price must be at least 15% above the Regulation 19A floor price—the highest of 52-week VWAP, 26-week high, 60-trading-day VWAP, or an independent valuer's Adjusted Book Value—and succeeds at 90% post-offer shareholding."
takeaways:
  - "End of RBB monopoly: Regulation 20A lets promoters of frequently traded shares put a binding fixed cash price on the table instead of facing speculative RBB bidding."
  - "Four-way floor price protection: Regulation 19A picks the highest of 52-week VWAP, 26-week acquisition high, 60-trading-day VWAP, or independent Adjusted Book Value."
  - "Mandatory 15% premium: the fixed delisting price must sit at least 15% above the computed Regulation 19A floor price—blocking opportunistic lowball buyouts."
  - "Hard 90% exit gate: if tendered public shares fail to push promoter shareholding to at least 90%, the delisting fails outright unless revised parameters apply under the rules."
faq:
  - q: "Who can use SEBI's fixed-price delisting route under Regulation 20A?"
    a: "Only companies whose equity shares are 'frequently traded' on the recognised stock exchanges (at least 10% of total shares traded over the preceding 12 months on a cumulative exchange basis). Infrequently traded companies must still use Reverse Book Building (RBB) backed by an independent valuation."
  - q: "What is Adjusted Book Value under Regulation 19A?"
    a: "Added by SEBI in September 2024, Adjusted Book Value requires an independent registered valuer to revalue the company's consolidated assets (such as undervalued real estate, land banks, or investment portfolios) at fair market value less liabilities—preventing promoters of asset-rich, low-trading-multiple stocks from delisting cheaply."
  - q: "What happens if a promoter offers a fixed price and only reaches 87% shareholding?"
    a: "Because the mandatory post-offer delisting threshold is 90% of total issued shares (excluding certain custodian/inactive holdings), reaching 87% causes the fixed-price delisting offer to fail. Unlike RBB's counter-offer discovery tool, the acquirer cannot cherry-pick a partial stake and shares remain listed."
  - q: "Can retail investors hold onto their shares even if a fixed-price delisting succeeds?"
    a: "Yes. Even after the company hits 90% and delists from NSE/BSE, remaining public shareholders have a statutory one-year post-delisting exit window to tender shares to the promoter at the exact delisting price. Holding past that one year leaves you owning illiquid unlisted equity with limited buyer exits."
cta:
  heading: "Analysing an active delisting spread or Adjusted Book Value gap?"
  body: "Goldfib models Regulation 19A floor-price components, real-estate/investment NAV mark-ups, and shareholder-register math for special-situations desks."
  subject: "Delisting special-situations memo"
sources:
  - title: "SEBI (Delisting of Equity Shares) (Amendment) Regulations, 2024"
    url: "https://www.sebi.gov.in/legal/regulations/sep-2024/securities-and-exchange-board-of-india-delisting-of-equity-shares-amendment-regulations-2024_87018.html"
  - title: "Trilegal — SEBI Introduces Fixed-Price Delisting Framework (2024)"
    url: "https://trilegal.com/"
  - title: "Cyril Amarchand Mangaldas — Overhaul of Delisting Regulations & Reg 19A Floor Price"
    url: "https://corporate.cyrilamarchandblogs.com/"
---

For nearly fifteen years, voluntary delistings in India played out like high-stakes poker. Under **Reverse Book Building (RBB)**, promoters proposed a floor price, arbitrageurs bought the float aggressively, and speculative bids routinely demanded 2x–3x market price—killing marquee delistings (like Vedanta's 2020 attempt) while leaving shareholders empty-handed.

In **September 2024** (effective September 25, 2024), SEBI added a cleaner second lane: **Fixed-Price Delisting under Regulation 20A**, paired with an upgraded four-factor **Floor Price under Regulation 19A**. For special-situations desks and family offices, understanding these two clauses tells you instantaneously whether a buyout offer is fairly priced—or leaving massive Adjusted Book Value on the table.

## Fixed-Price Delisting vs Reverse Book Building (RBB)

Under SEBI's delisting framework, promoters of **frequently traded** stocks now choose between the traditional auction (RBB) and a pre-committed fixed cash bid.

| Parameter | Fixed-Price Route (Reg 20A) | Reverse Book Building (RBB) |
|---|---|---|
| Share liquidity eligibility | **Frequently traded only** | Frequently or infrequently traded |
| Price offered to public | **Fixed price ≥ 15% above Reg 19A floor** | Discovered via tendering bids (≥ floor price) |
| Floor price basis (Reg 19A) | Highest of **4 parameters** (incl. ABV) | Highest of **4 parameters** (incl. ABV) |
| Post-offer success threshold | **90%** aggregate promoter holding | **90%** aggregate promoter holding |
| Counter-offer option | Not applicable (fixed take-it-or-leave-it) | Allowed if post-offer hits ≥ **75%** (50% of public) |
| Execution certainty | High if priced generously | Vulnerable to speculative cornering |
| Post-delisting exit window | **1 year** at exact fixed delisting price | **1 year** at discovered exit price |

## Decoding the Four-Factor Regulation 19A Floor Price

The sharpest investor-protection upgrade in the 2024 amendment sits inside **Regulation 19A**. Previously, promoters could time a delisting during a cyclical downturn using depressed 60-day VWAP alone. Now, the floor price is the **highest of four numbers**:

1. **52-Week Acquisition VWAP**: Volume-weighted average price paid or payable by the acquirer/PACs over the preceding 52 weeks.
2. **26-Week Acquisition High**: Highest single price paid by the acquirer/PACs over the preceding 26 weeks.
3. **60-Trading-Day Market VWAP**: Volume-weighted average market price on the highest-volume exchange over 60 trading days before the reference date.
4. **Adjusted Book Value (ABV)**: Independent registered valuer's consolidated fair-value assessment of net assets (marked to market)—catching hidden land banks, subsidiary stakes, and treasury holdings.

::: example Illustrative Reg 19A & Reg 20A Calculation
Suppose IndustrialCo is a frequently traded, land-rich manufacturer with **75% promoter holding** and **25% public float**. It announces an Initial Public Announcement (IPA) for fixed-price delisting.
- 52-week promoter acquisition VWAP: **₹0** (no promoter purchases).
- 26-week promoter acquisition high: **₹0**.
- 60-trading-day market VWAP: **₹620/share**.
- Independent valuer's **Adjusted Book Value** (revaluing 80 acres of legacy factory land + listed subsidiary stake): **₹740/share**.

Under **Regulation 19A**, the floor price locks at the **highest** value = **`₹740/share`** (NOT the ₹620 market average!). Under **Regulation 20A**, the promoter's **minimum legal fixed delisting price** must add **≥15% premium**:
`₹740 × 1.15 = ₹851/share` (**+37.3%** above the 60-day market price!).
:::

```viz
type: columns
title: "Illustrative Regulation 19A floor & 20A fixed delisting price build-up (₹/share)"
data:
  - ["60-Day Market VWAP", 620]
  - ["Reported Book Value", 410]
  - ["Adjusted Book Value (Floor)", 740]
  - ["Min Fixed Price (+15%)", 851]
highlight: ["Adjusted Book Value (Floor)", "Min Fixed Price (+15%)"]
prefix: "₹"
caption: "Illustrative example: Adjusted Book Value catches undervalued assets, raising the mandatory fixed offer 37% above 60-day VWAP."
```

## Event-Driven Timeline and the 90% Tender Trap

Even with fixed pricing, **deal-break risk remains real**. Special-situations arbitrageurs track institutional register concentration closely—specifically domestic mutual funds, LIC, and long-only FPIs holding >1% blocks whose tender decision decides whether the offer crosses **90%**.

```viz
type: flow
title: "Fixed-price delisting execution & tender-decision workflow"
steps:
  - title: "1. Initial Public Announcement (IPA) & Reference Date"
    sub: "Locks in the Regulation 19A reference date for VWAP and triggers independent valuer's Adjusted Book Value computation."
    tag: "Anchor Set"
  - title: "2. Board & Shareholder Approval (2:1 Public Rule)"
    sub: "Special resolution required; votes cast by public shareholders in favour must be at least 2x votes cast against."
    tag: "Governance Gate"
  - title: "3. Exchange Approval & Fixed-Price Letter of Offer"
    sub: "Promoter publishes binding fixed price (≥115% of Reg 19A floor) and opens the 5-working-day tendering window."
    tag: "≥15% Premium"
  - title: "4. 90% Threshold Check & Settlement"
    sub: "If post-offer holding ≥90%, shares delist and cash settles (1-yr exit window opens). If <90%, offer fails and shares return."
    tag: "Binary Outcome"
caption: "Source: SEBI (Delisting of Equity Shares) (Amendment) Regulations, 2024. Also remember the 2:1 non-promoter voting hurdle."
```

::: warn Two Ways a Fixed-Price Delisting Fails
First, **minority-vote veto**: even before tendering opens, public shareholders must approve the resolution by a **2:1 non-promoter majority** (votes FOR ≥ 2 × votes AGAINST). Second, **holdout maths**: on a 75%-promoter company, only `15%` of total equity (60% of the 25% public float) must tender to hit 90%. If two institutional holders controlling 11% refuse to sell—believing business NAV is ₹1,200 rather than ₹851—the offer **fails** and the stock often gaps straight back down toward its pre-IPA trading range.
:::

## Special-Situations Checklist: Pricing the Spread Honestly

Before buying a stock trading 8%–12% below an announced fixed-price delisting bid, calculate **annualised spread vs downside break price**—not raw headline upside:

1. **Map the top 15 public shareholders**: Check quarterly shareholding disclosures for domestic mutual funds, insurance companies, and activist PMS vehicles holding >1%. Reach out or read public commentary—if 12% of equity is anchored by value funds viewing Adjusted Book Value as understated, hitting 90% becomes an uphill climb.
2. **Test the Adjusted Book Value report assumptions**: Independent valuers publish summary assumptions covering cap rates, land zoning, and holding-company discounts. A 25%–30% holdco discount applied to liquid listed-subsidiary stakes frequently triggers institutional pushback against the initial fixed offer.
3. **Model deal-break downside**: Compare the current market price against the **unaffected pre-IPA share price** (adjusted for sector moves since announcement). Buying at ₹810 for an ₹851 exit (+5% upside) while carrying a ₹620 break price (-23% downside) demands >82% completion odds simply to break even on expected value.
4. **Confirm funding escrow readiness**: Verify the promoter deposited requisite cash escrow backing 100% of maximum buyout value inside a ring-fenced bank account, proving zero financing risk at settlement.

Also check tax treatment before tendering! On-market tender sales vs off-market delisting tenders carry different **STT and capital-gains implications**—a crucial contrast with [2026 tender-offer share buyback tax rules](/blog/share-buyback-tender-offer-arbitrage-india/). For asset-heavy Indian holdcos, cross-checking [contingent liabilities](/blog/analyzing-contingent-liabilities-notes-accounts/) ensures the independent valuer's Adjusted Book Value did not overlook unprovided tax or environmental claims. Done methodically, fixed-price delistings offer some of the cleanest event-driven spreads in Indian equities—provided you respect minority-vote mechanics, institutional concentration, and real downside break prices.
