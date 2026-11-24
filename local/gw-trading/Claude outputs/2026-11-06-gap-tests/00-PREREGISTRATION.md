# Pre-registration: GW gap tests (2026-11-06)

Written BEFORE any test below was run. Pass bars and drop rules are fixed here.
If a result is reported against a different bar later, that is a deviation and must be labeled as one.

Research only. No pipeline, task, dashboard or rule file is changed by these tests.
Source data: `gw_pipeline/entry_timing/_market_home_signals.pkl` (2019-2026 signals) and
`gw_pipeline/entry_timing/history/*.csv` (daily OHLC, 2017-2026). Read-only.

## Shared definitions

- Tiers exactly as `gw_tier_test.py`: A+, A, B (calls, tested contexts). P1 puts reported for reference only.
- Entry: signal-day close (as the existing backtests).
- **Signal day** = one date. Day-weighted mean = mean of each date's mean. Day win rate = share of dates whose mean > 0.
- **Same-day edge** = stock 20-day move minus the mean 20-day move of every stock in the universe from the same date.
- **Halves**: H1 = 2019-2022, H2 = 2023-2026. "Both halves" means the condition holds in each half separately.
- **Cluster bootstrap**: resample dates with replacement (2,000 draws), report 90% interval of the day-weighted mean.

## Option model (fixed)

- Black-Scholes, r = 4%, no dividends.
- IV at entry = 20-day realized volatility (annualized) x 1.2, floored at 20%, capped at 150%. IV held constant over the trade.
  Known limit: this cannot see IV falling after a market turn (vega loss). Results for calls are therefore optimistic.
- Contract C0: strike = entry close (ATM), 52 calendar days to expiry (mid of 45-60).
- Cost: 6% of premium round trip (3% at entry, 3% at exit), applied to every trade.
- Priced on daily closes. Calendar time between trading days = 365/252 days per trading day.

## Test 1: exits (calls A+, A, B)

| Code | Rule |
|---|---|
| E0 | Current: +20% option target, -50% option stop, day 3 and day 5 exit if stock 5%+ against, time exit day 20 |
| E1 | No target, -50% option stop, time exit day 20 |
| E2 | No target, exit on a stock close 7%+ against, time exit day 20 |
| E3 | E1, plus once the option has closed +50% or more, exit if it closes at +15% or less |
| E4 | Hold to day 20, no stops (reference only) |

**Pass:** E1, E2 or E3 beats E0 by 5+ points of day-weighted mean option return, in both halves, for the A+/B pool.
**Drop:** gap under 5 points, or the sign flips between halves.

## Test 2: contract choice (A+/B pool, best exit from Test 1)

| Code | Contract |
|---|---|
| C0 | ATM, 52 DTE |
| C1 | Strike at delta 0.70, 82 DTE |
| C2 | Debit spread: long ATM, short strike at delta 0.30, 52 DTE (spread cost 6% of net debit) |

**Pass:** higher day-weighted mean after costs than C0 AND a smaller worst signal day (lowest single-date mean), in both halves.
**Drop:** wins on only one of the two measures.

## Test 3: index ETF on the gate

Signal: first day all 3 majors are GOOD for calls (maj goes from <3 to 3), using the same GOOD definition as `gw_market_home_test.py`.
Trade QQQ and SPY, entry that close, hold 20 trading days. Report stock move and C0 option return under E1 and E4.
Periods: 2019-2026 (in sample) and, if extended data is obtained, 2008-2018 (out of sample).

**Pass:** QQQ mean 20-day move +2.5% or more AND 60%+ of signal days positive, in each period tested.
**Drop:** mean under +1.5% or fails either period.

## Test 4: out-of-sample holdout (2010-2018)

Rebuild A+/A/B signals for 2010-2018 with the unchanged indicator code (`gw_alignment_test.tf_scores`),
unchanged tier rules and the three index frames for the same years. Same universe (today's tickers, so survivorship applies and is stated).

**Pass:** 30+ new signal days in A+/B, day-weighted same-day edge +0.7% or more, 55%+ of days with positive edge.
**Drop:** day-weighted edge under +0.3% or under 50% of days positive.
In between = inconclusive.

## Test 5: slots (2 x $1,000 vs 5 x $450)

Chronological simulation 2019-2026, A+/B/A signals in tier order A+ > B > A, ties broken by a seeded random draw (200 seeds).
One entry per ticker per 5 trading days. Contract C0, exit = best exit from Test 1 (and E0 for comparison).
Contracts: whole contracts only; a name whose 1-contract premium exceeds the slot cap is skipped.

Report per configuration: trades/year, signal days traded/year, annual P&L (median, 20th, 80th percentile across seeds and years),
worst peak-to-trough drawdown, share of losing years.

**5 slots makes sense only if:** 5+ affordable qualifying names on 75%+ of signal days AND the 5-slot median annual P&L
is at least equal to 2-slot AND its worst drawdown is no larger.

## Test 6: looser gate (any 2 of 3 majors)

New names added = calls, tested contexts, maj == 2 and home index NOT good (not already in B).
**Pass:** added group's day-weighted same-day edge at least equal to B's AND it adds 50%+ more signal days.
**Drop:** otherwise.

## Test 7: clustering and significance (reporting, no pass bar)

For A+, A, B, P1: trades, dates, per-trade vs day-weighted mean move and same-day edge, day win rate,
cluster-bootstrap 90% interval, t-stat on dates, average within-day correlation of 20-day moves, effective independent bets per day.
