# Grok independent review: GW trading system (2026-11-24)

Reviewer: Grok (independent read, per `GROK-INSTRUCTIONS.md` cross-model check).
Scope: analysis and odds only. No buy/sell calls. No rule changes. Every figure is quoted from a repo file.
Files read: `GROK-INSTRUCTIONS.md`, `context/profile.md`, `context/operating-preferences.md`, `context/workstreams/gw-trading.md`, `local/gw-trading/00-GW-INDEX.md`, `local/gw-trading/01_System/CURRENT-SOURCES.md`, `local/gw-trading/AGENTS.md`, `local/gw-trading/01_System/GW_OPERATING_MAP.md`, and the results files cited below.

## Summary

| Section | Content |
|---|---|
| Verdict | **Rework** |
| Top 3 issues | 1. The goal and the system measure different things. 2. Too many paper lanes for the evidence. 3. The source of truth is stale and conflicts with itself. |
| Fixes | Re-aim GW as a context layer. Grade on the 5-day horizon. Cut lanes from the card. Refresh `CURRENT-SOURCES.md` (proposed in this PR). |
| Risk flag | The proposed 233 pass bar (Q3). FMP 233 history depth is unverified, so the test may be underpowered. |

## Verdict: Rework

The research is honest and well run. Pass bars are written first. Bugs are caught and disclosed. The holdout was done.
The system itself has no proven edge, and it is aimed at the wrong target for Oliver's stated goal.

| Evidence | Figure | File |
|---|---|---|
| Call tiers out of sample | Edge +0.1% to +0.4% per signal day, not distinguishable from zero | `03_Journal/Review_Logs/2026-11-06-gap-tests/2026-11-06-gap-test-report.md` (Bottom line) |
| Best rule card on established names | Stock edge +0.22%, calls -6.3% | `03_Journal/Review_Logs/2026-11-11-earnings-blackout/RESULTS.md` (New finding) |
| Option cost | Calls lose at every cost level from 3% to 20%. Median live spread 16.7% | same file (Cost sensitivity) |
| Puts | No rule passes in 3 preregistered tests, 45+ splits | `03_Journal/Review_Logs/2026-10-30-put-tier-test/RESULTS.md` (Bottom line) |
| Coverage | 2.3% of 10%+ up-moves start near a core tier | `03_Journal/Review_Logs/2026-10-23-opportunity-test/2026-10-23-opportunity-test-v2-summary.md` (section 3) |

Rework does not mean rebuild the code. It means change the job GW does: context and timing input, not the trade trigger.

## Top 3 issues

### 1. The goal and the system measure different things

| Goal (Oliver) | System as built | File |
|---|---|---|
| 4% to 25%+ moves | Tests score average 20-day edge vs the average stock | `context/workstreams/gw-trading.md` line 48; `2026-11-06-gap-test-report.md` (Tiers table) |
| Hold 1 to 5 days | Options rule 45 to 60 DTE, exit by day 20 | `01_System/CURRENT-SOURCES.md` line 40; `context/workstreams/gw-trading.md` line 8 |
| Catch more big moves | Built for precision, not coverage. 2.3% capture | `2026-10-23-opportunity-test-v2-summary.md` (section 3) |
| Fast lanes A momentum, B snapback, C earnings | No spec, pass bar or result for A, B or C anywhere in the repo | `00-GW-INDEX.md` line 96; `context/workstreams/gw-trading.md` line 49 |

- No backtest in the repo measures the share of signals that reach +4% within 5 sessions. That is the number Oliver's goal needs.
- The short-hold data that does exist is weak: no-tier names +0.40% at 5 sessions; tier A negative at 5 and 10 sessions (`2026-10-23-opportunity-test-summary.md`, Other findings).

### 2. Too many paper lanes for the evidence

