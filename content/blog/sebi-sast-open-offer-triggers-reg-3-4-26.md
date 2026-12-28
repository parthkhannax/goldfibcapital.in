---
slug: sebi-sast-open-offer-triggers-reg-3-4-26
title: "SEBI SAST Open Offer Triggers: Regulations 3, 4, Creeping Limits & 26% Rule"
seo_title: "SEBI SAST Open Offer Triggers: Reg 3, 4 & 26% Rule"
short: "SEBI SAST open offer triggers"
description: "Guide to SEBI SAST Regulations 2011: the 25% voting trigger, 5% creeping acquisition cap, control changes under Reg 4, 26% open offer sizing & pricing."
cluster: ipo
level: advanced
order: 53
date: '2026-12-23'
keywords: [SEBI SAST open offer triggers, Regulation 3 and 4 SAST 2011, 25 percent open offer threshold India, creeping acquisition 5 percent rule, 26 percent open offer size, SEBI takeover code pricing Regulation 8]
answer: "Under SEBI (Substantial Acquisition of Shares and Takeovers) Regulations, 2011, an acquirer must make a mandatory public open offer for at least 26% of a listed company's voting capital when crossing 25% ownership (Reg 3(1)), acquiring more than 5% in a single financial year between 25% and 75% (Reg 3(2)), or gaining management control regardless of shareholding (Reg 4)."
takeaways:
  - "The 25% threshold covers Persons Acting in Concert (PACs) collectively—splitting stakes across related entities does not avoid a mandatory open offer."
  - "Promoters holding between 25% and 75% may acquire up to 5% gross (not net of sales) per financial year via creeping acquisition without triggering an offer."
  - "Control under Regulation 4 is qualitative: board nomination rights or veto powers over strategic decisions can trigger a 26% offer even at a 10% stake."
  - "Open offer price under Regulation 8 must equal the highest of negotiated price, 52-week high, 26-week volume-weighted price, or 60-day VWAP (frequently traded)."
faq:
  - q: "In creeping acquisition, can a promoter sell 3% and buy 8% in the same financial year?"
    a: "No. SEBI SAST Regulation 3(2) measures gross acquisitions, not net changes. Buying 8% breaches the 5% annual creeping limit and immediately triggers a mandatory 26% open offer—even if the promoter sold 3% earlier in the same fiscal year."
  - q: "Why is the mandatory open offer size 26% instead of 25%?"
    a: "SEBI raised the minimum offer size from 20% to 26% in the 2011 Takeover Code overhaul so that an acquirer starting just at 25% can reach a 51% majority controlling stake purely through the open offer process."
  - q: "What happens if an open offer takes promoter shareholding above 75%?"
    a: "The acquirer must bring public shareholding back to at least 25% within 12 months from the completion of the open offer, typically through an Offer for Sale (OFS), institutional placement (QIP), or secondary block dilution."
  - q: "Are inter-se transfers between promoters exempt from open offers?"
    a: "Yes, under Regulation 10(1)(a), transfers among immediate relatives or qualifying promoters named in shareholding filings for at least three years are exempt—subject to advance stock exchange disclosures and a 25% pricing-band check."
cta:
  heading: "Structuring a control stake, PE buyout, or promoter block in India?"
  body: "Goldfib prepares SAST open-offer pricing models, PAC boundary checks, Regulation 10 exemption memos, and post-offer MPS compliance roadmaps."
  subject: "SEBI SAST open offer advisory"
sources:
  - title: "SEBI (SAST) Regulations, 2011 — Full Consolidated Text"
    url: "https://www.sebi.gov.in/legal/regulations/jul-2024/securities-and-exchange-board-of-india-substantial-acquisition-of-shares-and-takeovers-regulations-2011-last-amended-on-may-17-2024-_84806.html"
  - title: "SEBI — Takeover Regulations FAQs (Creeping Acquisition & Control)"
    url: "https://www.sebi.gov.in/sebi_data/faqfiles/aug-2024/1723794842213.pdf"
  - title: "Cyril Amarchand Mangaldas — Corporate & Takeover Code Insights"
    url: "https://corporate.cyrilamarchandblogs.com/"
