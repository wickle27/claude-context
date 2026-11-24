# REV pattern test: pre-registration (2026-10-30)

Written before any result was run. Asked for by Oliver 2026-10-30 ("We need to backtest more"), after two examples: ORCL puts 6/2026 and HD puts 7/2026. Research only.

## Why this pattern

Both examples, read from Oliver's own AlchemCharts screenshots, share one shape. It is not a 4/4 SLI:

| | Weekly %K | 3-Day %K | 3-Day puts score | Result |
|---|---|---|---|---|
| ORCL, 3-Day bar 6/10-6/12 | 93 → 81.5 (spent, rolling over) | 83 → 61 | 4/4 | stock -31% in 20 sessions |
| HD, 3-Day bar 7/13-7/15 | 83-87 (spent) | 96 → 85.5 | 1/4 | stock -6.7% by day 5, then +1.8% put way at day 20 (it bounced back) |

That shape is the REV TEST paper lane already in the feed (approved 2026-10-27, never backtested): the 3-Day stochastic hooks down off a high while the Weekly stochastic is spent.

## Signal (closed bars only, no look-ahead)

Same definition as `rev_check` in `gw_dashboard_feed.py`, puts:
- 3-Day %K: the highest of the last 3 closed 3-Day bars is 70 or more, the latest is at least 3 points below that high, and the latest is above 20.
- Weekly %K: the highest of the last 3 closed Weekly bars is 80 or more.
- Counted once per episode: the first 3-Day bar that qualifies after one that did not.

Entry = close of the first trading day after the 3-Day bar closes (same as every earlier test). Returns in the put direction (positive = stock fell) at 5, 10 and 20 sessions, plus best and worst within 20.

Calls are the mirror (3-Day %K hooks up off 30 or less, Weekly %K 20 or less) and are reported for reference only.

## Splits

3-Day puts score at entry (4/4, 3/4, 0-2/4); Daily %K spent the put way (20 or less) or not; stock Weekly puts score 3/4+ or not.

## Pass bar

**Primary horizon: 20 sessions** (your time exit). Same six conditions as the earlier tests: win 55%+, average +2.0%+, 30+ distinct days, positive in both 2019-22 and 2023-26, +1.0%+ with the best year removed, day-weighted average +2.0%+.

**Secondary: 5 and 10 sessions**, reported. A pass at 5 or 10 but not 20 is labeled a short-hold candidate only. It would need its own test with your actual exits (50% stop, day-5 review) before it means anything.

Splits tried are counted and reported.