| Lane | Evidence in repo | File |
|---|---|---|
| REV TEST | Fails for puts at 5, 10, 20 sessions. Calls version is market drift (+0.05% excess) | `2026-10-30-put-tier-test/RESULTS.md` (Follow-up 2 and 3) |
| Trade D news run | No edge. 5-day avg +0.5% all up days, -0.5% NVDA type | `Claude outputs/2026-11-23-news-run-test/RESULTS.md` |
| SPENT entries | 11/06: spent Daily = skip. 11/19: SPENT weakest or near weakest for calls in every period. Live "SPENT wins" is puts in one falling tape (16 dates) | `2026-11-06-3day-daily-report.md`; `Claude outputs/2026-11-19-spent-and-market-tests/RESULTS.md` (section 1) |
| Gate-blocked | Market gate decides how often you trade, not whether it works | `2026-11-19 RESULTS.md` (What this means, item 1) |
| RS Leader | About 2x the big losses of core. Haircut to roughly +2% to +3% for survivorship | `2026-10-23-opportunity-test-v2-summary.md` (sections 2, 3) |

- Eight lane groups run at once (`00-GW-INDEX.md` section 6, lines 86 to 97). Most have fewer graded dates than needed to read anything.
- More lanes on short live windows raise the false-positive risk. The 10/23 test already ran 1,111 call groups (`2026-10-23-opportunity-test-summary.md`, Caveat 4).
- This is the "only works in perfect conditions" feeling. Each lane adds a filter. Filters cut trades without adding edge.

### 3. The source of truth is stale and conflicts with itself

| Conflict | Where | Where it conflicts |
|---|---|---|
| Header says "Updated 2026-10-05" | `CURRENT-SOURCES.md` line 3 | Test status was added 11/10; 11/19 to 11/23 results are missing |
| "Spent = half size" listed as a current rule | `CURRENT-SOURCES.md` lines 26, 39 | Same file line 14: spent = skip |
| Tier win rates 67% / 61% / 63% still in the rules body | `CURRENT-SOURCES.md` line 46 | Same file line 18: do not quote |
| Authority #1 is a Claude doc and a Google Doc | `CURRENT-SOURCES.md` line 26 | Neither is in the repo. Reviewers cannot read the top source |
| `Claude outputs/2026-11-10-tests/` cited | `CURRENT-SOURCES.md` line 15 | Folder not in the repo |
| `04_Education` = Gary's source material | `CURRENT-SOURCES.md` line 57 | `00-GW-INDEX.md` line 116: plain-language guides for Oliver |
| Puts use the live P1 rule on dashboard and emails | `context/workstreams/gw-trading.md` line 30 | P1 day-weighted -1.87%; gap report says drop P1 |
| Discovery beta >= 1.2 | `context/workstreams/gw-trading.md` line 23 | `GW_OPERATING_MAP.md` line 295: beta >= 1.5 |
| Discovery adds tickers only after Oliver approves | `local/gw-trading/AGENTS.md` (Controlled promotion) | `GW_OPERATING_MAP.md` line 115: Sunday task rebuilds `tickers.txt` every week |
| Daily state at onset | `2026-11-06-3day-daily-report.md`: 4/4 fresh best (+0.81% OOS), spent -0.11% | `2026-11-19 RESULTS.md`: FRESH +0.03 in 2010-18, RUNNING +0.78 best. Definitions differ (4/4 + %K vs live `daily_state`) |

## Fixes (specific edits, all proposals)

