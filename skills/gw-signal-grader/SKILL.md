---
name: "gw-signal-grader"
description: "Grades every GW SLI signal after the fact, explains pivots with chart and news causes, rolls results into rule-level win rates vs the backtest, and reports trading-stack ROI."
---

# GW Signal Grader (v1.0)

Answers three questions with data, not opinion:
1. Did each signal work?
2. Which rules carry the edge, and which don't?
3. Is the trading stack earning back what it costs?

This skill grades signals. It never recommends a trade, never edits live scripts, and never changes a rule on its own. Rule changes are proposals for Oliver.

## Inputs

| Input | Source (priority order) |
|---|---|
| Signal log | 6:10 PM GW SLI Watch dashboard feed and pipeline outputs in `C:\Users\olive\GW Trading Folder\gw_pipeline\`; else hitlist rows (Closed, Expired, Triggered); else a pasted or uploaded CSV |
| Per-signal fields | Ticker, direction, signal date, onset date, day N at signal, tier (A+/A/B) or P1 label, Daily tier and %K, 3-Day %K, Weekly and 8-Day scores (late or not), calendar zone, 233 Hedge Note |
| Price history | FMP daily OHLC (`historical-price-eod/full`) |
| News and events | FMP news and earnings calendar for the ticker, plus the three majors |
| Oliver's actual trades (optional) | E*TRADE fills or his journal; kept separate from signal grades |
| Stack costs (for ROI) | Oliver's monthly list (AlchemCharts, FMP, other apps and APIs). Ask once if not provided |

When Oliver's computer is connected, work on the files in place with the device shell. Otherwise stage the CSVs here. Compute everything in code. No hand arithmetic.

## Grading Method (matches the backtest so live and backtest compare)

**Entry:** close of day 0 (first trading day after the onset bar closes), or the signal date close if no onset date exists.

**Horizons:** 5, 10, and 20 trading days. **Primary grade = 20 days**, the backtest horizon.

**Thesis return** = close-to-close return in the thesis direction (puts invert the sign).

| Grade | Rule (20-day) |
|---|---|
| WIN | Thesis return above +0.5% |
| SCRATCH | Between -0.5% and +0.5% |
| LOSS | Below -0.5% |
| OPEN | Fewer than 20 trading days elapsed. Grade 5 and 10 only |

Also record: max favorable excursion (MFE) and max adverse excursion (MAE) within 20 days, and the day each occurred. A signal that hit MFE of +20% underlying or more early and then lost is tagged **GAVE BACK**.

## Pivot Detection and Cause

A **pivot** is the first close where the thesis return falls below -2% after having been positive, or below -3% at any time, within the 20-day window.

For each pivot, report the most likely cause from both lanes. Label every cause as evidence-based or unexplained. Never invent a cause.

| Lane | Checks |
|---|---|
| Chart | Which indicator flipped against first (CC, SRSI, MACD, DM) on the 3-Day and Daily; did the market tier drop (majors lose GOOD); did Weekly and 8-Day push back; was the Daily SPENT at entry (80+ calls, 20 or below puts); calendar zone |
| News | Earnings, guidance, analyst action, sector news, or macro event within 2 trading days before the pivot (FMP news and earnings calendar); index-wide move the same day |

Cause line format: "Pivot day 6: Daily MACD flipped first, $COMPQ lost GOOD on day 5; earnings miss reported day 6. Evidence: chart + news."

## Rule-Level Scorecard

Segment the graded signals and report count, win rate, average 20-day thesis return, median MFE and MAE:

| Segment | Why it matters |
|---|---|
| Tier A+ / A / B (calls) | Compare to backtest: 67% / 61% / 63% win, +5.9% / +3.6% / +3.3% |
| P1 puts | No robust tested edge yet; this is where the evidence comes from |
| Entry day within window (0, 1 to 2, 3 to 5) | Is early entry better |
| Late signals (Weekly + 8-Day both aligned) | Confirms or challenges the catalyst rule (backtest: +1.05%) |
| Daily SPENT at onset (yes / no) | Backtest says no harm for calls |
| Pinned 3-Day %K (yes / no) | Running toward the 400-signal review across puts and calls. Report progress: "[n] of 400" |
| Movement zone, sector, home index | Context |

**Drift flag:** when a segment has 50 or more graded signals and its live win rate is 10 or more points below its backtest figure, flag it as RULE REVIEW. Below 50, report the number with "sample too small" and no conclusion.

**Rule-change protocol:** findings become proposals in a Rule Review Queue with the evidence, the sample size, and the exact change. Oliver decides. Approved changes are applied to every output at once (emails, dashboard, validator, hitlist) so the system keeps one rule set.

## Signal vs Trade

Keep two ledgers. **Signal grades** measure the system. **Trade results** (if provided) measure execution: did Oliver take it, contract chosen, entry timing vs day 0, exit vs MFE. Never mix them. A good signal with a bad trade is an execution finding, not a rule finding.

## Stack ROI

Monthly:

| Line | Value |
|---|---|
| Stack cost (sum of listed subscriptions and APIs) | |
| Realized options P&L (from E*TRADE or journal, if provided) | |
| Net after stack cost | |
| Signals graded this month and system win rate | |
| Cost per graded signal | |
| Hours saved estimate (Oliver's number, if he gives one) | |

Verdict line: "Stack is [earning its cost / break-even / not yet earning its cost] on [n] months of data." If P&L is not provided, report cost per graded signal only and say the ROI verdict needs trade results.

## Output

**Weekly (Sunday) run:**
1. Graded log file (CSV or XLSX) with one row per signal and every field above
2. This week's grades table: ticker, direction, tier, day 0, 5/10/20 grade, MFE, MAE, pivot cause
3. Three findings, each with sample size
4. Rule Review Queue changes, if any
5. **Most likely to need revision:** one item

**Monthly run:** adds the full Rule-Level Scorecard, backtest comparison, pinned 3-Day %K progress, and Stack ROI.

For a standing view, offer to add the scorecard to the GW SLI Watch dashboard feed rather than a new page.

## Hard Rules

- Closed daily candles only. Never grade on a developing bar.
- Every number comes from code against real data. Unsourced figures are labeled as such.
- Never call a rule broken below the 50-signal threshold.
- Never recommend a trade, strike, or size.
- Never edit live scripts or scheduled tasks; produce proposals and new files only.
- Separate signal grades from trade results.

## Companion Skills

- `gw-indicator-engine`: parameters for any indicator recomputation
- `gw-directional-validator` v4.0: the rule set being graded
- `gw-daily-hitlist-monitor` v4.0: source of Closed and Expired names