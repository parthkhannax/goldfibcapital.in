---
slug: dividend-earnings-calendar-webhook-engine
title: "Building a Dividend and Earnings Calendar Webhook Engine"
seo_title: "Dividend & Earnings Calendar Webhook Engine Guide"
short: "Dividend & earnings webhook engine"
description: "Set up an automated dividend, ex-date, and board-meeting calendar webhook engine for Indian equities pushing clean Slack and email alerts."
cluster: automation
level: beginner
order: 49
date: '2026-12-23'
keywords: [dividend calendar webhook python, earnings date alert bot India, NSE corporate action automation, ex-date reminder family office, board meeting slack webhook, equity watchlist event tracker]
answer: "A dividend and earnings calendar webhook engine polls exchange corporate-announcement and corporate-action feeds on a schedule, deduplicates upcoming board-meeting dates, dividend record dates, and splits against a watchlist database, and fires idempotent Slack, Teams, or email webhooks at fixed lead times (T-7, T-1, and announcement day) so analysts never miss an action date."
takeaways:
  - "Store every corporate event with a deterministic unique key `(isin, event_type, record_date)` to stop duplicate reminder spam."
  - "Send tiered alerts: T-7 days for positioning review, T-1 for ex-date awareness, and immediate dispatch when board-meeting dates shift."
  - "Track both Indian NSE/BSE intimation dates (LODR Reg 29) and actual ex-dates under T+1 settlement rules."
  - "Separate watchlist maintenance from alerting code so analysts add or mute tickers in a simple CSV or sheet."
faq:
  - q: "How far in advance do Indian companies announce earnings dates?"
    a: "Under SEBI LODR Regulation 29, listed entities must give prior intimation to stock exchanges at least five clear days in advance of a board meeting approving quarterly or annual financial results (excluding the intimation and meeting dates)."
  - q: "Why do dividend record dates and ex-dates differ?"
    a: "Under India's T+1 equity settlement cycle, the ex-date generally aligns with the record date; investors must buy shares at least one trading day before the ex-date to qualify for the dividend payout."
  - q: "What happens if a company postpones its board meeting?"
    a: "If you key rows only by `(isin, event_type, meeting_date)`, a postponement creates a second orphan event. Key active earnings events by `(isin, fiscal_quarter, 'earnings_meeting')`, update the date field on revision, and post an explicit `RESCHEDULED` webhook."
  - q: "Can a small family office run this without complex cloud infrastructure?"
    a: "Yes. A single scheduled Python script running twice daily on a lightweight VM or GitHub Actions runner backed by SQLite or PostgreSQL easily handles 100 to 500 watchlist tickers at minimal monthly cost."
cta:
  heading: "Missed an ex-date or surprise board meeting?"
  body: "Goldfib Capital sets up clean, noise-free Slack and email calendar bots tracking dividends, splits, AGMs, and results dates for your holdings."
  subject: "Calendar webhook engine enquiry"
sources:
  - title: "NSE India — Corporate Actions Filings"
    url: "https://www.nseindia.com/companies-listing/corporate-filings-actions"
  - title: "BSE India — Corporate Actions"
    url: "https://www.bseindia.com/corporates/corporate_act.aspx"
  - title: "SEBI — LODR Regulation 29 Prior Intimation"
    url: "https://www.sebi.gov.in/legal/regulations/may-2024/securities-and-exchange-board-of-india-listing-obligations-and-disclosure-requirements-regulations-2015-last-amended-on-may-17-2024-_83476.html"
---

Missing an ex-dividend date before an options roll, discovering a covered mid-cap reported results yesterday, or forgetting a record date for a buyback creates avoidable operational embarrassment. A lightweight **dividend and earnings calendar webhook engine** replaces manual exchange checks with reliable, deduplicated alerts routed directly into Slack, Microsoft Teams, or Google Calendar.

## Event lifecycle from intimation to payout

Every Indian corporate event follows a predictable timeline from initial exchange intimation to cash settlement. Designing reminders around those natural milestones keeps notifications calm and actionable rather than flooding analyst channels every hour.

