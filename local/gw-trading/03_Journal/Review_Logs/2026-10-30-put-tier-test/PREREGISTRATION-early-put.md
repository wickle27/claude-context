# Early put test: pre-registration (2026-10-30)

Written before any result was run. Approved by Oliver 2026-10-30 ("Run early-put test"). Research only. Follow-up to `RESULTS.md`, which found that every market-GOOD put tier loses and that this October's winners were entered on the on-deck day, before the 3-Day bar closed.

## The idea, stated so it can fail

Enter puts one session before the 3-Day bar closes (the bar's 2nd day, the on-deck day), when the stock's forming 3-Day bar already reads 4/4 down and its home index is turning down but has not closed GOOD.

## Signal (computed from daily bars, no look-ahead)

3-Day bars use the live anchor (2026-07-29). For each bar, on its 2nd trading day (b2), at the close:

- Forming bar = the bar's first two days only (open of day 1, high and low of days 1-2, close of day 2). Indicators run on the prior 119 closed 3-Day bars plus that partial bar. The same AlchemCharts math as `gw_scan.compute`.
- **Stock ON DECK puts:** forming 3-Day bear score 4/4, and the last closed 3-Day bar below 4/4 bear.
- **Not late:** the stock's last closed Weekly and 8-Day are not both 3/4+ bear.
- **Home index** (same map as the market test): its own forming 3-Day bar on that day.

Entry = close of b2. Return = 20 sessions later, put direction (positive = stock fell). Best and worst over those 20 sessions recorded.

## Tiers

| ID | Home index state at b2 |
|---|---|
| EP | forming 3-Day 4/4 down, last closed bar not GOOD for puts (the early put) |
| EP-G | last closed bar already GOOD for puts (for comparison: the market already broke) |
| EP-N | forming bar below 4/4 down, last closed bar not GOOD (the market not turning) |
| EP1 | EP, and the stock Daily %K above 20 (not spent the put way) |

## Pass bar (same as the first test)

1. Win rate 55% or higher.
2. Average 20-session return +2.0% or higher.
3. 30 or more distinct signal days.
4. Average positive in both 2019-2022 and 2023-2026.
5. With the best year removed, the average is still +1.0% or higher.
6. Day-weighted average +2.0% or higher.

EP passes only if it meets the bar and also beats EP-N, so the market turn is doing the work and not just the earlier entry. Number of tiers tried is reported.

## October 2026

Report which October tech names EP flags on 10/13-10/14, with partial returns. 20 sessions are not complete, so October is a sanity check, not evidence.
