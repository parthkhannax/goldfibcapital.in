---
slug: vanna-charm-dealer-flows-expiry-pinning
title: "Vanna, Charm, and Dealer Hedging Flows Into Nifty Expiry"
seo_title: "Vanna & Charm Dealer Flows on Nifty Expiry Day"
short: "Vanna, Charm & Expiry Flows"
description: "How second-order Greeks Vanna and Charm drive mechanical dealer delta re-hedging, Tuesday expiry pinning, and volatility-crush rallies in Nifty options."
cluster: options-fno
level: advanced
order: 22
date: '2026-12-23'
keywords:
  - vanna charm dealer flows india
  - second order greeks nifty expiry
  - expiry pinning mechanism nse
  - volatility crush rally vanna
  - charm delta decay options
  - dealer hedging flows tuesday expiry
answer: "Vanna measures how an option's Delta changes when implied volatility moves, while Charm measures how Delta decays as time passes toward expiry. When NSE dealers carry large option books into Tuesday Nifty expiry or post-event volatility crushes, falling IV and shrinking time force automatic futures buying or selling—producing calm expiry pinning and steady grind-up rallies without directional news."
takeaways:
  - "Vanna connects implied volatility directly to Delta: when IV drops after an event, dealers short OTM puts gain positive Delta drift and must buy back futures hedges."
  - "Charm (Delta bleed) pulls ITM Deltas toward 1.0 and OTM Deltas toward 0.0 as expiry nears, generating predictable late-week mechanical rebalancing flows."
  - "Second-order flows explain slow 'drift-up' sessions after fear spikes far more accurately than headline narratives or static Max Pain charts."
  - "Because public NSE open-interest data lacks dealer-versus-client direction tags, Vanna and Charm maps must be treated as probabilistic context, never guaranteed signals."
faq:
  - q: "What is the practical difference between Vanna and Charm?"
    a: "Vanna tracks how Delta responds to a 1-percentage-point shift in implied volatility (dDelta/dIV), whereas Charm tracks how Delta changes as one day passes (dDelta/dt). Both force delta-neutral desks to buy or sell futures even if spot barely moves."
  - q: "Why do equities often drift higher during an implied-volatility crush?"
    a: "When institutions buy protective OTM puts, dealers absorb those puts and short futures to hedge. Once the event passes and IV falls, Vanna shrinks the puts' absolute Delta—making dealers over-hedged short futures, so they buy futures back into the market."
  - q: "When are Charm flows strongest on NSE?"
    a: "Charm accelerates sharply during the final 24 to 48 hours before Tuesday Nifty expiry (and Thursday Sensex expiry), especially between 1:00 PM and 3:15 PM IST when OTM option probabilities rapidly collapse toward zero."
  - q: "Does Charm work identically if retail traders are net short strangles?"
    a: "No. Heavy Indian retail and prop option selling can reduce or reverse standard US-style dealer positioning signs. Desks always validate Vanna and Charm hypotheses against live intraday futures order flow, basis, and realised volatility."
cta:
  heading: "Mapping second-order dealer flows across NSE & BSE expiries?"
  body: "Goldfib Capital builds custom options-analytics pipelines tracking strike-level Gamma, Vanna, Charm, and real-time IV term-structure shifts."
  subject: "Second-order Greeks pipeline enquiry"
sources:
  - title: "NSE India — Derivatives Option Chain & Historical Volatility Data"
    url: "https://www.nseindia.com/"
  - title: "CFA Institute — Second-Order Option Greeks & Hedging Risk"
    url: "https://www.cfainstitute.org/"
  - title: "BSE India — Sensex Derivatives Expiry & Contract Structure"
    url: "https://www.bseindia.com/"
---

First-order Greeks—Delta and Vega—tell traders what happens **right now** when spot or volatility shifts. Yet on calm **Tuesday Nifty expiries** and the mornings right after fear spikes, spot often drifts relentlessly in one direction without fresh news. Institutional desks attribute much of that silent push to two second-order Greeks: **Vanna** and **Charm**. *Educational guide; not investment advice. All flows and exposures below are illustrative.*

## Defining Vanna and Charm in Plain Trading Terms

Both Vanna and Charm describe **how an option's Delta mutates** even while the underlying index refuses to move. Because market makers run [delta-hedged books](/blog/delta-hedging-basics-market-makers-india/), any silent drift in Delta triggers real buy or sell orders in Nifty futures to return portfolio sensitivity to zero.

- **Vanna (`∂Δ / ∂σ`)**: Measures how Delta shifts for a 1-point move in implied volatility. OTM calls carry **positive Vanna** (falling IV shrinks call Delta); OTM puts carry **negative Vanna** (falling IV pushes put Delta from `-0.25` toward `0.00`).
- **Charm (`∂Δ / ∂t`)**: Measures how Delta bleeds each passing day—also called *Delta decay*. As Tuesday expiry approaches, OTM options shed Delta toward zero while ITM options march steadily toward `±1.00`.

| Second-Order Greek | What Triggers It | OTM Put Holder Impact | Dealer Flow If Dealer Is Short Puts & IV/Time Drops |
| --- | --- | --- | --- |
| **Vanna (`∂Δ / ∂σ`)** | Implied vol drops (IV crush) | Put Delta rises (`-0.25 → -0.10`) | Dealer is over-short futures → **buys futures** |
| **Vanna (`∂Δ / ∂σ`)** | Implied vol spikes (panic) | Put Delta falls (`-0.25 → -0.45`) | Dealer needs more short hedge → **sells futures** |
| **Charm (`∂Δ / ∂t`)** | Time decays near expiry | Put Delta fades (`-0.20 → 0.00`) | Dealer closes short futures hedge → **buys futures** |
| **Charm (`∂Δ / ∂t`)** | Time decays near expiry | ITM Call Delta rises (`0.70 → 0.99`) | Dealer buys more delta hedge → **buys futures** |

