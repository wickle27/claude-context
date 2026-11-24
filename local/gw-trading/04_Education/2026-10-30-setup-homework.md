# GW setup homework: same-day winners and losers (2026-10-30)

Pull these up in AlchemCharts. Each pair fired the same tier on the same day, so the market read was identical. Study what the stock's own charts looked like on the signal date, then what happened. Source: the 2019-2026 tier backtest (`gw_pipeline/entry_timing/_market_home_signals.pkl`). Stock moves, not option results.

**Signal date = day 0** = the first session after the 3-Day bar closed 4/4. Read the 3-Day bar that closed the session before, the Daily and 233 on day 0, and the Weekly and 8-Day for context.

## The pairs

| Day 0 | Tier | Winner (20 sessions) | Loser (20 sessions) |
|---|---|---|---|
| 1/24/2025 | B | **BABA** +44.8% (best +61%) | **FLR** -31.9% |
| 2/20/2025 | B | **PTGX** +37.8% (best +55%) | **APLD** -28.4%, **ARWR** -27.9% |
| 1/13/2026 | B | **GNRC** +36.3% | **RGTI** -32.9% |
| 4/15/2026 | A+ / A | **MU** +76.1% (A+) | **ZTS** -38.4% (A) |
| 4/20/2026 | A | **XMTR** +76.7% | **CHTR** -42.3% |

Also worth a look: **CRDO 5/5/2025** (B, +47.7%), **HIMS 1/29/2025** (B, +29.8%, best +116%).

Discretionary puts you found (not system signals): **ORCL** 3-Day bar 6/10-6/12/2026, and **HD** 3-Day bar 7/13-7/15/2026.

## What to write down for each chart

1. **Weekly and 8-Day:** turned with you, turned against you, or neither? (Tier A+ needs the stock's Weekly 3/4+ against.)
2. **3-Day:** the bar that just closed 4/4. How far had the stochastic come up? Was the MACD histogram growing or fading?
3. **Daily:** fresh cross, running, or spent? Almost all of these were spent on day 0, winners and losers alike.
4. **233 at 1:23 on day 0:** fresh 3/4+ handshake? Elephant line (MA233) pointing your way?
5. **Earnings** inside the next 20 sessions?
6. **Days 1-5:** did the winner hold the Daily floor? Where did the loser break?

## The honest frame

Across 1,426 tier calls since 1/2025: 55% won, +2.49% average. Winners and losers look alike on the system's own scores; that is why the pairs are useful. If your notes find something that separates them before day 0 (step 4 or 6 most likely), that is the next thing to test.
