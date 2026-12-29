---
slug: daily-morning-note-workflow-research-desk
title: "Daily Morning Note Workflow for an Indian Equity Research Desk"
seo_title: "Daily Morning Note Workflow | Equity Research Desk"
short: "Daily morning note workflow"
description: "Practical 60-minute morning note SOP for Indian equity research desks covering BSE/NSE filings, macro cues, analyst bullets and committee prep."
cluster: talent
level: beginner
order: 27
date: '2026-12-23'
keywords:
  - daily morning note workflow
  - equity research morning meeting India
  - NSE BSE overnight filings checklist
  - research desk morning SOP
  - how to write morning equity brief
  - junior analyst morning routine India
answer: "A disciplined morning note workflow for an Indian equity research desk runs in a tight 60-minute window before the 9:15 AM IST market open: scan overnight BSE/NSE corporate filings and global macro cues, separate material thesis news from routine noise, write three 2-line analyst takeaways with links to primary sources, circulate the brief before the morning call, and log follow-up tasks."
takeaways:
  - "Start with primary exchange filings (BSE/NSE announcements, bulk/block deals, credit ratings) before reading headlines or social feeds."
  - "Every bullet in a morning note should answer three questions: what happened, why it matters to earnings/valuation, and what action (if any) follows."
  - "Cap the desk note at one scannable page; anything longer belongs in a standalone flash note or weekly pack."
  - "Track 'noise vs signal' ruthlessly—skip routine board-meeting intimations and ceremonial press releases."
faq:
  - q: "What time should a morning note hit portfolio managers' inboxes in India?"
    a: "Aim for 8:15–8:30 AM IST—early enough for PMs to read it before an 8:45 AM morning huddle and well ahead of the 9:00 AM pre-open session and 9:15 AM cash-market open on NSE and BSE."
  - q: "Which overnight global indicators matter most for Indian equities?"
    a: "Focus on US 10-year Treasury yields, US Dollar Index (DXY), Brent crude oil, GIFT Nifty futures, key FX pairs (USD/INR), and overnight earnings or guidance from global peers in IT, pharma, metals, and autos."
  - q: "How should junior analysts handle a sudden mid-morning filing?"
    a: "Do not wait for the next morning note. Send a crisp 3-line Slack/Teams/email alert summarizing the filing, quantitative impact (e.g., order size as % of annual revenue), and a direct link to the PDF on BSE/NSE."
  - q: "How many stocks can one junior analyst monitor cleanly each morning?"
    a: "With structured exchange-alert filters (RSS, NSE/BSE watchlists, or Python scrapers), one analyst can scan 25–40 watchlist names reliably in 20 minutes without missing material disclosures."
cta:
  heading: "Want a sharper daily research cadence for your team?"
  body: "Goldfib analysts run structured pre-market filing scans, earnings calendars, and crisp morning briefs tailored to Indian equity funds and family offices."
  subject: "Daily research workflow / analyst support"
sources:
  - title: "National Stock Exchange of India — Corporate Announcements"
    url: "https://www.nseindia.com"
  - title: "BSE India — Market Filings & Bulk/Block Deals"
    url: "https://www.bseindia.com"
  - title: "SEBI — Material Event Disclosure Rules (LODR Reg 30)"
    url: "https://www.sebi.gov.in"
---

On a live equity desk, the difference between a prepared portfolio manager and a reactive one is built before **9:15 AM IST**. Junior analysts often spend 90 minutes scrolling financial Twitter and news websites, then arrive at the morning call with zero primary filings read. A tight **60-minute morning note SOP** fixes that habit permanently.

## The 60-minute pre-market sequence (7:30–8:30 AM IST)

Running the exact same checklist every single trading morning reduces cognitive drag, eliminates missed corporate actions across watchlists, and guarantees the desk brief lands in every portfolio manager's inbox on time regardless of which junior analyst sits on morning rotation that week.

```viz
type: flow
title: "60-minute Indian equity desk morning note workflow"
steps:
  - title: "Macro & global peer snapshot"
    sub: "Log GIFT Nifty, US 10Y yield, DXY, Brent crude, USD/INR, and overnight results from global sector bellwethers."
    tag: "7:30–7:40 AM"
  - title: "Overnight BSE/NSE filing triage"
    sub: "Scan watchlist Reg 30 filings: order wins, capex, acquisitions, auditor exits, promoter pledges, and rating actions."
    tag: "7:40–8:00 AM"
  - title: "Verify materiality & draft 3–5 crisp bullets"
    sub: "State the raw number, % of revenue/market cap, thesis impact, and primary PDF link. Drop routine announcements."
    tag: "8:00–8:20 AM"
  - title: "Peer check & send morning brief"
    sub: "Sanity-check tickers, units (₹ Cr vs Mn), and dates; circulate 1-page email/doc ahead of the 8:45 AM desk huddle."
    tag: "8:20–8:30 AM"
  - title: "Log live follow-ups post-open"
    sub: "Convert complex items (large M&A, credit downgrades, Q&A triggers) into same-day deep-dive tickets."
    tag: "8:45 AM+"
caption: "Standard 60-minute IST pre-market routine for junior analysts supporting an Indian long-only fund, PMS, or family office research desk."
```

Automating step 2 with a watchlist alert script or clean exchange RSS tracker frees fifteen full minutes for reading actual filing PDFs rather than clicking manually across dozens of company pages.