```viz
type: flow
title: "Post-event Vanna rally loop after an NSE volatility crush"
steps:
  - title: "Pre-Event Protective Put Demand"
    tag: "POSITION"
    sub: "Funds buy OTM Nifty puts ahead of Budget, RBI MPC, or earnings; dealers short puts and short futures."
  - title: "Event Uncertainty Clears"
    tag: "CATALYST"
    sub: "Headline outcome lands inside implied range; front-month implied volatility drops sharply."
  - title: "Vanna Shrinks Put Delta"
    tag: "GREEKS"
    sub: "Even if Nifty is flat, OTM put Deltas shrink rapidly from -0.30 toward -0.12 as IV compresses."
  - title: "Over-Hedged Dealers Cover Futures"
    tag: "FLOW"
    sub: "Delta-neutral algorithms buy back excess short Nifty futures mechanically across the session."
  - title: "Supportive Drift Pulls Vol Lower"
    tag: "FEEDBACK"
    sub: "Steady buying dampens realised volatility further, encouraging additional short-vol supply."
caption: "Falling implied volatility turns dealer put-hedging unwinds into steady mechanical buying demand."
source: "Goldfib Capital derivatives microstructure model."
```

## How Expiry-Day Pinning Actually Happens on Tuesdays

Retail folklore blames "operator manipulation" whenever Nifty finishes eerily close to a round strike like **24,000** at 3:30 PM on Tuesday. In reality, pinning is the mathematical convergence of **Charm** and positive [Gamma Exposure (GEX)](/blog/gamma-exposure-gex-dealer-hedging-india/) around crowded open-interest strikes.

During the final hours of expiry, an ATM option behaves almost like a binary coin flip. Every tiny uptick pushes call Delta sharply toward **+1.00** (forcing long-gamma dealers to sell futures), while every downtick slams Delta back toward **0.00** (forcing dealers to buy futures). Simultaneously, **Charm** drains Delta from slightly OTM puts and calls, pulling stray momentum back toward the strike with maximum liquidity density.

```viz
type: line
title: "Illustrative OTM put Delta decay (Charm) into Tuesday expiry"
decimals: 2
ymin: -0.40
x: ["7 DTE", "5 DTE", "3 DTE", "2 DTE", "1 DTE", "4 hrs", "1 hr"]
series:
  - name: "2% OTM PE"
    values: [-0.30, -0.26, -0.20, -0.15, -0.09, -0.03, -0.00]
  - name: "1% OTM PE"
    values: [-0.38, -0.35, -0.32, -0.29, -0.24, -0.14, -0.04]
    dashed: true
caption: "Illustrative Black-Scholes put Delta collapsing toward zero as remaining time shrinks into expiry, assuming constant spot and IV."
source: "Goldfib Capital illustrative Greek decay profile."
```

Notice the steepest slope arrives inside **1 DTE to 1 hour remaining**. That explains why institutional desks closely monitor the **1:15 PM–3:15 PM IST window** on both **NSE Tuesdays (Nifty)** and **BSE Thursdays (Sensex)**.

## Estimating Vanna and Charm Exposure Across Strikes

Because Vanna and Charm are analytical derivatives of Black-Scholes pricing, Python risk desks compute them directly from live option-chain mid-IVs alongside [volatility skew](/blog/volatility-skew-smile-nifty-options/). Multiplying per-contract sensitivity by Open Interest, lot size, and Spot yields notional rupee hedging demand per 1-vol-point shift or per elapsed trading day.

    import math

    def bsm_vanna(S, K, T, r, sigma):
        """Approximate Black-Scholes Vanna (dDelta/dSigma) for European options."""
        d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
        d2 = d1 - sigma * math.sqrt(T)
        pdf_d1 = math.exp(-0.5 * d1 ** 2) / math.sqrt(2 * math.pi)
        return -pdf_d1 * d2 / sigma

    # Illustrative Nifty 23,500 OTM Put, spot 24,000, 7 DTE, 15% IV, 6.5% rate
    v = bsm_vanna(24000, 23500, 7 / 365, 0.065, 0.15)
    print(f"Vanna per 1.00 vol unit: {v:.4f} | Per 1 vol pt: {v * 0.01:.5f}")

Even modest changes in implied volatility generate large aggregate rupee flows once scaled across millions of open contracts on weekly index chains.

::: warn Trap: Blindly Importing US Vanna/Charm Narratives Onto NSE
US equity flows feature massive institutional put buying and systematic call overwriting, making dealer short-put assumptions relatively stable. On NSE, retail and proprietary desks aggressively **sell straddles and strangles on both wings**—meaning market makers sometimes hold *long* OTM options, inverting textbook Charm and Vanna flow directions on crowded expiries.
:::

## Integrating Second-Order Flows Without Overtrading

Professional desks treat Vanna and Charm as **regime filters and execution timing aids**, never standalone directional triggers. After major event days, avoid chasing late breakdown shorts when term-structure volatility is collapsing rapidly and futures basis stays firm—Vanna covering routinely squeezes bears slowly higher. Conversely, on pre-expiry afternoons where Charm support vanishes past **3:00 PM IST**, watch for abrupt un-pinning air pockets if directional institutional baskets cross the tape while remaining Gamma turns ultra-concentrated. Always verify flow signals net of **April 2026 STT** (`0.05%` futures sells, `0.15%` option sales) before turning microstructure observations into automated signals.