---

Every private equity buyout, strategic acquisition, and aggressive promoter stake hike in listed Indian equities runs straight through the **SEBI (Substantial Acquisition of Shares and Takeovers) Regulations, 2011**—commonly called the Takeover Code. Its core purpose is straightforward: when control or a decisive voting block changes hands, minority public shareholders deserve an equal exit opportunity at the highest price paid.

Understanding **Regulations 3, 4, and 7 (the 26% offer rule)** is essential for corporate finance desks, special-situation funds, and promoters issuing convertible instruments.

## Ownership Thresholds That Trigger Reporting and Offers

SEBI layers disclosure triggers beneath mandatory offer triggers so the market sees stake accumulation in real time. Both calculations aggregate the acquirer together with all **Persons Acting in Concert (PACs)**—entities sharing a common objective to acquire shares or influence voting.

```viz
type: bars
title: "Key SEBI SAST & LODR equity ownership thresholds in India (%)"
data:
  - ["Initial disclosure trigger (Reg 29)", 5, "Report within 2 working days"]
  - ["Mandatory open offer trigger (Reg 3(1))", 25, "26% open offer required"]
  - ["Creeping annual cap (gross, 25–75%)", 5, "Max gross add per FY"]
  - ["MPS promoter ceiling (LODR)", 75, "12 months to trim post-offer"]
  - ["Delisting threshold (SEBI Delisting)", 90, "Voluntary delisting gate"]
highlight: ["Mandatory open offer trigger (Reg 3(1))"]
unit: "%"
label_width: 245
caption: "Consolidated ownership thresholds governing disclosures, mandatory open offers, public float, and delisting."
```

| Trigger Provision | Threshold / Condition | Mandatory Consequence |
|---|---|---|
| **Regulation 29(1)** | Gross holding hits **≥5%** | Exchange disclosure within 2 working days |
| **Regulation 29(2)** | Any **≥2% change** (above 5%) | Exchange disclosure within 2 working days |
| **Regulation 3(1)** | Crossing **25%** voting rights | **26% mandatory open offer** |
| **Regulation 3(2)** | **>5% gross acquisition** in 1 FY (25–75% band) | **26% mandatory open offer** |
| **Regulation 4** | Change in **control** (even <25% stake) | **26% mandatory open offer** |
| **Regulation 5** | **Indirect acquisition** of listed entity | Deemed direct offer if >80% metrics met |

## Regulation 4 Control Tests and Creeping-Limit Nuances

**Regulation 4** operates independently of share count. Even if a private equity fund acquires only 12% of a listed company, acquiring the right to appoint a majority of directors, unilaterally remove the CEO, or exercise **affirmative veto rights over routine business decisions** can constitute acquiring "control" and trigger a mandatory 26% open offer.

For existing promoters between 25% and 75%, **Regulation 3(2)** permits up to **5% gross creeping acquisition** every financial year (April 1 to March 31). Because SEBI counts **gross purchases only**, selling 4% via market block and buying 6% in the same year breaches the cap and forces a full open offer. Note also that **allotments of equity via preferential issues or warrants** count toward both the 25% gate and the 5% creeping cap—as we detail in [preferential warrants and promoter signalling](/blog/preferential-warrants-promoter-signalling-india/).

## The Open Offer Execution Sequence & Pricing Floor

Once a trigger fires, the acquirer must execute a tightly timed public tender process managed by a SEBI-registered Merchant Banker. Funds covering the offer value must sit in an **escrow account** before the Detailed Public Statement hits newspapers—25% cash/bank guarantee for the first ₹500 crore of consideration, and 10% above ₹500 crore.

