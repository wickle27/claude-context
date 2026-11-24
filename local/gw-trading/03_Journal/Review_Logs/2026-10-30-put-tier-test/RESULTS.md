# Put tier test: results (2026-10-30)

Pass bar fixed in `PREREGISTRATION.md` before running. Script `put_tier_test.py`, full table `put_tier_results.txt`, tagged signals `put_signals_tagged.csv`. Research only. No rule, feed or email change.

## Verdict: no put tier passes. Puts stay watch-only.

35 splits tested across 3 new tiers plus P1. None met the bar. The new tiers are not close: they lose money.

| Tier | Signals | Days | Win | Avg 20d | 2019-22 | 2023-26 |
|---|---|---|---|---|---|---|
| PB: home GOOD + 2 of 3 (the 10/21-22 market) | 4,972 | 55 | 38.8% | -2.66% | -1.64% | -3.62% |
| PH: home GOOD only (Nasdaq names 10/16-10/20) | 1,296 | 54 | 47.0% | -1.40% | -0.47% | -2.33% |
| PH+: home GOOD + 1-2 of 3 | 6,268 | 109 | 40.5% | -2.40% | -1.39% | -3.36% |
| P1: current watch-only rule | 780 | 43 | 59.5% | +4.74% | +8.13% | +1.24% |
| Every put onset (reference) | 45,439 | 736 | 44.3% | -1.74% | -1.19% | -2.29% |

- **Puts entered after the market has turned GOOD for puts lose.** By the time the home index 3-Day is 4/4 down, the drop has mostly happened. No split by stock context, Daily state or the index Weekly rescued it.
- **P1 fails on concentration, not on its average.** 2020's 5 days averaged +22.8%. With 2020 removed the average is +0.68%. Day-weighted (each signal day counted once) it is -1.87%: a few crowded days carry it.

## October 2026 check

Put signals the system flagged 10/12-10/23 (outcome tracker, about 9-11 sessions in, partial):

| Flagged | n | Win | Avg | Median |
|---|---|---|---|---|
| 10/12-10/15, before the Nasdaq turned GOOD for puts | 40 | 72% | +4.1% | +7.0% |
| 10/16-10/23, after it turned GOOD | 53 | 26% | -4.0% | -3.5% |
| All | 93 | 46% | -0.5% | -1.0% |

This October fits the backtest. The money was in the early names, flagged on deck on 10/13-10/14 while the Nasdaq 3-Day had closed 0/4 but its forming bar was 4/4 down. The names that would have been "held by market" after 10/16 lost on average. A put tier keyed to the market being GOOD would have put you in the losing half.

## What this means

1. Do not take any market-GOOD put tier live. The Held lane's "review, do not chase" is now backed by data.
2. The open question is early puts: the stock's 3-Day onset while the home index is turning but has not closed GOOD. That pattern was P1's best days and this October's winners. It was found after looking at the data, so it needs its own pre-registered test before anyone trusts it.

## Follow-up: early put test (approved and run 2026-10-30)

Rules in `PREREGISTRATION-early-put.md`, script `early_put_test.py`, table `early_put_results.txt`, signals `early_put_signals.csv`. Entry at the close of the 3-Day bar's 2nd day, from the partial (2-day) forming bar, rebuilt for 1,202 stocks and the three indexes with no look-ahead. 34,213 on-deck put signals, 2019 to 2026.

| Tier | Signals | Days | Win | Avg 20d | 2019-22 | 2023-26 |
|---|---|---|---|---|---|---|
| EP: home forming 4/4 down, not closed GOOD | 7,639 | 155 | 45.3% | -1.04% | +0.30% | -2.42% |
| EP1: EP + Daily not spent | 2,353 | 141 | 40.9% | -2.41% | -0.84% | -3.74% |
| EP-G: home already closed GOOD | 5,885 | 137 | 39.7% | -2.96% | -3.14% | -2.73% |
| EP-N: home not turning | 20,575 | 533 | 46.9% | -1.18% | -1.03% | -1.31% |
| Every on-deck put | 34,213 | 759 | 45.3% | -1.45% | -1.12% | -1.78% |