## Separating signal from morning noise

Under **SEBI LODR Regulation 30**, Indian listed companies file thousands of disclosures every single week—many completely immaterial to intrinsic value or earnings estimates. Junior analysts earn desk trust rapidly by filtering aggressively so senior portfolio managers only see disclosures that alter cash flows, balance-sheet risk, or governance.

| Always Flag (Signal) | Usually Skip (Noise) |
| --- | --- |
| Order wins `>3%` of trailing annual revenue | Routine newspaper ad copies of board notices |
| Credit rating upgrades, downgrades, or watch changes | Investor conference attendance schedules |
| Promoter share pledge / release or bulk/block trades | CSR awards and marketing press releases |
| KMP / CFO / Statutory Auditor resignation | Duplicate trading-window closure notices |
| Equity dilution, QIP, preferential issue, buyback | Minor ESOP allotments (`<0.1%` equity) |
| Regulatory notices, tax demands `>2%` of net worth | Re-hashing of already published quarterly slides |

::: note
**The 3-line bullet formula:** *(1) Fact + primary link:* "ABC Infra won a `₹640 Cr` highway EPC contract (BSE filing)." *(2) Scale:* "Equals `~22%` of FY26E revenue; lifts order book to `2.9×` sales." *(3) Takeaway:* "Positive for FY27 visibility; confirm working-capital terms on next call."
:::

## How much time each source deserves

Not every morning reading source contributes equal analytical edge before market open. The **illustrative** attention split below shows how a disciplined Indian equity desk allocates its primary twenty-minute pre-market reading block across filings, macro indicators, credit actions, and peer news before touching secondary commentary.

```viz
type: bars
title: "Illustrative: time share across morning research inputs"
data:
  - ["BSE/NSE Reg 30 filings", 40]
  - ["Macro, FX & commodities", 20]
  - ["Credit rating & debt notes", 15]
  - ["Global peer results", 15]
  - ["Sell-side headlines / press", 10]
max: 100
unit: "%"
label_width: 220
highlight: ["BSE/NSE Reg 30 filings", "Credit rating & debt notes"]
caption: "Illustrative allocation of pre-market research attention. Primary corporate disclosures and credit actions dominate secondary market commentary."
```

Reading credit rating rationales (CRISIL, ICRA, CARE, India Ratings) alongside exchange filings frequently flags liquidity stress, client concentration, or debt-covenant pressure weeks before equity commentary notices.

## Illustrative 1-page morning note skeleton

Keep the daily morning layout strictly identical every single trading day so busy portfolio managers know immediately where to scan inside five seconds—without scrolling past boilerplate disclaimers, repetitive macro essays, or decorative banners. Every section below occupies one tight, predictable block on a single email screen.

- **Header stamp:** Date (`YYYY-MM-DD`), IST send time, analyst on rotation, and one-line overnight macro tape (`GIFT Nifty | US 10Y | DXY | Brent | USD/INR`).
- **Top 3–5 material filing bullets:** Ticker, company, action tag (`Positive / Negative / Monitor`), two-line quantified impact, and direct BSE/NSE PDF link.
- **Upcoming catalysts (next 5 trading days):** Board meetings, scheduled concalls, dividend ex-dates, monthly auto/bank business updates, and key macro releases (CPI, IIP, RBI MPC).
- **Open follow-up tracker:** Two or three items assigned to desk analysts requiring same-day channel checks, model updates, or senior discussion during the 8:45 AM huddle.

::: example
**Illustrative overnight triage outcome:** Out of 18 overnight exchange announcements across a 35-stock watchlist, 14 typically turn out to be routine intimations or trading-window notices, 2 merit one-line "Monitor" mentions, and only 2 genuinely move FY estimates or risk assessments enough to deserve full morning-call discussion.
:::

## Keeping the desk archive searchable

Save every morning note in a dated folder or structured Notion/Markdown log (`YYYY-MM-DD.md`) tagged consistently with stock tickers. Six months later, that chronological trail becomes an invaluable thesis journal—showing exactly when guidance softened, when promoter buying clustered, and how the desk reacted in real time.

Add a quick **weekly Friday digest** summarizing the week's five most consequential filings plus any unresolved open items. Over a full year, those fifty-two digests turn into a living institutional memory that helps newly hired junior analysts ramp onto covered sectors in days rather than months.

When a morning filing requires rapid model work—such as an acquisition, capacity expansion, or QIP dilution—spin up a clean single-sheet update immediately rather than letting the observation disappear inside chat threads. Include a one-line cross-reference showing whether the event affects *only near-term sentiment* or *long-term intrinsic value*.

For newly hired junior analysts, keep a permanent **morning glossary sheet** recording each covered company's exact NSE ticker, BSE scrip code, fiscal year-end, key raw material, top customer concentration risk, and investor-relations contact email. Having those six reference items open beside the exchange filings portal cuts morning verification time in half during your first thirty days on the desk.

Pair this routine with our [fact-checking and primary-sources protocol](/blog/fact-checking-primary-sources-analyst-protocol/), use the [earnings preview note template](/blog/earnings-preview-note-template-indian-stocks/) during quarterly season, and keep every bullet razor-sharp with [plain-English investment memo writing](/blog/writing-plain-english-investment-memos/).
