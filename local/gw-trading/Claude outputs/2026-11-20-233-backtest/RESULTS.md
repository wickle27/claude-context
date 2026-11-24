# 233 entry check backtest (2026-11-23)

Headline: the 233 SETTLED tag failed and was dropped. A 233 already running your way did better (67% vs 40%).

Data: 427 live core signals, Oct 2 to Nov 5 2026, 233 bars rebuilt from the pipeline's 5-min cache (same builder as the scanner). Result = stock move 10 sessions after entry, in the trade's direction.

| Test | Yes | No |
|---|---|---|
| Strict settled (233 %K turn from 20/80 + histogram cross), on signal day | 9 signals, 56% | |
| Strict settled 1-5 days later (entered on settle day) | 19 signals, 47% | never settled: 307, 62% |
| Loose check (233 %K and histogram moving your way, not spent) | 25 signals, 9 dates, 28% | 174 signals, 62% |
| 233 already running your way (%K 80+ calls / 20- puts at 1:23) | 132 signals, 20 dates, 67%, +2.0% | 67 signals, 40%, -2.2% |

Decision (Oliver, 2026-11-19/23): if neither check beat the plain signal-day entry, drop the tag. Done. Dashboard now shows the Daily state and the plain 233 reading.
Caveat: one market stretch (Oct-Nov 2026), 22 signal dates. Re-check after more dates. The "233 running is better" finding is not a rule.
Files: bt233.py, bt233b.py, bt233_rows.csv, bt233_day0_variants.csv, RESULTS_raw.txt, RESULTS_loose.txt
