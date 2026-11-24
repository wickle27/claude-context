# 3-Day onset + Daily decision: results (2026-11-06)

Oliver's framing: the 3-Day onset is the starting point. Weekly and 8-Day have not both aligned. The 233 is the decision chart; it has no usable history, so the Daily stands in for it.
Question: does the Daily's state at the 3-Day onset decide which onsets are trades?

Pass bars were set before running: `Claude outputs/2026-11-06-gap-tests/01-PREREG-3DAY-DAILY.md`.
Data: 214,339 3-Day onsets, 1,236 stocks, 2010-2026, closed bars only, unchanged pipeline indicator code. No market gate in the main test.
OOS = 2010-2018. IS = 2019-2026. Day-weighted = each entry date counted once.

A bug in my first run (the 8-Day score was overwritten by the Daily day-8 score) was caught and fixed before these numbers. The early "late setups win 80%" result was that bug.

## Calls (not late)

| Daily at the 3-Day onset | OOS dates | Edge/day | Option (current exits) | IS dates | Edge/day | Option (current exits) | Verdict |
|---|---|---|---|---|---|---|---|
| Any (baseline) | 952 | +0.47% | +1.4% | 779 | +0.82% | -3.8% | inconclusive |
| **4/4 and fresh (%K under 80)** | 770 | **+0.81%** | **+4.0%** | 642 | +0.51% | -4.8% | inconclusive, best OOS |
| 4/4 and spent (%K 80+) | 861 | -0.11% | -8.4% | 727 | -0.05% | -6.0% | **drop** |
| 3/4 | 698 | +0.23% | -8.1% | 613 | +0.09% | -4.2% | **drop** |
| 2/4 or less | 584 | +0.34% | -0.3% | 538 | +0.57% | -4.8% | inconclusive |
| Wait for Daily to turn 4/4 (within 5 days) | 1,214 | -0.03% | -6.5% | 1,176 | +0.10% | -4.8% | **drop** |
| Coiled Daily, wait for it to turn up | 30 | -3.74% | | 30 | +0.85% | | **drop** |

Edge = 20-day move minus the average stock's move from the same day.

## Puts

Every Daily state lost money on options in both periods (-9% to -21% per day). The edge was negative or zero. **No put rule works.**

## What the data says about your read

| Your rule of thumb | What the data shows |
|---|---|
| The 3-Day onset starts it | Holds. Not-late 3-Day onsets beat the average stock slightly in both periods (+0.5% to +0.8%). |
| The Daily decides | **Partly.** The Daily separates bad from okay. It does not turn an okay setup into a strong one. |
| Daily 4/4 and fresh = go | Best group, but not proven. +0.81% edge OOS, +0.51% IS. Options +4% OOS, -5% IS. |
| Daily spent = half size | **Should be skip.** A spent Daily wipes out the edge in both periods. |
| Daily 3/4 = close enough | **No.** It's worse than the baseline in both periods. |
| Wait for the Daily to turn, then enter | **No.** Waiting removed the edge in both periods. The move happens around the onset. |
| Larger charts not aligned is better | Unstable. Late calls won OOS (+1.9%) and lost IS (-0.5%). Don't build on it either way. |

## Stability (Daily 4/4 fresh calls)

- Fires on about 84 dates a year, a median of 6 names per date. That's roughly Gary's 10 trades a month.
- Positive edge in 10 of 17 years. The average is propped up by 2012 (+6.1%) and 2021 (+5.3%). A typical year is about +0.1% to +0.6%.

## Bottom line

1. The 3-Day onset with a fresh 4/4 Daily is the best version of your read. On stock moves it's real but small. In options it breaks even out of sample and loses in sample once costs and time decay are paid.
2. Two rules are clearly supported by both periods: **skip a spent Daily** and **skip a 3/4 Daily**. Both cut losing trades.
3. Nothing here clears the pre-set bar for live money.
4. The open question is the 233. The Daily is a rough stand-in for it. If the 233 adds timing the Daily can't, that's where any extra edge would show.

## Next test worth running

Test the 233 directly on the history you do have. `gw_pipeline/cache/intraday` holds 5-minute bars; FMP Premium should go back about 3 years. Build 233-minute bars, score them with the same 4 indicators, and test "3-Day onset + 233 at 4/4 your way" against "3-Day onset + Daily 4/4 fresh" over 2023-2026, with the pass bar set in advance. Three years is short, so it can kill the idea faster than it can prove it.

## Rule card (paper only until something passes)

**Calls only.**
1. 3-Day closes 4/4 your way (onset). Weekly and 8-Day not both 3/4+.
2. Daily 4/4 your way **and** %K under 80. Otherwise no trade.
3. Daily spent or 3/4: skip. Don't wait for it to turn.
4. Puts: none.
