# SPENT Daily and market-not-aligned tests (2026-11-19)

Asked by Oliver 11/19: (1) why do SPENT Daily signals beat FRESH and RUNNING on the live tracker, and (2) what did stocks do over the last two years when they had SLI but the majors were not aligned.
Exploratory research only. No pass bar was written before the run, so nothing here can promote a rule. No rule, feed or task change.

## Method

- Every 3-Day onset (closed 3-Day bar reaches 4/4 from below) on 1,237 stocks, 2010-01 to 2026-09 (data ends 10/30): 210,789 events, 145 dropped for bad prices.
- Daily state at the onset uses the live code (`gw_turns.daily_state`) on the Daily StochRSI through the prior close: FRESH, RUNNING, RESETTING, SPENT.
- Majors: $INDU, $COMPQ, $SP500 read with the same indicator code. "GOOD" = the system gate (3-Day 4/4 your way, Weekly + 8-Day not both aligned). "With you" = index 3-Day 3/4+ your way. "Against" = 3/4+ the other way.
- Moves are the stock in the trade's direction, entry at the onset-day close. Edge = move minus the average stock's move over the same 20 days. Option = modeled ATM 52-day contract, 6% round trip (same model as 11/06 and 11/11). Averages are per signal date (each date counted once). Not-late onsets only (Weekly + 8-Day not both 3/4+).
- Scripts: `build_events2.py`, `analyze.py`, `rep.py`. Full tables: `results_full.txt`.

## 1. SPENT is not a better entry over history. The live result is the market of the last 7 weeks.

Calls, per signal date, 20-session edge vs the average stock:

| Daily state | 2010-18 | 2019-24 | Last 2 yrs |
|---|---|---|---|
| FRESH | +0.03 | +0.48 | -0.32 |
| RUNNING | +0.78 | +1.02 | -0.60 |
| RESETTING | +0.38 | +0.16 | -0.99 |
| SPENT | -0.20 | +0.13 | -0.82 |

Puts, same measure:

| Daily state | 2010-18 | 2019-24 | Last 2 yrs |
|---|---|---|---|
| FRESH | -0.35 | -0.02 | +0.94 |
| RUNNING | -0.28 | +0.10 | +0.33 |
| RESETTING | +0.06 | -0.22 | -0.37 |
| SPENT | -0.81 | +0.47 | +0.34 |

- No Daily state separates winners from losers consistently. SPENT is the weakest or near weakest for calls in every period.
- SPENT is the normal state at an onset (about 75% of all onsets), because a 3-Day turn usually comes after the Daily has already run.
- Live tracker split (REV lane excluded): SPENT puts 72% working, +7.8% at 10 sessions (116 graded, 16 dates). SPENT calls 47%, -1.3% (135 graded, 19 dates). The "SPENT wins" result is a puts result from a falling October-November tape.
- Puts after the S&P has fallen: across 2010-2026, puts did worst when the S&P was already down 2% to 5%+ over 20 days (32% to 43% working at 20 sessions, modeled options -21% to -26%). Calls did best then (55% to 64% working). History says that is the setup that usually reverses.

Verdict: do not change the "spent = skip" or Daily rules on this. If the idea is kept, it needs a written bar and a 2010-2018 run.

## 2. SLI with the majors not aligned, last two years (onsets 2024-10-30 to 2026-09-18)

Calls, not late:

| Market | Signals | Dates | Working 20d | Move/date 20d | Edge | Option (50% stop) |
|---|---|---|---|---|---|---|
| All onsets | 9,164 | 172 | 54% | +0.85% | -0.78 | -10.5% |
| 3 majors GOOD (gate met) | 897 | 6 | 52% | +3.07% | +0.53 | +13.1% |
| 0 majors GOOD | 6,543 | 143 | 55% | +1.00% | -1.03 | -10.2% |
| All 3 majors 3-Day with you | 3,999 | 59 | 55% | +1.22% | -0.58 | -8.9% |
| 0 majors with you | 2,324 | 57 | 51% | +0.82% | -1.37 | -12.8% |
| 2+ majors against you | 2,626 | 64 | 56% | +1.31% | -1.12 | -8.2% |

Puts, not late:

| Market | Signals | Dates | Working 20d | Move/date 20d | Edge | Option (50% stop) |
|---|---|---|---|---|---|---|
| All onsets | 9,972 | 165 | 47% | -1.28% | +0.67 | -14.6% |
| 3 majors GOOD | 518 | 6 | 43% | -1.41% | +1.89 | -17.1% |
| 0 majors GOOD | 6,400 | 120 | 48% | -1.40% | +0.56 | -14.4% |
| 2+ majors against you | 4,225 | 75 | 49% | -1.13% | +0.30 | -14.5% |

- When the majors were not aligned, calls still drifted up (about +1% per 20 days, 51% to 56% working), about the same as when they were aligned. That drift is the market's, not the signal's: the edge vs the average stock is negative in every non-aligned row.
- The gate (3 majors GOOD) was met on only 6 signal dates in two years. Those 6 dates look good, but 6 dates is one or two market turns, not evidence.
- Puts: the stock went up on average in every row (negative move), so put buyers lost in every market alignment.
- 2010-2024 for comparison: calls with 0 majors with you or 2+ against did slightly better than aligned (edge +0.13 to +0.17 vs -0.33), the buy-the-dip pattern. Same picture: the market gate does not add an edge on the stock.

## What this means for money

1. The market gate mostly decides how often you trade, not whether the trade works.
2. Neither the Daily state nor the market alignment turns these signals into a stock edge big enough to beat option costs.
3. The live tracker's best numbers (SPENT puts, My list puts) sit on one falling market. Read them with the Dates column.
