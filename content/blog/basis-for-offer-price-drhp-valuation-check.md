---
slug: basis-for-offer-price-drhp-valuation-check
title: "Reading the Basis for Offer Price Section in an Indian DRHP (Valuation Check)"
seo_title: "Basis for Offer Price in DRHP: IPO Valuation Guide"
short: "DRHP Basis for Offer Price check"
description: "Audit the Basis for Offer Price section in an Indian DRHP/RHP: EPS, RoNW, NAV, cherry-picked listed peers, and SEBI's mandatory KPI & WACA disclosures."
cluster: ipo
level: intermediate
order: 38
date: '2026-12-23'
keywords: [Basis for Offer Price DRHP, IPO valuation check India, WACA disclosure RHP SEBI, KPI disclosure IPO SEBI, cherry picked peers DRHP, RoNW EPS NAV IPO analysis]
answer: "The Basis for Offer Price chapter in an Indian DRHP or RHP explains how bankers justify the IPO price band using four quantitative ratios (EPS, P/E, RoNW, NAV), a peer-group comparison table, and—under SEBI's 2022 KPI rules—Key Performance Indicators plus Weighted Average Cost of Acquisition (WACA) from recent private rounds. Auditing those tables catches cherry-picked comps and steep pre-IPO markups immediately."
takeaways:
  - "Peer table scrutiny: always check whether the issuer compares itself to high-multiple sector giants while omitting lower-multiple direct competitors with similar size and margins."
  - "WACA reality check: SEBI forces disclosure of primary/secondary share prices paid by investors over the prior 18 months—revealing exact markups baked into the IPO band."
  - "KPIs replace vague storytelling: since 2022, issuers must disclose operational KPIs (unit economics, churn, take-rate) audited alongside peer comparisons—even for loss-making tech firms."
  - "Weighted-average EPS distortion: check whether a sudden 3x PAT weight on the latest FY masks flat or loss-making years in FY-2 and FY-3."
faq:
  - q: "Why are P/E and valuation figures left blank inside the DRHP Basis for Offer Price chapter?"
    a: "Because the price band is only finalised 2 working days before the public issue opens, the DRHP leaves the price-dependent slots marked '[●]'. You only get the completed P/E, Price/Book, and exact WACA-to-floor-price multiples inside the Price Band Advertisement and final Prospectus."
  - q: "What is SEBI's 2022 KPI and WACA disclosure rule?"
    a: "Following backlash over loss-making new-age IPOs in 2021, SEBI amended ICDR rules requiring every issuer to disclose: (1) all operational KPIs shared with pre-IPO investors over the past three years, (2) KPI definitions certified by a statutory auditor/CA, and (3) Weighted Average Cost of Acquisition (WACA) of recent primary and secondary transactions over the preceding 18 months."
  - q: "How does SEBI require weighted-average EPS to be computed?"
    a: "The standard ICDR weighted-average EPS puts weights of 1 (oldest FY), 2 (middle FY), and 3 (latest FY)—meaning the most recent fiscal year drives 50% of the headline figure. If earnings spiked temporarily in Year 3, the weighted EPS looks far stronger than a sustainable 3-year cycle average."
  - q: "Are issuers required to compare themselves to every competitor in the industry?"
    a: "No—the issuer and Book Running Lead Managers select the listed peer set in the Basis for Offer Price table. While legally disclosed as 'comparable based on business model and scale', investment banks frequently pick premium-multiple leaders (say 65x P/E) rather than closest-margin peers (say 22x P/E)."
cta:
  heading: "Want an independent valuation tear-down before subscribing to an RHP?"
  body: "Goldfib rebuilds unbiased peer sets, normalises cyclical margins, and audits WACA markups in crisp pre-IPO investment memos."
  subject: "IPO valuation tear-down enquiry"