| # | Fix | Type | File |
|---|---|---|---|
| 1 | Refresh the test status table, flag superseded lines, note files not in repo | Doc edit (in this PR) | `local/gw-trading/01_System/CURRENT-SOURCES.md` |
| 2 | Write a one-page spec and pass bar for Trade A, B and C before they show on the card. Score each on: share reaching +4% within 5 sessions, worst 5-day move, signal dates | New doc (Claude to build) | `Claude outputs/<date>-fast-lanes/00-PREREGISTRATION.md` |
| 3 | Add 5-session grading to every scorecard view. Fields `r5n` already exist | Dashboard view only | `GW_OPERATING_MAP.md` 2026-11-10 section |
| 4 | Move REV TEST, Trade D, SPENT entries and Gate-blocked off the card into a background log | Card change, Oliver approval | `00-GW-INDEX.md` section 6 |
| 5 | Oliver decides: keep or drop the P1 puts display and the SPENT entries lane, given the tests | Decision, not an edit | `context/workstreams/gw-trading.md` lines 30, 42 |
| 6 | Confirm the live Discovery beta (1.2 or 1.5) and whether Sunday adds need approval | Decision | `gw-trading.md` line 23; `GW_OPERATING_MAP.md` lines 115, 295; `AGENTS.md` |
| 7 | Reconcile the two Daily-state results with one definition before any Daily rule is shown as "best" | Research note | `2026-11-06-3day-daily-report.md`; `2026-11-19 RESULTS.md` |

## Risk flag

**The 233 pass bar in Q3.** `2026-11-06-3day-daily-report.md` says FMP Premium "should go back about 3 years." That is unverified. If history is shorter, the test can kill the idea but not prove it.

## Section 7: open questions

### Q1. Is there a version with a real out-of-sample edge, or should direction come mainly from other evidence?

**Answer: No version has passed. Direction should come mainly from other evidence. Use GW as a context and timing check.**

| Candidate | Out-of-sample result | File |
|---|---|---|
| Call tiers A+/A/B | +0.1% to +0.4% per signal day. Inconclusive by its own bar | `2026-11-06-gap-test-report.md` (Test 4) |
| Rule card (3-Day onset, Daily 4/4 fresh) | +0.81% edge, but +0.22% on names with earnings history | `2026-11-06-3day-daily-report.md`; `2026-11-11-earnings-blackout/RESULTS.md` |
| Gate on QQQ | +0.59% vs +1.04% any day | `2026-11-06-gap-test-report.md` (Test 3) |
| Any put rule | None pass | `2026-10-30-put-tier-test/RESULTS.md` |

What GW does show in both periods: a spent or 3/4 Daily at onset is worse than baseline (`2026-11-06-3day-daily-report.md`). That is useful as a "not now" filter. It is not an entry engine.

### Q2. Which tested finding best supports 4% to 25%+ moves held for days, not 20?

**Answer: The finding that the move happens around the 3-Day onset. Waiting removes the edge. No repo test shows an edge on a 1 to 5 day hold yet.**

| Finding | Supports short holds? | File |
|---|---|---|
| Waiting for the Daily to turn removes the edge; move happens around the onset | Yes, on timing | `2026-11-06-3day-daily-report.md` |
| 233 already running your way: 67%, +2.0% at 10 sessions (132 signals, 20 dates) | Leans yes, exploratory | `Claude outputs/2026-11-20-233-backtest/RESULTS.md` |
| 3-Day onsets sit near 13.3% of 10%+ moves vs 2.3% for core tiers | Wider net, not an edge | `2026-10-23-opportunity-test-v2-summary.md` (section 3) |
| No-tier names +0.40% at 5 sessions; tier A negative at 5 and 10 | No | `2026-10-23-opportunity-test-summary.md` |
| News runs: 5-day avg +0.5% or worse | No | `Claude outputs/2026-11-23-news-run-test/RESULTS.md` |

Gap: the 45 to 60 DTE, day-20 option rule (`CURRENT-SOURCES.md` line 40) is built for a 20-day hold. No test models a planned 1 to 5 day option hold.

### Q3. Is the 233 "already running your way" result worth a preregistered test?

**Answer: Yes. It is the only new timing idea with a large gap (67% vs 40%). It rests on one stretch: 22 signal dates, Oct to Nov 2026 (`Claude outputs/2026-11-20-233-backtest/RESULTS.md`).**

Draft pass bar, to be fixed before any run (proposal only):

