# GW gap tests: results and what to change (2026-11-06)

Research only. No pipeline file, scheduled task, rule file or dashboard was changed.
Pass bars were written before any test ran: `Claude outputs/2026-11-06-gap-tests/00-PREREGISTRATION.md`.
Scripts and raw output live in the same folder (`results_insample.txt`, `results_holdout.txt`, `results_slots2.txt`, `results_c3.txt`).

---

## Bottom line

1. **The edge did not survive out of sample.** On 2010-2018 data (never used to build the rules), A+/B stocks beat the average stock by +0.07% per trade, or about +0.1% to +0.4% per signal day. That is zero, not +1.1%.
2. **Gate days did not beat random days out of sample.** QQQ averaged +0.59% over 20 days after a gate onset in 2008-2018, against +1.04% from buying on any day.
3. **Single-stock calls lose money out of sample under every exit and contract tested.** ATM calls: -4% to -7% per signal day. Deep ITM calls: -1.5% to -1.9%. Debit spreads: about 0% before real costs and negative after.
4. **2019-2026 looked good because the rules were built on 2019-2026.** In that window A+/B stocks rose +4.3% vs +1.7% for any stock. Out of sample: +1.1% vs +1.2%.
5. **Recommendation: do not go live on these rules.** Keep paper tracking with the rules frozen, cut the work that has no edge behind it, and simplify the dashboard to match.

Survivorship note: the 2010-2018 test uses today's tickers, so stocks that died in that period are missing. That bias helps calls. The true out-of-sample result is likely a little worse than shown.

---

## What was tested and what passed

**Verdict** shows the pre-registered pass/fail. **Robust** = option returns capped at +300% and days with fewer than 3 names dropped. Robust is a labeled deviation, added because single-name days were swinging the averages.

| # | Test | In sample 2019-2026 | Out of sample 2010-2018 | Verdict |
|---|---|---|---|---|
| 7 | Clustering | 78 A+/B signal days. Edge +1.09%/day, 90% range -0.18 to +2.33, t = 1.46 | 115 days. Edge +0.40%/day raw, +0.11% robust | Edge is not significant in either period |
| 1 | Exits (drop +20% target) | E1 beats E0 by +8.9 pts (raw). Robust: +5.9 pts, but only +1.1 pts in 2023-26 | E1 -4.7%/day vs E0 -4.3% (raw). Robust: -5.6% vs -6.0% | Raw PASS in sample. **Does not hold out of sample.** Not proven. |
| 2 | Contract | Debit spread best (+8.6%/day at 6% cost) | Debit spread +1.8%/day raw, +1.1% robust, before real costs | **Drop.** Real E*TRADE spread cost is 14-28% round trip; above about 10% the result goes negative. |
| 3 | QQQ/SPY on the gate | QQQ +4.27%, 82% up (17 days) | QQQ +0.59%, 69% up (29 days); any-day QQQ +1.04% | **DROP** (mean under +1.5%) |
| 4 | Holdout | n/a | A+/B: 115 days, edge +0.40%/day, 61% of days positive | **INCONCLUSIVE** by the pre-set bar. Robust edge +0.11%. Every option version loses. |
| 5 | 5 slots vs 2 | 5 x $450 beats 2 x $1,000 on every risk measure (below) | Not run, since no option version is positive | Mechanics favor 5 slots, but there's no edge to scale |
| 6 | 2-of-3 gate | Adds 1 new signal day; added names edge -0.43%/day | n/a | **FAIL** |

### Tiers, out of sample (stock moves, 20 days)

| Tier | Signal days | Move per day | Edge vs avg stock | Days up |
|---|---|---|---|---|
| A+ | 43 | +1.37% | +0.11% | 74% |
| A | 49 | +1.23% | +0.00% | 61% |
| B | 72 | +1.39% | +0.57% | 68% |
| Any stock, any day | all | +1.16% | 0 | 66% |

A+ was the best tier in 2019-2026 (+1.55% edge per day). Out of sample it's indistinguishable from a random stock.

### Puts (P1), in sample, day-weighted

- Move: -1.87% per day (37% of days won). The +4.7% per-trade figure came from 2020 clustering.
- Edge: -1.04% per day.
- Drop it.

### Slots, in sample only (for the record)

| Config (A+/B/A, C0 contract) | Trades/yr | Median year | 20th pct year | Losing years | Worst drawdown |
|---|---|---|---|---|---|
| 2 x $1,000, current exits | 10.9 | -$110 | -$1,145 | 54% | -$11,326 |
| 2 x $1,000, no target | 6.7 | +$242 | -$1,125 | 44% | -$11,003 |
| 5 x $450, current exits | 27.5 | -$61 | -$790 | 53% | -$7,671 |
| 5 x $450, no target | 16.6 | +$618 | -$530 | 33% | -$5,958 |

