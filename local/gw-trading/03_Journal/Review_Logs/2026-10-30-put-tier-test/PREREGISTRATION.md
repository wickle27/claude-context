# Put tier test: pre-registration (2026-10-30)

Written before any result was run. Approved by Oliver 2026-10-30 ("Start backtest"). Research only: no rule, feed, email or scheduled task changes. Any promotion to live needs Oliver's separate approval of the results.

## Question

Is there a put setup, keyed to the market state, that earns its keep on 2019-2026 data? Trigger: the tech selloff of 10/13-10/23/2026, where the feed flagged Nasdaq put names on deck and then dropped them as held by market.

## Data

`gw_pipeline/entry_timing/_market_home_signals.pkl` (read only): 3-Day onsets 2019-01 to 2026-09-01, closed bars, entry at the signal-day close, 20-session stock return in the thesis direction (`r20`), best and worst (`mfe`, `mae`), excess vs that year's average (`x20`), entry-day variants d0-d8. Index GOOD = index 3-Day 4/4 that way and not (Weekly + 8-Day both 3/4+). Home index per `home_index.csv`.

Added for this test: the home index's own Weekly score the put way, from `entry_timing/market/*.csv` with the same `gw_alignment_test.tf_scores`.

Stock returns, not option returns.

## Candidate tiers (puts)

| ID | Rule |
|---|---|
| PB | home index GOOD + exactly 2 of 3 majors GOOD (the calls B rule, mirrored) |
| PH | home index GOOD + no other major GOOD (home only) |
| PH+ | home index GOOD + 1 or 2 majors GOOD (PB or PH) |
| P1 | current watch-only rule: home 3-Day 3/4+ down, home not GOOD, exactly 1 of 3 GOOD, Daily not spent |
| PA | all 3 majors GOOD (already failed 2026-10-05; rerun for reference) |

Each split by: stock context (NOTHING / WEEKLY / ALL TURNED / 8D ONLY), Daily spent vs not, home index Weekly 3/4+ down vs not.

## Pass bar (all must hold)

1. Win rate (20 sessions) 55% or higher.
2. Average 20-session return +2.0% or higher.
3. 30 or more distinct signal days.
4. Average positive in both 2019-2022 and 2023-2026.
5. Not carried by one year: with the best year removed, the average is still +1.0% or higher.
6. Day-weighted average (mean of each signal day's average) also +2.0% or higher, so one crowded day cannot carry it.

A split passes only if it meets the bar on its own. Because many splits are tested, a passing split also needs its parent tier to be positive, and any result is labeled with how many splits were tried.

## October 2026 check

For anything that passes: would it have flagged the 10/13-10/23 tech puts (LRCX, TTMI, ARM, INTC, COHR, AMKR, CRDO and others), using the saved nightly feeds and the market rows per day. Partial returns only (20 sessions not yet complete).