sources:
  - title: "SEBI (ICDR) Regulations, 2018 — Basis for Issue Price & KPI Disclosure Norms"
    url: "https://www.sebi.gov.in/legal/regulations/sep-2018/securities-and-exchange-board-of-india-issue-of-capital-and-disclosure-requirements-regulations-2018-last-amended-on-may-17-2024-_40328.html"
  - title: "SEBI Press Release — Disclosure of KPIs & Price Based on Past Transactions (2022)"
    url: "https://www.sebi.gov.in/"
---

Every investment banker knows the single page retail and institutional buyers screenshot first when an IPO price band hits the wires: **Basis for Offer Price**. Yet read straight off the page without adjustment, that chapter is built as an advocacy brief—designed to make the upper price band look "modestly discounted to listed peers."

With five disciplined checks—**peer substitution, weighted-EPS normalisation, KPI audit, NAV dilution, and WACA comparison**—you can strip out banker framing in fifteen minutes and see the true valuation multiple you are paying.

## The Five Core Tables Inside Basis for Offer Price

| Subsection | What Issuers Show | Common Banker Framing Trap | Institutional Adjustment |
|---|---|---|---|
| **Weighted Avg EPS** | 3-year EPS weighted `1 : 2 : 3` | Latest peak-cycle FY drives **50%** of EPS | Compute **3-yr simple avg** & mid-cycle margin EPS |
| **P/E vs Industry** | Min / Max / Avg industry P/E | Cherry-picking a single **80x P/E leader** | Rebuild peer set matching **ROCE & scale** |
| **RoNW (Return on Net Worth)** | Post-tax PAT ÷ Net Worth | Low pre-IPO equity inflates RoNW | Recalculate **post-fresh-issue RoNW** (diluted!) |
| **NAV per Share** | Pre-IPO vs Post-IPO book value | Fresh issue jumps NAV—looks "cheap" | Strip out goodwill & check **P/TBV** |
| **WACA (18-mo deals)** | Last 18-mo primary/secondary price | Often buried under footnotes | Divide **Cap Price ÷ WACA** to see PE markup |

```viz
type: columns
title: "Illustrative cherry-picked peer table vs unbiased closest-comp P/E multiple (x)"
data:
  - ["Market Leader (Banker Comp)", 68]
  - ["Issuer @ Upper Band", 44]
  - ["Mid-Cap Peer A (Omitted)", 26]
  - ["Mid-Cap Peer B (Omitted)", 22]
  - ["True Comp Median", 24]
highlight: ["Issuer @ Upper Band", "True Comp Median"]
unit: "x"
caption: "Illustrative check: at 44x P/E the issuer looks '35% cheaper' than a 68x leader—yet 83% costlier than true scale-matched peers (24x)."
```

## Auditing WACA: What Smart Money Paid 12 Months Ago

Introduced by SEBI in late 2022, the **WACA (Weighted Average Cost of Acquisition)** table is the single sharpest truth serum in any Indian prospectus. It obligates the company to disclose:
- Primary share issuances over the **18 months** before RHP filing (excluding employee ESOPs/bonus splits), and
- Secondary share transfers (≥5% of pre-issue equity in one/combined transactions) over the same window—plus the **lowest and highest prices** paid in recent private rounds.

::: example Illustrative WACA vs IPO Price Band Check
Suppose SaaSify files an RHP priced at **₹480–₹500/share** (market cap ₹4,000 crore, **12x trailing revenue**). Opening the WACA table reveals:
- **Primary Series D (14 months ago)**: ₹210/share (post-bonus adjusted).
- **Secondary PE block (7 months ago)**: ₹295/share.
- **Pre-IPO placement (3 months ago)**: ₹390/share (see how [pre-IPO placements reshape pricing](/blog/pre-ipo-placement-pricing-impact-drhp/)).

At **₹500**, public buyers pay **2.38x** the Series D price, **1.69x** the 7-month-old PE secondary, and **1.28x** the 3-month-old pre-IPO deal. Ask bluntly: **did ARR, net dollar retention, and EBITDA margin expand by 69% in seven months?** If revenue grew 28%, multiple expansion—not business progress—accounts for most of the markup.
:::