- Even in sample, with the rules fitted to the data, the current exits lose money about half of all years.
- Within-day correlation of 20-day moves is 0.16, lower than I assumed. 5 names give about 3 independent bets on a signal day; 2 names give about 1.7.
- Affordability: 87% of signal days had 5+ names with a 1-contract premium of $450 or less.

### Model checks

| Assumption | Checked against | Result |
|---|---|---|
| IV = 1.2 x 20-day realized vol | E*TRADE chain 11/5, 28 liquid names | Median 1.20. Assumption holds (one snapshot). |
| 6% round trip, single call | Same chain, open interest 500+ | 3.3% (halfway fill) to 6.5% (natural). Fair. |
| 6% round trip, debit spread | Same chain | 14% to 28%. **Assumption was far too low.** |
| No look-ahead | `gw_alignment_test.tf_scores` | Uses the last closed bar only. Clean. |
| Rebuild matches the pipeline | 2019-2026 signals rebuilt from scratch | 100% of pipeline A+/A/B signals reproduced |

---

## What this means for your questions

**"Which rules actually work?"**
Out of sample, none of the call tiers picks stocks that beat the market. The gate puts you in on days when stocks drift up about as much as on any other day. The 2019-2026 results came from a strong bull market plus rules tuned on that same window.

**"Catch more 4-25% trades."**
Options need the stock to rise about 2.5-3% in 20 days to beat time decay and costs. Out of sample, these signals deliver about +1%. Adding trades means adding more of the same losing expectancy.

**"Return on app spend."**
Without a tradeable edge, the trading stack returns nothing. Until something passes a holdout, it is research spend.

**"I feel I am missing trades."**
The data says no. The quiet weeks cost you nothing.

---

## Changes I recommend

All of these need your approval. `AGENTS.md` makes `gw_pipeline`, scheduled tasks and notifications read-only without it.

### System

| Change | Why | Effort |
|---|---|---|
| Go-live bar becomes: **must pass an out-of-sample test first** | The 20-closed-trade bar can't detect this edge size. History can, and it just said no. | Rule text only |
| Freeze rules. Paper book keeps running as a forward test | Every new rule tested on 2019-2026 adds to the multiple-testing problem | None |
| Drop tier A | No edge in either period | Small |
| Drop P1 puts | Day-weighted negative | Small |
| Drop the +20% target talk; keep the current exits in paper | Exits don't matter when the entry has no edge | None |
| Stop building new setups and indicators on 2019-2026 | The holdout shows that period overstates everything | None |
| Any future idea must pass 2010-2018 first | That holdout data now exists in `Claude outputs/2026-11-06-gap-tests/hist_ext` | Reuse `run_holdout.py` |

### Dashboard (spec)

**Simple tab becomes three lines:**

1. `RESEARCH MODE. No live trades. Rules failed the 2010-2018 holdout on 11/6.`
2. `Gate today: OPEN / CLOSED for calls` (status only, no "Your move")
3. `Paper book: X signal days closed. Day-weighted option result Y%. Out-of-sample bar: not met.`

**Remove or park:**

| Item | Action |
|---|---|
| "Your move" and play suggestions | Hide while in research mode. They imply a tradeable edge. |
| Market Compass (4:40 PM) | Pause. Index timing showed no edge out of sample. |
| Missed movers | Remove. Hindsight only. |
| Earnings read (6:45 PM) | Pause. It only matters when trading. |
| Chart survey twice a day | Once a day at most |
| Watchlist/conditions blocks (about 1 MB a day) | Collapse to gate status plus a count |
| 1:24 PM alert and 1:45 PM confirm emails | One evening summary email |
| E*TRADE option pulls twice a day | Once a day, for paper pricing only |
| Alpha Vantage subscription | Cancel unless used for something specific |

### Spend

- Keep FMP only while research continues. It made today's holdout possible in about 2 minutes.
- Cut or pause everything else that feeds live-trade decisions until a rule passes a holdout.

---

## If you want to keep researching

These are the only directions left with a real chance, each needing its own pre-registered holdout test:

1. **Sit out bad markets.** Test whether the gate helps more as a *don't-be-long* signal (avoid holding QQQ when the gate is closed) than as an entry signal. That's a timing question for an index fund, not options.
2. **Ask Gary for his trade log.** If he has real dated trades, testing his actual entries beats reverse-engineering them.
3. **Shares instead of options.** Out of sample, shares on A+/B days made +1.3% per 20 days, about what the market made. Buying an index fund does that with no system needed.

My honest read: the system as coded is a market-drift detector. You don't need it to own the market. And it doesn't add enough to pay for options.
