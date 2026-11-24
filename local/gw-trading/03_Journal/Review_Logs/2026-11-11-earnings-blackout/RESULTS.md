# Earnings blackout and option cost: results (2026-11-11)

Pass bar fixed in `Claude outputs/2026-11-11-earnings-blackout/00-PREREGISTRATION.md` before running. Script `run_eb.py`, full table `results_eb.txt`, earnings dates `earnings_dates.json` (FMP, 1,237 tickers). Research only. No rule, feed or task change.

## Verdict: DROP. Skipping earnings does not help, and no cost level makes the calls profitable.

Rule card calls (3-Day onset, not late, Daily 4/4, %K under 80), modeled ATM 52-day call, current exits, 6% round-trip cost, per signal day:

| Group | 2010-2018 dates | Option | 2019-2026 dates | Option |
|---|---|---|---|---|
| All signals with usable earnings data | 716 | -6.3% | 607 | -4.9% |
| No earnings inside the hold (blackout) | 649 | -9.2% | 559 | -7.9% |
| Earnings inside the hold | 398 | -1.7% | 358 | -2.1% |

- The blackout made the result worse by about 3 points in both periods. The pre-set bar needed +2 points better.
- Signals with earnings inside the hold did better in the model, because earnings make the stock move more and a long call gains from large moves.
- **Model limit (stated before the run):** implied volatility is held constant. The model cannot see option prices rising into earnings and collapsing after, which is the cost the published research describes. So this test cannot confirm or reject that research. It only shows that the stock-path effect of earnings is not what hurts these trades.

## Cost sensitivity (rule card, all usable signals, per signal day)

| Round-trip cost | 2010-2018 | 2019-2026 |
|---|---|---|
| 3% | -3.5% | -2.0% |
| 6% | -6.3% | -4.9% |
| 10% | -10.0% | -8.7% |
| 15% | -14.4% | -13.1% |
| 20% | -18.6% | -17.4% |

Even at a 3% cost the calls lose. Tighter spreads reduce the loss but do not create a profit.

Current chains (one E*TRADE snapshot, 3,105 quoted contracts): 12% have a spread of 6% or less, 27% have 10% or less, median spread 16.7%.

## New finding: the 11/06 "+4% out of sample" rested on the names without earnings history

| Rule card, 2010-2018 | Dates | Stock edge | Option |
|---|---|---|---|
| All signals (as reported 11/06) | 770 | +0.81% | +4.0% (90% range -7.4 to +22.7) |
| Signals with usable earnings history (66%) | 716 | +0.22% | -6.3% (90% range -8.2 to -4.3) |

The 34% of signals dropped for missing or unusable earnings history carried the whole positive result. Those are mostly names with short histories at the time (recent listings that later grew into today's $5B+ universe), which is the survivorship bias in the universe. On the established names the rule card's stock edge is +0.2% and its calls lose.

## What this means

1. Do not add an earnings blackout as an edge rule on this evidence. Keeping the earnings flag on the dashboard as a risk note is still reasonable.
2. A spread screen cannot rescue the long-call version of this system: it loses at every cost level tested.
3. The rule card on the dashboard is weaker than the 11/06 report said. The card text was corrected on 11/11.
4. Workflow 1 from the 11/10 research review (cut option costs) is closed for long calls. Remaining untested: the gate as a trend filter on an index fund, and selling premium.

Earnings data quality: 14% to 33% of FMP earnings dates per year fall on the last 4 days of a month (likely fiscal period ends). Ticker-years with half or more such dates were excluded. Coverage after exclusions: 66% of signals in 2010-2018, 64% in 2019-2026.