```viz
type: flow
title: "Mandatory 26% SAST open offer execution workflow"
steps:
  - title: "Public Announcement (PA)"
    tag: "T Day"
    sub: "Issued on the exact date the share purchase agreement, binding resolution, or trigger event occurs."
  - title: "Detailed Public Statement (DPS)"
    tag: "T + 5 WD"
    sub: "Published in national newspapers with escrow confirmation, offer price under Reg 8, and source of funds."
  - title: "Draft Letter of Offer (DLOF) to SEBI"
    tag: "T + 10 WD"
    sub: "Filed with SEBI for regulatory vetting of pricing, indirect valuation, and past compliance history."
  - title: "Tendering Period (10 Working Days)"
    tag: "Post-SEBI"
    sub: "Public shareholders tender shares via exchange stock-broker window. Price cannot be lowered."
  - title: "Consideration Payment & Settlement"
    tag: "Close + 10 WD"
    sub: "Cash credited to accepted shareholders; unaccepted shares released back to demat accounts."
caption: "Indicative regulatory sequence under SEBI (SAST) Regulations, 2011 (WD = working days)."
```

Under **Regulation 8**, for frequently traded shares (≥10% annualized turnover in the preceding 12 calendar months), the open offer price must be **at least the highest** of:
- The **negotiated price** under the underlying agreement;
- The **volume-weighted average price (VWAP)** paid by the acquirer/PACs in the **preceding 52 weeks**;
- The **highest price** paid by the acquirer/PACs in the **preceding 26 weeks**; and
- The **60-trading-day VWAP** on the stock exchange where maximum volume occurred prior to the PA date.

::: example Illustrative Regulation 8 Pricing Floor Check
Suppose a strategic buyer signs an SPA to buy a 28% promoter stake at **₹420/share** (triggering Reg 3(1)). Its 60-day VWAP is **₹445**, its 26-week high purchase price is ₹410, and its 52-week VWAP is ₹390. Even though the seller accepted ₹420, public shareholders **must be offered at least ₹445/share**—the highest of the four Regulation 8 benchmarks.
:::

::: warn Post-Offer Breach of 75% Minimum Public Shareholding
If a successful 26% open offer pushes promoter/acquirer ownership to 88%, the company breaches LODR Minimum Public Shareholding norms. Regulators grant **12 months** to sell down to 75%—typically executed via the [exchange-window Offer for Sale (OFS) mechanism](/blog/offer-for-sale-exchange-window-ofs-mechanism/) or secondary institutional placements.
:::

## Key Exemptions Under Regulation 10 & Indirect Acquisitions

Not every share transfer that crosses 25% requires a public open offer. **Regulation 10** provides targeted automatic exemptions designed to avoid penalising genuine internal restructurings or court-sanctioned corporate actions. The most widely used exemptions cover **inter-se transfers** among qualifying immediate relatives or promoters named continuously in shareholding patterns for at least three years (provided the price stays within 25% of the Regulation 8 benchmark), **rights-issue entitlements**, **buyback-induced passive creeping**, and **NCLT-sanctioned schemes of arrangement** meeting specific voting and cash-component limits.

By contrast, **Regulation 5 (Indirect Acquisitions)** prevents acquirers from bypassing Indian open-offer rules through offshore holding structures. If a multinational buys a foreign parent that owns a listed Indian subsidiary, and the Indian unit represents **over 80%** of the global deal's net asset value, sales turnover, or market capitalisation, SEBI treats the transaction as a **deemed direct acquisition**—requiring immediate Public Announcement and full 26% open-offer compliance in India.

## How Event-Driven Desks Trade Indian Open Offers

Once a Detailed Public Statement (DPS) hits the tape, an open offer turns into a **probability-weighted arbitrage trade** comparing the live market price against the fixed offer price and expected **acceptance ratio**. If the acquirer owns 40% and seeks 26% from public shareholders holding 60%, the worst-case acceptance ratio (assuming 100% of public shares tender) is **26% ÷ 60% = 43.3%**. Disciplined desks model three variables before sizing:

1. **Acceptance ratio realism:** Long-term domestic mutual funds and passive index funds often abstain when the offer price sits near fair value, lifting the practical acceptance ratio for tendering investors.
2. **Post-offer price fade:** Unaccepted shares returned to your demat account face immediate downside risk if the acquirer merely wanted control and the stock previously traded up on tender demand.
3. **Timing & regulatory drag:** SEBI observation letters, RBI approvals (for banks/NBFCs), and Competition Commission of India (CCI) clearances can stretch settlement from 60 days to over 6 months—compressing annualised IRR.
