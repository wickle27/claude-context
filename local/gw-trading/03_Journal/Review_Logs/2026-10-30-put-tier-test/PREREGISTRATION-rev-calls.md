# REV calls test: pre-registration (2026-10-30)

Written before this test was run. Approved by Oliver 2026-10-30 ("Test REV calls"). Research only. The calls mirror passed the bar as a reference group in `rev_results.txt` (58.5% win, +2.47% avg 20d, 739 days). This test checks whether that is a real, usable edge or just stocks rising.

## Signal

Same as `rev_signals.csv`, calls side: the 3-Day %K hooks up 3+ points off a low of 30 or less in the last 3 closed 3-Day bars and is still below 80, while the Weekly %K was 20 or less in one of the last 3 closed Weekly bars. First qualifying bar per episode. Entry at the close of the first trading day after the 3-Day bar closes. Closed bars only.

## Three questions, each with its own bar

**Q1. Is it more than market drift?** For each signal, excess = its 20-session return minus the average 20-session return of every stock in the universe from the same entry day. **Pass:** average excess +1.0% or more, positive in both 2019-22 and 2023-26.

**Q2. Does it add trades beyond A+/A/B?** Overlap = an A+, A or B call signal on the same ticker within 5 calendar days. Report the overlap share. **Pass:** the REV calls that are *not* tier signals meet the full six-condition bar on their own (win 55%+, avg +2.0%+, 30+ days, both halves positive, +1.0%+ with the best year removed, day-weighted +2.0%+) and Q1's excess bar.

**Q3. Does it need the market?** Split by majors GOOD for calls on the entry day (0, 1, 2, 3). **Report** each. A split with 0 majors GOOD passing the six-condition bar would mean it works when the tiers are shut, which is when it adds the most.

Also reported, not pass/fail: Daily spent the calls way (%K 80+) or not; the stock's 3-Day calls score (4/4 vs less); 5 and 10 session results.

## Caveats stated now

- The universe is today's listings, so delisted losers are missing. That flatters calls. The 2026-10-23 RS test found removed-from-S&P names did about +0.5% vs +3.9% for the rest, so a live edge would be smaller than the backtest.
- Stock returns, not option returns.

## What passing would mean

A recommendation to you, not a rule change: a REV calls lane on the dashboard as a paper test first (like RS TEST), graded by the outcome tracker, before any live tier.