```viz
type: bars
title: "Illustrative price-per-share progression: private rounds to IPO upper band (₹/share)"
data:
  - ["Series D (T-14 mo)", 210]
  - ["PE Secondary Block (T-7 mo)", 295]
  - ["Pre-IPO Placement (T-3 mo)", 390]
  - ["IPO Upper Price Band (T-0)", 500]
highlight: ["IPO Upper Price Band (T-0)"]
prefix: "₹"
caption: "Illustrative WACA step-up chart: compare each jump against actual revenue and EBITDA growth across the same months."
```

## Five-Minute Checklist for Auditing Operational KPIs

For asset-light or loss-making **Regulation 6(2)** companies where P/E is negative or meaningless, SEBI's mandatory **Key Performance Indicators (KPIs)** table becomes the valuation core:
1. **Cross-check definitions**: Are "Gross Merchandise Value (GMV)", "Net Revenue", or "Active Users" defined identically across the issuer and listed peers—or does the issuer count cancelled, free, or heavily subsidised orders?
2. **Test profit conversion per unit**: Contribution margin before marketing often looks flattering; demand **EBITDA minus ESOP expense minus leases (Ind AS 116)** alongside free cash flow conversion.
3. **Spot discontinued KPIs**: Look closely at footnotes listing KPIs *shared earlier with VC investors* that management tried to omit or redefine before listing—dropped metrics almost always signal softening growth or rising churn.
4. **Watch fresh-issue dilution on RoNW & EPS**: Run **post-issue fully diluted shares** rather than legacy pre-IPO share count. Raising ₹1,000 crore of fresh cash immediately swells book equity—cutting reported RoNW steeply until capital deploys into full-utilisation factories.
5. **Reconcile Price Band Ad to DRHP comps**: Remember that between DRHP filing and RHP launch, peer stocks may have de-rated 20% while banker narrative stayed frozen. Pull *live* Bloomberg/NSE closing multiples on launch day rather than quoting stale peer P/Es printed six months earlier inside the draft prospectus.

## Rebuilding Your Own Fair-Value Band in Three Steps

Institutional analysts rarely spend time debating banker footnotes—they rebuild fair value cleanly from raw restated financials:
- **Step 1 — Pick 4–6 honest comps**: Match revenue scale (within 0.3x–3x), EBITDA margin profile, asset intensity, and 3-year ROCE rather than chasing category leaders with decades-long moats.
- **Step 2 — Normalise FY+1 and FY+2 earnings**: Strip out one-time pre-IPO margin spikes, subsidies, or abnormal inventory gains—check cash-flow conversion across all three historical fiscal years first.
- **Step 3 — Demand an IPO discount to secondary comps**: Because primary buyers take execution friction, anchor-unlock volatility, and shorter public-reporting history, disciplined desks typically demand a **15%–25% valuation discount** to seasoned listed peers—never a scarcity premium.

::: note Always Check Post-Issue Market Cap vs Enterprise Value
High-debt issuers routinely look "cheap on P/E" or "cheap on Price/Sales" until you add net debt—and cash-rich fresh issues look "expensive on P/E" before adjusting for newly raised treasury cash! Always compute **Enterprise Value (`Market Cap + Post-IPO Debt − Post-IPO Cash`)** before comparing EV/EBITDA or EV/Sales across peers.
:::

Pair this chapter immediately with [mining DRHP risk factors & litigation](/blog/drhp-risk-factors-litigation-mining-guide/) and our master [DRHP reading checklist](/blog/how-to-read-drhp-sebi-prospectus-checklist/) before committing capital—because great companies bought at 2x peer multiples still suffer painful [post-IPO drawdowns](/blog/post-ipo-underperformance-india-why-stocks-crash/). When a prospectus forces management to hide behind cherry-picked comps, inflated weighted-average EPS, and unexplained WACA markups, walking away from the primary book costs zero rupees—and secondary markets almost always offer cleaner entry multiples after lock-in supply clears. Disciplined valuation checks compound quietly across every IPO cycle you participate in—saving capital from narrative hype while preserving liquidity for genuine mispricings.