| Item | Draft |
|---|---|
| Data | 233-minute bars rebuilt from FMP 5-min history, 2023 to 2026 (confirm depth first) |
| Signal | Not-late 3-Day onset. Test group: 233 %K 80+ (calls) or 20- (puts) at 1:23 on signal day. Control: all other onsets |
| Outcome | Day-weighted edge vs the average stock at 5 and 10 sessions. Share reaching +4% within 5 sessions |
| Pass | 60+ signal dates, day-weighted 10-session edge +0.7% or more, 55%+ of dates positive, same sign in both halves (2023-24, 2025-26) |
| Drop | Edge under +0.3%, under 50% of dates positive, or sign flips between halves |
| Note | Bars mirror the 11/06 holdout bar (`Claude outputs/2026-11-06-gap-tests/00-PREREGISTRATION.md`, Test 4). 2010 to 2018 233 data does not exist, so this cannot meet the holdout rule. Label it as a deviation |

### Q4. Which paper lanes should be cut to reduce noise on the Stock Direction Card?

**Answer: Take four off the card. Keep logging in the background so no data is lost.**

| Lane | Action | Reason | File |
|---|---|---|---|
| REV TEST | Off card | Failed puts and calls | `2026-10-30-put-tier-test/RESULTS.md` |
| Trade D news run | Off card | No edge; built at request | `Claude outputs/2026-11-23-news-run-test/RESULTS.md` |
| SPENT entries | Off card | Contradicts spent = skip; live win is one falling tape | `2026-11-06-3day-daily-report.md`; `2026-11-19 RESULTS.md` |
| Gate-blocked | Off card, tag only | Market gate does not change the stock edge | `2026-11-19 RESULTS.md` |
| RS Leader | Background log | Best big-move finder, 2x big losses, survivorship haircut | `2026-10-23-opportunity-test-v2-summary.md` |
| Core paper book | Keep | Forward test of frozen rules | `00-GW-INDEX.md` section 6 |
| 5-day exit lane | Keep | Matches the 1 to 5 day goal | `context/workstreams/gw-trading.md` line 42 |
| Options shadow | Keep to end of 30 days | Started 2026-10-27 | `context/workstreams/gw-trading.md` line 41 |
| Trade A/B/C | Keep only after each has a spec and pass bar | Undefined in repo | `00-GW-INDEX.md` line 96 |

### Q5. Live scan about 380 names vs backtest about 1,008. Does the gap matter?

**Answer: Yes, for two reasons. Coverage, and the universe drives the result.**

| Point | Evidence | File |
|---|---|---|
| Fewer names means fewer big moves caught. Example 10/23 movers not scanned live: LKQ, RHI, VZ, T, RIG | Opportunity test v2 | `2026-10-23-opportunity-test-v2-summary.md` (section 4) |
| The wide scan (about 1,090) runs for the dashboard only. It is not handed to the 1:24 and 1:45 scans | Operating map | `GW_OPERATING_MAP.md` line 309 |
| Universe composition moved the result: the +4% OOS option figure came from the 34% of signals without earnings history | Earnings blackout | `2026-11-11-earnings-blackout/RESULTS.md` |
| Discovery adds smaller, high-beta names ($1B+ cap) the backtest universe ($5B+) filtered out. Live Discovery results are untested ground | Operating map | `GW_OPERATING_MAP.md` lines 295, 299 |
| Edge is measured vs the average stock in the universe. A different universe changes the baseline | Gap test prereg | `Claude outputs/2026-11-06-gap-tests/00-PREREGISTRATION.md` (Shared definitions) |

Implication: live paper results on My list + Discovery cannot confirm or reject the backtest. Compare like with like, or label the difference on the card.

## Side notes (not part of the verdict)

- `GW_OPERATING_MAP.md` line 75 lists "Revoke and replace the FMP API key. It is printed in plain text in `gw_pipeline\logs\weekly_universe_*.log`." The repo does not show whether this was done. Worth a check on the PC.
- The 233 backtest and news run test are cited in `00-GW-INDEX.md` but not in the `CURRENT-SOURCES.md` test status table.