```viz
type: timeline
title: "Illustrative: webhook alert cadence for a covered-stock corporate event"
events:
  - when: "Day 0"
    title: "Board-meeting intimation parsed"
    sub: "LODR Reg 29 filing detected; creates event row for `(isin, quarter, earnings_meeting)` and fires immediate calendar-sync webhook."
  - when: "T - 7 days"
    title: "Pre-results / pre-action digest"
    sub: "Weekly Monday summary lists all upcoming holdings reporting earnings, dividends, or splits next week with analyst owner tags."
  - when: "T - 1 day"
    title: "Ex-date & position checkpoint"
    sub: "Sends targeted morning reminder before 09:00 IST for dividend ex-dates, bonus ratios, or rights entitlements requiring action."
    hl: true
  - when: "Event day"
    title: "Post-meeting outcome watch"
    sub: "Tags event `AWAITING_FILING` and hands off seamlessly to the automated earnings flash or dividend-yield update job."
  - when: "T + 30 days"
    title: "Payout / credit reconciliation"
    sub: "Optional family-office trigger verifying actual dividend cash credit against expected net-of-TDS receivable."
caption: "Illustrative alert cadence designed to surface decisions early while avoiding redundant intraday pings."
```

## Alert taxonomy and channel routing

Not every alert belongs in `#all-portfolio`. Splitting high-urgency revisions from routine weekly digests prevents analysts from muting the entire bot halfway through May results season.

```viz
type: donut
title: "Illustrative: annual calendar webhook events across a 100-stock watchlist"
center: "780"
center_sub: "events / year"
data:
  - ["Quarterly results meetings", 400]
  - ["Dividends (interim & final)", 165]
  - ["AGM / EGM / postal ballots", 115]
  - ["Investor meets / calls", 72]
  - ["Splits, bonuses & buybacks", 28]
unit: ""
caption: "Illustrative annual event mix for a diversified 100-stock Indian equity watchlist. Grouping routine items into a weekly digest cuts channel noise dramatically."
```

| Event type | Unique idempotency key | Preferred delivery channel | Lead time alert |
|---|---|---|---|
| Results board meeting | `(isin, fiscal_qtr, 'results')` | `#research-calendar` + Google Cal | Immediate + T-7 + Day-of |
| Rescheduled meeting | Same key, bumped `revision_no` | `#research-alerts` (`@owner`) | Immediate diff alert |
| Interim / final dividend | `(isin, record_date, 'div', amt)` | `#ops-corp-actions` | Immediate + T-1 ex-date |
| Split / bonus / demerger | `(isin, record_date, action_code)` | `#ops-corp-actions` + PMS desk | Immediate + T-5 + T-1 |
| Investor / analyst call | `(isin, start_iso_ts, 'concall')` | Analyst calendar `.ics` feed | T-1 day + 15 min prior |

## Minimal SQLite deduplication and Slack webhook sender

Even beginners can build a production-safe webhook engine using Python's standard library (`sqlite3`, `json`, `urllib.request`). Recording `sent_stage` inside a local database ensures a restarted cron job never re-fires yesterday's Slack alert.

    import json, sqlite3, urllib.request

    def init_db(conn: sqlite3.Connection) -> None:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS sent_alerts ("
            "event_key TEXT, stage TEXT, PRIMARY KEY (event_key, stage))"
        )

    def send_once(conn, webhook_url: str, event_key: str, stage: str, text: str) -> bool:
        cur = conn.execute(
            "INSERT OR IGNORE INTO sent_alerts (event_key, stage) VALUES (?, ?)",
            (event_key, stage),
        )
        conn.commit()
        if cur.rowcount == 0:
            return False  # already dispatched
        payload = json.dumps({"text": text}).encode("utf-8")
        req = urllib.request.Request(
            webhook_url, data=payload, headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            return 200 <= resp.status < 300

::: warn Watch IST timezone conversions
Always store timestamps in UTC inside SQLite or PostgreSQL and convert explicitly to `Asia/Kolkata` (`+05:30`) only when rendering webhook text or `.ics` invites. Naive local timestamps silently shift earnings calls by 5.5 hours when hosted on UTC cloud servers.
:::

## Clean failure handling and next steps

Add a heartbeat ping to a dedicated `#bot-health` channel every morning at 08:30 IST—silent failure is worse than a noisy error. Once calendar events flow cleanly into your team's workspace, connect result-day triggers straight into the broader [AI investment research workflow](/blog/ai-investment-research-automation-india/), pair with [cost benchmarks for a lean Indian desk](/blog/research-desk-cost-india/), and feed dividend-payout receivables into [automated AIS and Form 26AS tax-lot matching](/blog/automated-ais-form-26as-tax-lot-matcher/).