**Verdict: fails.** EP loses money and does no better than EP-N, so the index turning adds nothing. Only 2020 was positive (+8.7%). Waiting for the market to break (EP-G) is the worst of all, which matches the first test.

**October:** EP would have flagged LRCX, TTMI, COHR, AMKR and CRDO on 10/15 (Nasdaq forming 4/4 down, not yet closed GOOD). They worked. Across 155 historical days the same rule averaged -1.04%. October was a good draw from a rule that loses on average, not a pattern to build on.

## Follow-up 2: REV pattern (Oliver's ORCL and HD examples), run 2026-10-30

Rules in `PREREGISTRATION-rev.md`, script `rev_test.py`, table `rev_results.txt`, signals `rev_signals.csv`. The 3-Day %K hooks down off 70+ while the Weekly %K is spent at 80+ (the feed's REV TEST lane). 1,202 stocks, 29,745 put episodes, 2019 to 2026.

| Puts, REV | Days | Win 20d | Avg 5d | Avg 10d | Avg 20d |
|---|---|---|---|---|---|
| All | 767 | 46.7% | -0.49% | -0.71% | -1.06% |
| 3-Day puts score 4/4 (ORCL-like) | 453 | 44.4% | -0.79% | -0.89% | -1.46% |
| Daily not spent | 712 | 46.9% | -0.46% | -0.68% | -1.04% |
| Stock Weekly puts 3/4+ | 171 | 44.4% | -0.81% | -0.96% | -1.77% |

**Verdict: fails at 5, 10 and 20 sessions, in every split.** The test flags both examples (ORCL 6/10: +30% at 20 sessions; HD 7/13: +1.2% at day 5, -4.1% at day 20). They are two of 29,745 episodes that averaged a loss.

**Unexpected finding (reference group, not a candidate under this pre-registration):** the mirror for calls (3-Day %K hooks up off 30 or less while the Weekly %K is at 20 or less) met all six conditions at 20 sessions: 26,963 episodes, 739 days, 58.5% win, +2.47% average, +2.60% in 2019-22 and +2.35% in 2023-26, positive in every year. It needs its own pre-registered test against the current call tiers before any use.

## Follow-up 3: REV calls, run 2026-10-30

Rules in `PREREGISTRATION-rev-calls.md`, script `rev_calls_test.py`, table `rev_calls_results.txt`. 26,736 REV call episodes, 2019 to 9/2026. Drift baseline = average 20-session return of all 1,140 universe stocks from the same entry day.

| Group | Days | Win | Avg 20d | Excess over the universe | Verdict |
|---|---|---|---|---|---|
| All REV calls | 734 | 58.7% | +2.50% | **+0.05%** | fails Q1: it is market drift |
| REV calls that are not tier signals (96%) | 733 | 58.2% | +2.33% | -0.05% | fails Q2 |
| REV calls with 0 majors GOOD | 579 | 59.6% | +2.76% | +0.00% | no edge |
| REV calls that are also A+/A/B signals (4%) | 88 | 71.4% | +6.88% | +2.57% | the tier does the work |

**Verdict: fails.** The +2.5% is what any stock in this universe did over the same 20 sessions. The REV pattern adds nothing beyond buying a random stock that day. Do not add a REV calls lane.

**Same check on the earlier groups:** put returns line up with the universe too (REV puts and every put onset lag the universe by 0.00% and -0.06%), so the put signals carry no relative information either. The call tiers do: A+ +1.12% and B +1.12% excess over the universe. **A shows -0.48%: its +3.57% average is mostly market drift.** That is a finding about a live tier and needs its own review before any change.

## Bottom line

Every put rule tested (three pre-registered tests: market tiers, early puts, the REV pattern; 45+ splits) fails the bar. Buying puts on a GW 3-Day onset has lost money since 2019 in every market state tried, except P1's concentrated 2020 days. Puts stay watch-only. Do not promote any put tier to live on this evidence.
