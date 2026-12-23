---
slug: promoter-pledge-bulk-block-deal-alert-bot
title: "Automating NSE and BSE Promoter Pledge, Bulk Deal, and Block Deal Alerts"
seo_title: "Promoter Pledge, Bulk & Block Deal Alert Bot Guide"
short: "Pledge, bulk & block deal alert bot"
description: "Guide to automating daily NSE and BSE promoter pledge, SAST encumbrance, bulk deal, and block deal alerts in Python and Slack."
cluster: automation
level: beginner
order: 31
date: '2026-12-23'
keywords: [promoter pledge alert bot python, nse bulk deal block deal tracker, sast regulation 31 pledge alert, automate bse corporate announcements, indian stock governance alerts, promoter selling slack bot]
answer: "Automating NSE and BSE promoter pledge, bulk deal, and block deal alerts pulls daily exchange end-of-day CSVs and event-driven SAST disclosures, filters rows against a portfolio or watchlist ISIN table, removes intraday algorithmic noise, and delivers ranked Slack, Teams, or email digests before the next morning's market open."
takeaways:
  - "Most bulk deal feeds are dominated by HFT intraday round-trips; net-quantity filtering removes roughly 70% of useless alert noise."
  - "Promoter pledge creations and invocations (SAST Reg 31) require same-day escalation for portfolio holdings because forced selling cascades rapidly."
  - "Separate genuine secondary-market promoter exits from benign inter-se transfers between promoter family trusts."
  - "A lightweight Python script scheduled via cron or GitHub Actions runs reliably on minimal cloud cost with zero complex infrastructure."
faq:
  - q: "What is the difference between a bulk deal and a block deal on NSE/BSE?"
    a: "A bulk deal involves trades where total quantity traded by a single client exceeds 0.5% of a company's listed equity shares during regular trading hours. A block deal occurs in a dedicated short exchange window with a minimum order size of ₹10 crore, typically arranged directly between institutional counterparties."
  - q: "How do I filter out HFT and intraday arbitrageurs from bulk deal alerts?"
    a: "Match buy and sell rows on the same `(trade_date, symbol, client_name)`. If a client both bought and sold roughly identical quantities (e.g., `abs(buy_qty - sell_qty) / max(buy_qty, sell_qty) < 0.10`), tag the record `INTRADAY_NOISE` and suppress it from priority alerts."
  - q: "When must promoters disclose new share pledges or releases in India?"
    a: "Under SEBI SAST Regulations (Regulation 31), promoters must disclose creation, release, or invocation of share encumbrances—including non-disposal undertakings (NDUs) and pledges—to both stock exchanges and the company within 7 working days of the event."
  - q: "Do I need a paid data feed to run a pledge and bulk-deal bot?"
    a: "For low-frequency daily digests on a personal or family-office watchlist, official exchange daily report files and permitted disclosure feeds (respecting terms of use and rate limits) often suffice. Funds needing guaranteed SLAs and historical backfills typically pair exchange checks with a licensed Indian data vendor."
cta:
  heading: "Want real-time governance alerts for your holdings?"
  body: "Goldfib Capital sets up automated pledge, SAST insider-trade, and institutional bulk/block deal monitors directly inside your team's Slack or email."
  subject: "Pledge & bulk deal alert enquiry"
sources:
  - title: "SEBI — SAST Regulations (Substantial Acquisition of Shares & Takeovers)"
    url: "https://www.sebi.gov.in/legal/regulations/apr-2024/securities-and-exchange-board-of-india-substantial-acquisition-of-shares-and-takeovers-regulations-2011-last-amended-on-november-09-2021-_82829.html"
  - title: "NSE India — Daily Bulk & Block Deals Reports"
    url: "https://www.nseindia.com/report-detail/display-bulk-and-block-deals"
  - title: "BSE India — Bulk & Block Deals Disclosures"
    url: "https://www.bseindia.com/markets/equity/EQReports/bulk_deals.aspx"
---

Promoter distress rarely begins in an earnings call—it shows up weeks earlier in **pledge invocation notices**, sudden **block-deal supply**, and unexplained **promoter encumbrances**. Waiting for quarterly shareholding patterns leaves a 90-day blind spot. Fortunately, setting up a reliable daily alert bot for Indian governance and flow events takes less than a day and requires no machine learning at all.

For deeper quarterly ownership context behind these daily signals, pair this bot with our [automated shareholding pattern diff tracker](/blog/automated-shareholding-pattern-diff-tracker/).

## Daily alert schedule around Indian market hours

Timing matters: block deals happen early, bulk deals settle post-close, and SAST/PIT disclosures trickle in until late evening. Align your cron jobs to the exchange rhythm rather than polling aggressively every minute.

```viz
type: timeline
title: "Daily monitoring schedule for Indian governance & flow alerts"
events:
  - when: "09:15 IST"
    title: "Morning Block Deal check"
    sub: "Inspect morning block-window prints (minimum ₹10 Cr per trade) against portfolio and watchlist ISINs."
  - when: "15:00 IST"
    title: "Afternoon Block Deal window"
    sub: "Capture second session institutional crosses; cross-tag known domestic MFs, PE funds, and sovereign wealth buyers."
  - when: "18:30 IST"
    title: "End-of-day Bulk Deal ingestion"
    sub: "Pull NSE/BSE bulk deals (>0.5% equity), net buy vs sell rows per client, and strip intraday HFT round-trips."
    hl: true
  - when: "20:00 IST"
    title: "SAST Reg 31 & PIT Reg 7 filings"
    sub: "Scan new promoter pledge creations, releases, invocations, and KMP insider trades; classify severity (Critical / Watch / Info)."
    hl: true
  - when: "08:00 IST"
    title: "Pre-market consolidated digest"
    sub: "Deliver clean ranked table to Slack/Email before market open; escalate Critical pledge invocations immediately upon detection."
caption: "Event cadence aligned to NSE/BSE market structure so portfolio managers wake up to ranked, noise-free signals."
```

