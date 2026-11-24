# Pre-registration 2: 3-Day onset + Daily decision (2026-11-06)

Written before running. Oliver's framing: the 3-Day onset is the starting point. Weekly and 8-Day have NOT both aligned.
The 233 is the decision chart; it has no usable history, so the Daily stands in for it.
Question: does the Daily's state decide which 3-Day onsets are trades?

## Universe of events
- Every 3-Day onset (3-Day closes 4/4 your way after <4), calls and puts, 2010-2026.
- "Not late": Weekly and 8-Day NOT both 3/4+ your way at the onset. Late onsets reported only as a contrast.
- No market gate in the main test (the gate failed out of sample). Gate overlays reported as secondary.

## Groups (fixed now)
| Code | Daily rule | Entry |
|---|---|---|
| G0 | Any Daily (baseline, all not-late onsets) | onset day close |
| D4 | Daily 4/4 your way at onset | onset day close |
| D3 | Daily 3/4 your way at onset | onset day close |
| D2 | Daily 2/4 or less your way at onset | onset day close |
| D4F | D4 and Daily not spent (%K under 80 calls, over 20 puts) | onset day close |
| D4S | D4 and Daily spent | onset day close |
| TRIG | Daily NOT 4/4 at onset; enter the first day within 5 trading days that the Daily closes 4/4 your way while the 3-Day is still 3/4+ | that day's close |
| RESET | Daily 2/4 or less AND %K 30 or less (calls) / 70 or more (puts) at onset; enter when Daily first reaches 3/4+ your way within 8 days, 3-Day still 3/4+ | that day's close |

All scores use closed bars only (as gw_alignment_test). Hold 20 trading days from entry.

## Measures
- Move your way at 20 days; same-day edge = your-way move minus the your-way average of all stocks from the entry date.
- Day-weighted (each entry date counted once), cluster bootstrap by date.
- ATM 52 DTE option, 6% round trip, exits E0 (current rules) and E1 (no target, -50% stop, day 20).
- Periods: OOS = 2010-2018, IS = 2019-2026.

## Pass bar (a group is a trade rule only if ALL hold in BOTH periods)
1. 20+ entry dates.
2. Day-weighted same-day edge +0.7% or more.
3. 55%+ of entry dates with positive edge.
4. Day-weighted ATM option return (E0 or E1, same exit both periods) above 0.
5. Beats G0's edge in both periods (the Daily must add something).

Drop: edge under +0.3% in either period. Anything between = inconclusive.
