# FMP pipeline vs AlchemCharts parity log

Goal before building the chart page: 20 tickers x 6 charts (Monthly, 8-Day, Weekly, 3-Day, Daily, 233) matching within rounding.
Method: Oliver's Alchem screenshot vs pipeline math (gw_scan.compute, scanner bar builders) on FMP data, same bar state (forming vs closed).

| Date | Ticker | Chart | Result | Notes |
|---|---|---|---|---|
| 2026-10-07 | GOOG | 8-Day | MATCH | Forming bar, all 8 values to the cent |
| 2026-10-07 | GOOG | Weekly | MATCH | Forming bar |
| 2026-10-07 | GOOG | 3-Day | MATCH | +DI 16.77 vs 16.78 rounding. Bar phase (Tue 2/3) matches |
| 2026-10-22 | GOOG | Monthly | MATCH | MA2 331.17 vs 331.16 rounding |
| 2026-10-22 | GOOG | 8-Day | MATCH | Wed 7/8 phase matches |
| 2026-10-22 | GOOG | Weekly | MATCH | |
| 2026-10-22 | GOOG | 3-Day | MATCH | Thu 1/3 phase matches; rounding only |
| 2026-10-22 | GOOG | Daily | MATCH | Rounding only (close 321.59 vs 321.60) |
| 2026-10-22 | GOOG | 233 | CLOSE, same verdict | MA2 322.33 vs 322.38, MA3 334.98 vs 334.89, %K 0.33 vs 0.61, %D 4.44 vs 4.19, MACD -6.31 vs -6.35, -DI 57.17 vs 56.19. All 4 DOWN in both. Likely cause: pipeline splits at 13:25 (5-min bars), Alchem splits at 13:23. |

Tally: 1 ticker. Daily-based charts 8/8 exact. 233: 1/1 same verdict, small drift.

## Finding 2026-10-22: Monthly warm-up
GOOG Monthly matched exactly when built from history back to 2017. With the pipeline's live setting
(gw_sli_scanner fetch: get_daily years=5), Monthly drifts: %K 40.04 vs Alchem 36.89, %D 55.65 vs 53.11,
MACD 42.96 vs 43.10. 5 years = 60 monthly bars, not enough warm-up for StochRSI 13/21.
Proposed fix (pending Oliver's OK): years=5 -> 10 for daily fetch. Weekly and below unaffected.

## Tool added 2026-10-22
gw_pipeline/parity.bat + gw_parity_fetch.py: run at screenshot time; prints all six charts (forming bars)
and saves raw FMP data to 01_System/parity/. Read-only, no emails, no sheet writes.

## 2026-10-22 batch 2 (META, AAPL, NFLX, GS; screenshots 2:26-2:29 PM)
Today's bar taken from the screenshot headers. Max difference per chart, all four values sets:
| Ticker | 8-Day | Weekly | 3-Day | Daily | Monthly (pipeline 5y) | Monthly (history from 2017) | 233 |
|---|---|---|---|---|---|---|---|
| META | 0.01 | 0.01 | 0.00 | 0.01 | 0.25 (%K) | 0.00 | pending parity.bat |
| AAPL | 0.01 | 0.00 | 0.00 | 0.01 | 5.50 (%D) | 0.01 | pending |
| NFLX | 0.00 | 0.01 | 0.01 | 0.03 | 0.25 (%K) | 0.01 | pending |
| GS | 0.00 | 0.00 | 0.00 | 0.00 | 5.54 (%K) | 0.01 | pending |
UP/DOWN count identical to Alchem on every chart. Monthly warm-up finding confirmed: 5 years drifts up to 5.5 points on StochRSI; ~10 years matches.
Tally so far: 5 tickers (GOOG, META, AAPL, NFLX, GS). Daily-based charts: 25/25 exact (Monthly exact only with long history).

## 2026-10-22 FIX APPLIED: Monthly history 5y -> 10y (Oliver approved)
gw_sli_scanner.py line 857: get_daily(years=10). gw_parity_fetch.py also 10y and now prints the history start date.
Backup: gw_pipeline/backups/2026-10-22-monthly-history/. Re-check with long history: all 5 daily-based charts on
META, AAPL, NFLX, GS within 0.03 of Alchem (Monthly max 0.01). 3-Day / 8-Day bar phase unchanged by longer history.
Watch: if FMP returns fewer than 10 years, parity.bat output will show the start date.

## 233 investigation (GOOG 10/22)
Moving the 13:20-13:25 slice from the morning bar to the afternoon bar changes %K 0.33 -> 0.65 (Alchem 0.61),
MA3 334.98 -> 334.85 (Alchem 334.89). It does NOT explain -DI (57.17 either way vs Alchem 56.19).
Remaining drift = intraday high/low differences between FMP 5-min data and Alchem's feed. Needs more tickers to size.

## 2026-10-22 parity.bat run 2:49 PM (META AAPL NFLX GS RBC). FMP returned 10y daily (from 2016-10-24).
RBC daily-based (screenshot 2:08): 8-Day 0.00, Weekly 0.01, 3-Day 0.00, Daily 0.00, Monthly 0.62 (%D) with 10y. UP counts match.
233 rebuilt as of each screenshot time (max diff, UP pipe vs Alchem):
| Ticker | 233 max diff | UP pipe / Alchem |
|---|---|---|
| GS | 0.83 (%K) | 2 / 2 |
| RBC | 0.59 (%K) | 0 / 0 |
| AAPL | 3.88 (%K) | 4 / 4 |
| NFLX | 7.57 (-DI) | 1 / 2 MISMATCH |
| META | 19.29 (-DI) | 0 / 1 MISMATCH |
ROOT CAUSE (strong evidence): Alchem's 233 includes after-hours trades. META reported after the 10/21 close and traded to 748.87
after hours. Adding the after-hours high/close to the pipeline's 10/21 1:23-4:00 bar moves every value toward Alchem:
-DI 53.82 -> 38.16 (Alchem 35.29), +DI 11.14 -> 24.64 (22.93), %K 5.17 -> 12.53 (17.50). NFLX reported after the 10/20 close (same pattern).
Next: parity_ext.bat pulls extended-hours 5-min data to test pre-market + after-hours inclusion across all tickers.

## 2026-10-22 extended-hours test (parity_ext.bat, 6 tickers)
Max diff on the 233 by how much after-hours trading is added to the 1:23-4:00 bar (FLIP = UP count differs from Alchem):
| After-hours until | META | NFLX | AAPL | GS | RBC | GOOG | Sum of all diffs |
|---|---|---|---|---|---|---|---|
| none (pipeline today) | 18.53 FLIP | 7.52 FLIP | 5.72 | 0.54 | 0.61 | 0.98 | 95.3 |
| 17:00 | 4.87 | 2.19 | 1.47 | 1.05 | 0.33 | 0.75 | 26.8 |
| 17:15 | 0.39 | 0.43 | 3.17 | 1.18 | 0.33 | 0.56 | 14.6 |
| 17:30 | 1.85 | 1.15 | 1.86 | 0.57 | 0.35 | 1.56 | 19.6 |
| 20:00 (all) | 5.24 FLIP | 1.00 | 2.12 | 3.99 | 0.70 | 3.14 | 38.8 |
Pre-market did not help. Best fit: after-hours through about 5:15-5:30 PM ET, no flips on any ticker.
Picked from one day of data, so it must hold on a second day before it goes into the scanner.