## Separating real signals from daily feed noise

If you forward raw bulk-deal CSVs straight into Slack, analysts mute the channel inside a week. Quant market-makers such as proprietary desks routinely buy and sell 0.8% of a liquid mid-cap on the same day. Three simple rules dramatically boost signal-to-noise ratio.

| Event type | Raw daily noise source | Deterministic filter rule | Priority level |
|---|---|---|---|
| Bulk Deal (`>0.5%`) | HFT intraday buy-and-sell round-trips | Suppress if `abs(buy_qty - sell_qty) / max(buy_qty, sell_qty) < 0.15` | Medium (Long-only net flows) |
| Block Deal (`≥ ₹10 Cr`) | Routine ETF/index rebalances | Flag when `trade_value >= ₹25 Cr` or buyer/seller is a Promoter / PE sponsor | High (Supply overhang check) |
| Pledge Creation | Existing pledge renewals / lender switch | Compare post-event `total_encumbered_pct` vs prior snapshot; alert if net jump `> 0.5%` | High / Critical |
| Pledge Invocation | Forced lender liquidation | Zero filter—**always alert immediately** with % of promoter holding invoked | Critical (Red banner) |
| Promoter Inter-se Transfer | Estate planning between family trusts | Tag `INTER_SE` if `promoter_group_net_change == 0`; suppress red warning | Low (Log only) |

```viz
type: columns
title: "Illustrative: daily bulk deal alerts before vs after noise filtering"
unit: " alerts"
data:
  - ["Raw NSE/BSE rows", 64]
  - ["Matched to 250-stock universe", 21]
  - ["Net non-HFT flows", 8]
  - ["Actionable (>₹25 Cr / promoter)", 3]
highlight: ["Actionable (>₹25 Cr / promoter)"]
caption: "Illustrative daily reduction across a 250-stock Indian research universe. Filtering out intraday round-trips turns a noisy dump into three crisp morning reads."
```

## Minimal Python deduplication and netting snippet

Store every processed event in SQLite or PostgreSQL using a composite primary key `(trade_date, exchange, isin, client_name, side, quantity)` so re-running a failed cron job never sends duplicate messages.

    import pandas as pd

    def filter_net_bulk_deals(df: pd.DataFrame, watchlist: set[str]) -> pd.DataFrame:
        scoped = df[df["isin"].isin(watchlist)].copy()
        scoped["signed_qty"] = scoped.apply(
            lambda r: r["qty"] if r["side"].upper() == "BUY" else -r["qty"], axis=1
        )
        netted = (
            scoped.groupby(["trade_date", "isin", "symbol", "client_name"], as_index=False)
            .agg(
                gross_qty=("qty", "sum"),
                net_qty=("signed_qty", "sum"),
                vwap=("price", "mean"),
            )
        )
        netted["net_ratio"] = netted["net_qty"].abs() / netted["gross_qty"].clip(lower=1)
        # Drop intraday HFT round-trips where net exposure is under 15% of gross volume
        return netted[netted["net_ratio"] >= 0.15].sort_values("net_qty")

::: warn Watch non-disposal undertakings (NDUs) alongside classic pledges
Aggressive borrowers sometimes structure share-backed debt using **Non-Disposal Undertakings (NDUs)** or indirect offshore holding-company covenants instead of formal demat pledges. SEBI Reg 31 captures encumbrances broadly—parse the `nature_of_encumbrance` column explicitly, not just rows containing the word *"pledge"*.
:::

## Deploying cleanly and responsibly

Always respect exchange terms of use, apply sensible timeouts and rate limits, and cache raw daily CSVs locally for historical backtesting. Running this monitor inside a single scheduled container or serverless cron job costs under ₹500–₹1,500 per month (illustrative cloud cost) and immediately protects capital against silent governance blow-ups.

To keep your alert channel trusted by senior portfolio managers, enforce a strict three-tier severity ladder. **Critical** (red banner, immediate ping) fires solely for pledge invocations, sudden promoter pledges crossing 5% of holding, or promoter secondary sales above ₹25 crore on active portfolio positions. **Watch** (morning digest table) captures net institutional bulk/block accumulation and KMP insider trades above ₹1 crore. **Log-Only** (stored silently in SQLite/PostgreSQL without Slack noise) archives intraday round-trips, pledge renewals, and benign inter-se family trust transfers.

## Turning raw deal logs into institutional buyer tracking

After six months of clean archived bulk and block deal records, you unlock far more than defensive governance alerts. Join historical `client_name` buyers against forward 30-, 90-, and 180-day excess returns to see which domestic PMS houses, AIFs, or marquee individual investors demonstrate repeatable timing in Indian small- and mid-caps. Adding a simple `known_investor_tags` lookup table enriches every morning alert automatically—transforming a generic line reading *"ABC Trustee Ltd bought 1.2% at ₹412"* into crisp context showing the fund house's prior track record and current sector tilt.

When ready to expand into regulatory filings beyond ownership, add our [SEBI, RBI & IFSCA circular monitoring pipeline](/blog/sebi-rbi-circular-monitoring-automation/) alongside your [research desk stack](/blog/research-desk-cost-india/).
