# GW Operating Map

Last updated: 2026-09-26 (email fix confirmed 9:12 AM). Owner: Oliver Jordan.
Folder: `C:\Users\olive\GW Trading Folder`

## Design rule

The computer computes. Claude judges and writes the Sheet. Each file has one writer.

| Layer | Runs on | Job |
|---|---|---|
| Windows Task Scheduler + Python | Oliver's PC | Pull FMP data, score SLI, write CSVs, send emails |
| Claude scheduled tasks | Cloud, reads email and Sheet | Triage, stamp the Sheet, promote candidates, flag stale rows |
| Oliver | AlchemCharts | Gate 0, 233 read on closed candle, the trade decision |

## Daily timeline (weekdays, ET)

| Time | Job | Where | Reads | Writes |
|---|---|---|---|---|
| 7:52 AM | GW Hitlist Bridge Refresh | Claude | Sheet (Active rows) | `gw_pipeline\hitlist_active.txt` |
| 8:30 AM | GW Morning Scan | Windows | tickers.txt, hitlist_active.txt, FMP | morning CSV, **GW MORNING PREP email** |
| 8:59 AM | GW Pre-Market Hitlist Scan | Claude | morning email, Sheet, gw_stage JSON | Sheet cols M to R, new Active rows (max 5), Triage Log |
| 1:00 PM | Gw 123 gate check | Claude | morning email | Pull list before the 1:23 close |
| 1:24 PM | GW 123pm Alert | Windows | FMP 5-min | 123pm CSV, **GW 1:23pm email** |
| 1:45 PM | GW 145pm Confirm | Windows | FMP 5-min | confirm CSV, **GW 1:45pm email** (always sends) |
| 1:58 PM | Gw afternoon 123 check | Claude | 1:45 email | Afternoon read, Triage Log |
| 6:00 PM | GW Evening Stage | Windows | tickers.txt, FMP | `gw_stage_<date>.json` for next morning |

## Weekly

| Time | Job | Where | Writes |
|---|---|---|---|
| Sun 8:05 AM | GW Weekly Universe Discovery | Windows | Appends new names to `tickers.txt` |

## Status of each job (2026-09-26)

| Job | Status | Note |
|---|---|---|
| Windows morning, 1:24, 1:45, evening | ✅ Running | CSVs written every weekday through 9/25 |
| Scanner emails | ✅ Fixed 9/26 9:12 AM | Tasks re-registered through `run_logged.bat`; scheduled runs now see the email settings |
| Weekly universe (Windows) | ⚠️ 9/13 no run, 9/20 network outage | Now fails loudly (exit 6) instead of "0 new" |
| Bridge Refresh (Claude) | ✅ Verified 9/26 | Folder approved |
| Pre-Market Scan (Claude) | ✅ Rebuilt 9/26 | Folder attached so auto-stage works. Bridge write removed. Stale review added |
| 1:00 gate check, 1:58 afternoon (Claude) | ⚠️ Idle | No email to read since 9/18 |
| Old pre-market task | ⛔ Disabled | Was stuck "pending" with no folder |
| Claude weekly universe | ⛔ Disabled | Duplicate of the Windows job, pointed at old OneDrive path |

## Logs

Every Windows GW task writes `gw_pipeline\logs\task_<name>.log` (morning, alert123, confirm145, evening). Each run records whether it can see GW_EMAIL_ENABLED, the app password and FMP key (SET or MISSING only), the full output, and the exit code.

## How the hit list changes

1. Sunday: universe grows (`tickers.txt`).
2. 6 PM: evening stage picks candidates with direction and watch zones.
3. 8:59 AM: pre-market task promotes up to 5 to Active (no verdict), stamps scan flags.
4. 8:59 AM: stale review lists rows to demote. **Oliver decides.**
5. Oliver builds the thesis and verdict with gw-directional-validator.

## Changes made 2026-09-26

| Change | Backup |
|---|---|
| `gw_schedule_setup.bat` and `run_calibration.bat` now point to `C:\Users\olive\GW Trading Folder` | `_backups\2026-09-26-sweep\root\` |
| `gw_weekly_universe.py` exits 6 when 20+ tickers fail to download | `_backups\2026-09-26-sweep\gw_pipeline\` |
| 47 dated backup files moved into `_backups\2026-09-26-sweep\` | Moved, nothing deleted |
| Bridge task reads full Sheet CSV, runs 7:52 AM ET | n/a |
| New Pre-Market task with folder attached. Old one disabled | n/a |
| Claude weekly universe task disabled | n/a |

## Oliver's checklist

| # | Action | Time |
|---|---|---|
| 1 | ✅ Done 9/26: scanner email restored | n/a |
| 3 | Approve the folder prompt for "GW Pre-Market Hitlist Scan" on its first run if asked | 1 min |
| 4 | Revoke and replace the FMP API key. It is printed in plain text in `gw_pipeline\logs\weekly_universe_*.log` | 5 min |
| 5 | Review NVR, VRSK, TEAM, LMT (staged 9/17 to 9/22, never promoted) | 15 min |
| 6 | Demote the 16 Active names with no thesis back to Watch | 10 min |

## 8-Day fix (2026-09-26)

`gw_sli_scanner.py` now builds the 8-Day from **8 trading days** anchored 2026-07-27 (`_build_8day_trading_bars`), matching AlchemCharts to the cent (AXON 8/28 bar, SNPS 6/9 bar). The old build used 8 calendar days and did not match. 31 of 223 names changed elephant read on the 9/25 data (list: `gw_pipeline\entry_timing\8day_fix_before_after.csv`). Rollback: copy `_backups\2026-09-26-8day-fix\gw_sli_scanner.py` over `gw_pipeline\gw_sli_scanner.py`.
Note: the 5-year entry-timing backfill (`backfill_log.csv`) was built with the old 8-Day. The alignment and cascade tests (`alignment_results.txt`, `cascade_test.txt`) used the correct build.

## Folder layout (cleaned 2026-09-26)

| Folder | Holds | Touch rule |
|---|---|---|
| Root | `gw_1323_alert.py`, `gw_screener.py`, all `.bat` launchers, `AGENTS.md` | Live. Scheduled jobs call these by path. Do not move |
| `gw_pipeline\` | Engine, lists, CSV outputs, cache, logs, `entry_timing\` | Live. Do not move or rename anything |
| `01_System\` | Operating map, rules, sources, master reference | Docs |
| `02_Reference\` | Skill copies, verdict/indicator/entry docs, ChatGPT validator prompt, hitlist template | Docs |
| `03_Journal\` | Trades, Timing Lab, Market Context Cards, Review Logs | Your records |
| `04_Education\` | Gary course PDFs, ES sessions, manuals, checklists | Reference |
| `05_AlchemCharts_Workspaces\` | `May 2026` workspace, Module 3 ES workspace | Open from here in AlchemCharts |
| `06_Research\` | Dated diagnostics, earnings reaction study, calibration template | Reference |
| `_backups\` | Dated backups made before edits | Keep |
| `_archive\2026-09-26-cleanup\` | Superseded staging release, unused scripts, pipeline outputs older than 30 days | Delete after Monday runs confirm clean. `RESTORE.py` undoes the move |

Correction: `gw_screener.py` IS used. `gw_pipeline\gw_run.py` calls it during the 6:00 PM Evening Stage.

## All scripts in one folder (2026-09-27)
Every script and batch file now lives in `gw_pipeline`. Moved from the top folder: gw_1323_alert.py, gw_screener.py, run_logged.bat, gw_trade.bat, run_rule_test.bat.
`gw_schedule_setup.bat` + `gw_reset_tasks_setup.bat` were merged into `gw_pipeline\gw_tasks_setup.bat` (run as administrator; registers Morning Scan 8:30, Alert 1:24, Confirm 1:45, Position Monitor 3:30, Evening Stage 6:00, Scorecard Fri 4:30; retires Entry Timing Test and Outcome Compare).
Until it is run, a temporary `run_logged.bat` forwarder in the top folder keeps the old tasks working; the setup file deletes it.
gw_trade: `cd "C:\Users\olive\GW Trading Folder\gw_pipeline"` then `gw_trade ...`.

## Cleanup + 5-min cache fix (2026-09-27)
- FMP 5-minute cache bug fixed (gw_fmp_data.get_5min): windows now snap to a Saturday grid, so older weekly chunks are reused. About 1 FMP call per ticker per run instead of about 11. This is why 09-26 used 3,411 calls.
- Freed about 1 GB. Full list: 01_System/CLEANUP_LOG_2026-09-27.txt.
- Retired and deleted: gw_entry_timing.py, gw_compare_outcomes.py, gw_backfill.py, run_backfill.bat, calibrate_fmp.py, fit_indicator_params.py, run_calibration.bat, alchem_parity_test.py, gw_fmp_probe.py, gw_edge_candidates.py, gw_gary_cases.py, _archive/, GW_Timing_Lab cache/scripts/reports.
- Kept on purpose: 3-year index 5-min history (Gate 0 research), backfill_log.csv, entry_timing/history, all results .txt files, Review_Logs, code backups from 09-26/27 (delete after a clean week).
- Sunday job deletes entry_timing/_turn_cache after use. Daily gw_scan/gw_candidates/gw_stage files: keep about 7 days.

## Weekly discovery rebuilt (2026-09-27)
The Sunday task (run_weekly_universe.bat, same schedule) now REBUILDS gw_pipeline/tickers.txt every week instead of appending to it.
| Step | Detail |
|---|---|
| Screen | FMP company screener: NASDAQ + NYSE, cap >= $5B, volume >= 500K, price >= $15, no ETFs/funds (about 800 names). Plus discovery_always.txt (SOXL) |
| History | entry_timing/history/<T>.csv refreshed (new days only; new names back to 2017) |
| Focus list | Turn test + gw_focus_list.py rerun on this universe every week |
| Select | FOCUS (top 15 per side), TURN NOW (3-Day 4/4, W + 8D not both aligned), NEAR TURN (3-Day 3/4, Weekly 2/4+). SKIP-list names dropped. Max 200 (GW_DISCOVERY_MAX) |
| Safety | Dated backup backups/tickers_<date>.txt, read-back verify, outage = old list kept (exit 6). API key masked in logs |
| Output | entry_timing/weekly_discovery_<date>.csv (reason per name), logs/weekly_universe_<date>.log |
Retired: the hard-coded top250 list and the Weekly + 8-Day 3/4+ filter (that is the late stage). Old job backed up in _backups/2026-09-27-weekly-discovery.
Not touched: options_watchlist.txt (core 25) and hitlist_active.txt.

## Market stage + focus list (2026-09-27)
| Change | Where | Switch |
|---|---|---|
| Market stage: QQQ 3-Day, Weekly, 8-Day read like a stock. GOOD = market 3-Day 4/4 your way and its Weekly + 8-Day not both aligned | gw_turns.market_stage; TURN WATCH header, TRADE PLANS, gw_trade check R10 | GW_MARKET_PROXY (default QQQ) |
| Gate 0 on the 233: BLOCK -> caution. PUTS read = WARN for puts (bounce risk) | gw_trade_rules R6, alert RULE CHECK and header | GW_GATE0_BLOCK=1 restores the block |
| Ranking: market set up first, then fresh, FOCUS, stage, not spent, RS. SKIP-list names never get a plan | gw_1323_alert._turn_picks, _plan_block | |
| Focus list: stocks that swing most when stock + market turn together (top 15 per side, consistent in both halves); SKIP list = worst responders | gw_focus_list.py -> entry_timing/focus_list.csv, .txt | rerun monthly |
| trade_log.csv records market_stage and focus | gw_trade_log.py | |

Evidence: 3-year Gate 0 test (715 days) no edge; stock calls turns with the market filter +4.41% avg20, 65% win vs +1.15%, 54% without (2018-2026). Focus list picked on 2019-22 averaged +8.79% on calls in 2023-26 vs +5.31% for all names (bigger swings, same win rate).
Backups: _backups/2026-09-27-market-stage.

## Trade plans + per-stock backtest (2026-09-26, night)
Every morning, 1:23 and 1:45 email now carries a TRADE PLANS block for up to 3 names that are ready now (fresh 3-Day turn, Weekly-turned or Nothing-turned).

| Plan line | Source |
|---|---|
| Best price | 3-Day MA2, MA3, MA21, MA34 on the pullback side, within 4% |
| Invalidation | Far edge of that zone plus a quarter ATR |
| Targets | 3-Day, Weekly, 8-Day MA21 to MA233 and BU/BL, clustered. 2 ATR target added when the first level is beyond 2.5 ATR |
| Expiration | Last Friday in the 45 to 60 DTE window before earnings (FMP earnings date). Was 21 to 45 until the 2026-10-13 rulebook (updated 2026-10-28) |
| Size, cautions | Rule 5 half size; weekly %K maturity; Daily %K room; Daily rope; 8-Day about to flip; chasing |
| Backtest | Every past 3-Day turn on that stock and side (5 years), today's stop and Target 1 replayed over 10 days |
| History says | SUPPORTS / MIXED / AGAINST / THIN, plus any indicator where today sits on the side that lost |

AlchemCharts levels verified to the cent on AMZN: MA<n> = simple average of closes (MA3 shifted 3 bars); BU/BL = MA21 +/- 2 standard deviations of 21 closes.
Weekend fix: the Weekly no longer drops the finished week on Saturday or Sunday (gw_sli_scanner.py `_drop_forming_period`).

Commands: `gw_trade plan AMZN puts` (plan + backtest). `gw_trade check ...` now prints the plan and backtest after the rules. `gw_trade open ...` records the verdict and the weak-side indicators in trade_log.csv.
Plan copies: 03_Journal/plans/YYYY-MM-DD-HHMM-<run>-trade-plans.md. Switches: GW_PLAN_BLOCK=0, GW_PLAN_MAX=3.

## Turn build (2026-09-26, evening)
| Change | Where | How to undo |
|---|---|---|
| TURN WATCH block in the morning, 1:23 and 1:45 emails: 3-Day 4/4 before the Weekly and 8-Day, fresh first | gw_1323_alert.py `_turn_block` | GW_TURN_BLOCK=0 |
| Pull queue sorted: turns ahead of aligned, fresh first, not spent first, then RS | gw_1323_alert.py `_pull_rank_key` | restore from _backups/2026-09-26-turn-build |
| RS rank (63-day vs QQQ, 0-100) in the email and gw_trade check; saved to entry_timing/rs_rank_latest.csv each run | gw_turns.py | none needed |
| SPENT is now HALF SIZE ($500 max), a WARN, not a block | gw_trade_rules.py R5 | GW_SPENT_BLOCK=1 |
| gw_trade check prints turn stage and RS; trade_log.csv records both | gw_trade_rules.py, gw_trade_log.py | |
| Research: gw_turn_timing_test.py, results in entry_timing/turn_timing.txt | gw_pipeline | rebuild cache with --build 0 110 then --build 110 999 |

Deleted 2026-09-26 (Oliver's request): the 9/16 RC1 staging copy (10,162 files), June-July archived outputs, three superseded backups. Log: _archive/2026-09-26-cleanup/DELETED_2026-09-26.txt. Kept until Monday's runs confirm: 3 archived scripts, files.zip, MOVE_MANIFEST.csv, RESTORE.py.

## Reset plan tools (added 2026-09-26)

Source: the "GW Trading Reset Plan" doc. Rules live in ONE place: `gw_pipeline\gw_trade_rules.py`.

| Tool | How you use it | Writes |
|---|---|---|
| `gw_trade.bat check ...` | Before every ticket. PASS, WARN or BLOCK against rules 1, 5 to 9 | nothing |
| `gw_trade.bat open ...` | At entry. Snapshots the GW read. BLOCK refuses unless `--override "why"` | `03_Journal\trades\trade_log.csv` |
| `gw_trade.bat close <id> <price> --reason ...` | At exit | `trade_log.csv` |
| `gw_trade.bat list` | Open positions, day count, DTE left | nothing |
| GW Position Monitor (3:30 PM weekdays) | Emails only when an open trade hits time exit, take profit, thesis break, Gate 0 flip or 14 DTE | log file |
| GW Scorecard (Fri 4:30 PM) | Compliance, win rate, payoff, expectancy vs targets; E*TRADE check | email |
| `gw_etrade_import.py` | Monthly: save the export in `03_Journal\trades\etrade_exports\`, run it | `etrade_trades.csv` |
| 1:23 / 1:45 email | New advisory RULE CHECK block under the pull queue. Disable with `GW_RULE_CHECK=0` | n/a |

Setup once: right-click `gw_reset_tasks_setup.bat` > Run as administrator (adds the two tasks, retires the parallel ones).

Retired 2026-09-26: the entry-timing parallel email (never scheduled; setup file archived). `gw_entry_timing.py`, `gw_backfill.py`, `gw_rule_test.py`, `gw_compare_outcomes.py`, `fetch_intraday_history.py` stay as unscheduled research tools.

Known: `test_gw_alert_output.py` test_145_duplicate_is_not_sent fails. It predates the reset: the 1:45 email was changed to always send on 2026-09-18 and the test was never updated.

## Folder layout (cleaned 2026-09-26)

| Folder | Holds | Touch rule |
|---|---|---|
| Root | `gw_1323_alert.py`, `gw_screener.py`, all `.bat` launchers, `AGENTS.md` | Live. Scheduled jobs call these by path. Do not move |
| `gw_pipeline\` | Engine, lists, CSV outputs, cache, logs, `entry_timing\` | Live. Do not move or rename anything |
| `01_System\` | Operating map, rules, sources, master reference | Docs |
| `02_Reference\` | Skill copies, verdict/indicator/entry docs, ChatGPT validator prompt, hitlist template | Docs |
| `03_Journal\` | Trades, Timing Lab, Market Context Cards, Review Logs | Your records |
| `04_Education\` | Gary course PDFs, ES sessions, manuals, checklists | Reference |
| `05_AlchemCharts_Workspaces\` | `May 2026` workspace, Module 3 ES workspace | Open from here in AlchemCharts |
| `06_Research\` | Dated diagnostics, earnings reaction study, calibration template | Reference |
| `_backups\` | Dated backups made before edits | Keep |
| `_archive\2026-09-26-cleanup\` | Superseded staging release, unused scripts, pipeline outputs older than 30 days | Delete after Monday runs confirm clean. `RESTORE.py` undoes the move |

Correction: `gw_screener.py` IS used. `gw_pipeline\gw_run.py` calls it during the 6:00 PM Evening Stage.

## Parallel test: Entry-Timing scan (added 2026-09-26)

Runs next to the live system. Separate email, separate files, never writes the Sheet.

| Item | Detail |
|---|---|
| Question it answers | Best price to enter a name the elephant already agrees with |
| Gate | 8-Day + Weekly 3/4+ only. Monthly, 3-Day, Daily, 233 are context |
| Tags | TRIGGER (Daily %K turned back from the opposite extreme), STALK (pullback mature, not turned), EARLY, HOLD, SPENT |
| Watch zones | Nearest Daily SMA (13 to 233). "At zone" = within 1% or tagged today |
| Script | `gw_pipeline\gw_entry_timing.py` |
| Scorecard | `gw_pipeline\gw_compare_outcomes.py` (5/10-day move, MFE, MAE per category, both systems) |
| Output | `gw_pipeline\entry_timing\` (daily CSV, running log, outcomes CSV) |
| Schedule | Run `gw_entry_timing_setup.bat` as admin once: 1:50 PM weekdays scan, Friday 4:30 PM scorecard |
| Tuning | `GW_ET_NEAR_PCT` (default 1.0), `GW_ET_STALK_PCT` (5.0), `GW_ET_LADDER` (13,21,34,55,89,144,233) |
| Long backfill | Double-click `run_backfill.bat` (5 years, resumable, 1 to 3 hrs). History saved in `entry_timing\history\`, per-ticker results in `entry_timing\backfill\`, scorecard in `entry_timing\backfill_results.txt` |
| Review date | 2026-11-06, about 30 trading days of live side-by-side |

Open item: `gw_sli_scanner.py` builds 8-Day bars from 8 calendar days. The indicator reference says 8 trading days anchored 2026-07-27. Not changed. Verify against an AlchemCharts 8-Day data box.

## 2026-09-28: market = $COMPQ + S&P 500, tested scoring everywhere

**Market filter changed (gw_turns.market_stage).**
- Was: QQQ alone. Now: $COMPQ (^IXIC) AND S&P 500 (^GSPC). Both must be GOOD.
- GOOD for one index = 3-Day 4/4 your way, and its Weekly + 8-Day NOT both 3/4+ your way.
- Test (974 stocks, 2019-2026, calls, 20 days): no filter 55.6% / +1.59%; QQQ 63.2% / +3.80%; $COMPQ + S&P 64.5% / +4.32% (59 separate dates). Dow alone 54.7%, so it is not used. Puts: no filter helps.
- Detail: gw_pipeline/entry_timing/market_variants.txt (script gw_market_variants_test.py).
- Override: set GW_MARKET_INDEXES (for example "QQQ") to go back.
- Cost: 2 FMP daily calls per run.

**Scoring matches the backtest.**
- Turn stages and the market read now use the tested four-indicator score on every bar: StochRSI counts when K > D, even with %K above 80 or below 20.
- Before, the latest bar used the engine score, where a pinned StochRSI did not count. That rule was never tested.
- The TRIAGE block and permission columns still show the engine (AlchemCharts-style) score. `engine_d3` in the turn read shows it for reference.

**Rule 5 (SPENT) fixed.** The email's half-size list now uses Daily %K (80+ calls, 20 or less puts). It had used the 233 spent flag, which also caught the other side.

**Data.** Index daily history lives in gw_pipeline/entry_timing/market/ (COMPQ, SPX, INDU). The Sunday discovery job refreshes it. The focus list now uses the $COMPQ + S&P filter.

**Always-include.** QQQ and SPY were added to discovery_always.txt.

**Update 2026-09-28 10:40: market = QQQ, $COMPQ AND S&P 500 (all three GOOD), per the GW material.**
- Test: all three 64.4% / +4.32% (58 separate dates), same as $COMPQ + S&P. Default GW_MARKET_INDEXES = "QQQ,^IXIC,^GSPC".
- Focus list rebuilt with all three. Calls names unchanged; puts names changed (puts still show no edge).

## 2026-09-28: hold and exit tests (gw_hold_test.py, gw_exit_test.py)

Results: gw_pipeline/entry_timing/hold_test.txt and exit_test.txt. About 1,000 stocks, 2019-2026, 3-Day onset entries.
- Hold: calls keep gaining out to 60 days (+1.6% at 20, +4.0% at 60; with market GOOD +4.6% / +6.4%). The 3-Day stays 3/4+ your way a median 14 days (20 with market GOOD).
- The Daily agreeing adds nothing (it agrees on 92% of turns). Waiting for the Weekly or Monthly to confirm lowered returns.
- Exits (calls, early + market GOOD, 5,819 signals, 64 dates): fixed 20 days +4.61% (65% win); 3-Day handshake against +3.68% (18 days); any Daily-based exit (handshake flip, %K exhausted, band touch) exits in 2-3 days and keeps only +0.3% to +0.7%.
- Conclusion: for 3-Day-turn entries, manage the exit on the 3-Day, not the Daily or 233. Daily exits are approximations of the lesson criteria (single triggers, not the full count of components), so treat this as a push to require multiple hard items before exiting early.
- Puts lost under every exit rule tested.


## 2026-10-05 change log (backups: gw_pipeline/backups/2026-10-05-daily-state-fix/)
- gw_turns.py: READY tiers A+/A/B on $INDU/$COMPQ/$SP500 + home index (tier_of, ready_check, home_index); market default ^DJI,^IXIC,^GSPC with DIA/QQQ/SPY fallback; turn age counts real trading days; entry window counted from day 0 = first day after the 3-Day onset bar closes; ONSET TODAY intraday read; Daily state labels (context only).
- gw_1323_alert.py: READY / ON DECK / PUT CANDIDATES / SCOUT sections; subject and SMS lead with READY; old chain list relabeled reference only; trade plans for READY only.
- gw_fmp_data.py: 10-minute in-process memo on 5-min data (no extra FMP calls).
- New tests and research scripts: gw_market_home_test.py, gw_edge_search.py, gw_tier_test.py; results in entry_timing/*.txt.
- test_gw_alert_output.py: 1:45 always-send test corrected; tier tests added (15/15 pass).

## 2026-10-07: email streamlined (gw_1323_alert.py)
- Human section rewritten, answer first: BOTTOM LINE, DATA PROBLEM lines (only when something is wrong), next 3-Day bar close date.
- MARKET: one line per index. Each chart shows how many of the 4 indicators point UP or DOWN, plus a verdict (GOOD / LATE / 1 away early / 1 away late if it turns / not turned).
- READY CALLS and READY PUTS (P1) are one line each when empty; tier stats show only for tiers present.
- SCOUT replaced by WATCH NEXT (no onset yet, or onset inside its window) and PAST THE WINDOW (tickers only). Moved names counted, not listed.
- Tier key and attachments moved to the footer. Hard divider before the machine blocks.
- Machine blocks unchanged: TRIAGE, READY_HEADER/READY_END, GW-EMAIL-SCHEMA v1, DATA HEALTH. Subjects unchanged.
- Backup: gw_pipeline/backups/2026-10-07-email-streamline/. Tests 13/13 pass.

## GW SLI Watch dashboard (2026-10-12, approved by Oliver)
Running list of names approaching a 3-Day onset, with the conditions left to fire and when each resolves.

| Piece | Where | Detail |
|---|---|---|
| Feed | `gw_pipeline\gw_dashboard_feed.py` (new, read-only on all other files) | Calls `gw_turns.turn_read` / `market_stage`, same universe as the 1:23 alert (options list + tickers.txt + hit list) |
| Output | `gw_pipeline\dashboard\gw_dashboard_<date>.json`, `gw_dashboard_latest.json`, `history.json` | ON DECK (forming 3-Day 4/4, last closed < 4/4) and BUILDING (closed 3/4, forming 3/4). LATE names excluded |
| Windows task | GW Dashboard Feed, weekdays 6:10 PM, `register_dashboard_task.bat` (run as admin once) | Log `gw_pipeline\logs\task_dashboard.log` |
| Claude task | GW Dashboard Publish, weekdays 6:30 PM, needs this PC | Reads `gw_dashboard_latest.json`, refreshes the GW SLI Watch dashboard |

Rules used: SPENT = pipeline line (Daily %K 80+ calls / 20- puts). Puts tiers MIRROR the call tiers (Oliver 2026-10-12, untested for puts); the 1:23 email still shows PUT CANDIDATE (P1) until changed. Daily reset ETA is a rough estimate, low confidence. The 233 is still read in AlchemCharts.
Verification 2026-10-12: dry run on a copy of the 1:45 cache, 232 scanned, ON DECK set identical to `gw_turn_digest_2026-10-12_confirm.json` (7 names), 0 field mismatches on d3, forming 3-Day, Weekly, 8-Day, Daily %K, Daily state; all 6 market reads match. Dry-run output kept as `dashboard\dryrun_gw_dashboard_2026-10-09.json`.
Rollback: delete the GW Dashboard Feed task, the Claude publish task, `gw_dashboard_feed.py`, `register_dashboard_task.bat` and the `dashboard` folder. Nothing else changed. Map backup: `_backups\2026-10-12-dashboard\`.

## GW SLI Watch discovery pool (2026-10-13, approved by Oliver)
- New file: gw_pipeline/gw_dashboard_discovery.py. Called by gw_dashboard_feed.py. Backup of the feed before the change: gw_pipeline/backups/gw_dashboard_feed_2026-10-13-before-discovery.py.
- What it does: adds a high-volatility pool to the dashboard feed. FMP stock screener, NASDAQ + NYSE, no ETFs or funds, market cap >= $1B, price >= $10, volume >= 1M, beta >= 1.5 (FMP has no option IV, so beta and volume are the proxy). Ranked by dollar volume, top 150, names already in the scan list removed.
- Same engine, same stage rules, same tiers. Rows carry source = "My list" or "Discovery". The dashboard has a Source column and filter.
- Failure rule: if the screen fails, the feed runs on the scan list only. A bad Discovery ticker is skipped. A scan-list failure still stops the run.
- Switch off: `python gw_dashboard_feed.py --no-discovery`, or set GW_DISC_MAX=0. Tune with env GW_DISC_BETA, GW_DISC_MCAP, GW_DISC_VOL, GW_DISC_MAX.
- Weekly task is unchanged: gw_weekly_universe.py still rebuilds tickers.txt every Sunday (cap >= $5B, volume >= 500K, best 200 setups). Discovery adds the smaller, higher-beta names it filters out.
- Status: not yet run on the PC. First test is RUN_DASHBOARD_NOW.bat.

## 2026-10-23: RS Leader test, wide scan, Missed Movers (approved by Oliver: "proceed with 1-3")
Evidence: 03_Journal/Review_Logs/2026-10-23-opportunity-test (v2 summary). Backup: _backups/2026-10-23-rs-wide-movers/.

| Change | Where | Switch |
|---|---|---|
| RS Leader paper lane: calls, Weekly or Nothing turned, rs_rank >= 80 (63d vs QQQ, ranked across the whole scan), 0 of 3 majors GOOD. Fired names show as stage RS TEST; ON DECK/BUILDING rows carry rs_leader. Not in any email, no READY, no plan | gw_dashboard_feed.py | GW_RS_LEADER_MIN (80) |
| rs_rank on the dashboard is now ranked across tonight's full scan (was the 1:23 alert universe file) | gw_dashboard_feed.py | none |
| Wide scan: every name the Sunday job keeps current in entry_timing/history (about 1,090, the backtest universe), source "Wide scan". Dashboard only, not handed to the 1:24/1:45 scans. Rotates daily. Stops at 6:22 PM so the publish sees tonight's file | gw_dashboard_feed.py | --no-wide, GW_WIDE=0, GW_WIDE_MAX (900), GW_WIDE_DEADLINE (18:22, or off) |
| Outcome tracker: RS TEST rows ingested; new field lane (Core tier / RS Leader (test) / No tier) and a Lane row on the scorecard | gw_outcome_tracker.py | none |
| Missed Movers: FMP gainers/losers/most active, filtered (NYSE/Nasdaq, $10+, cap $2B+, vol 1M+, move 3%+, no ETFs), classed CAUGHT / WRONG SIDE / SCANNED / NOT SCANNED vs the prior night's list, earnings gaps flagged and left out of the capture rate. Writes dashboard/missed_movers_latest.json, missed_movers_<date>.json, missed_movers_history.json. About 5 FMP calls plus up to 25 turn reads | gw_missed_movers.py (new), called last by the feed | --no-movers, GW_MOVERS=0 |
| Dashboard page: RS Leader tile and column, RS rank column, Wide scan filter, Missed Movers card, Lane column on Outcomes | GW SLI Watch artifact | n/a |

FMP budget: about +700 daily calls on the first night (then cached per day). Daily total stays under the 3,000 budget on a normal day.
Verification 2026-10-23 (offline copy of the pipeline and today's cache): 17 shared rows vs the real 10/22 snapshot, 0 field mismatches, market identical; RS TEST path tested with a simulated 0-of-3 market (11 RS TEST, 4 RS Leader on deck); outcome tracker lane tagging tested on a copy of the store; movers classification tested with a fixture (DDOG caught, RHI/LKQ earnings gaps).
Publish task updated 2026-10-23 (Oliver approved): new prompt publishes movers + movers_history and the lane field; runs weekdays 6:46 PM ET. Text: 03_Journal/Review_Logs/2026-10-23-opportunity-test/2026-10-23-publish-task-update.md.
Rollback: copy the two files from _backups/2026-10-23-rs-wide-movers/ back into gw_pipeline and delete gw_missed_movers.py.

## 2026-11-10: window dates, honest grading fields, test status (approved by Oliver: "proceed")
Evidence and scripts: `Claude outputs/2026-11-10-tests/`. Test status table: top of `01_System/CURRENT-SOURCES.md`.

| Change | Where | Backup |
|---|---|---|
| Fired names (IN WINDOW, RS TEST, HELD) now carry their own onset_close, day0, window_b_end, window_a_end, from onset_age. Before, every row got the forming 3-Day bar's dates. New helpers sessions_before, fired_window | gw_dashboard_feed.py | _backups/2026-11-10-window-dates/ |
| Additive grading fields. Per signal: entry_next, r5n, r10n, r20n (graded from the NEXT session's close). Per scorecard bucket and summary: graded/hit_rate/avg _10d_next and _20d_next, days_10d, day_hit_rate_10d, day_avg_10d (and 20d), each signal date counted once. Closed signals are backfilled, at most GW_NEXT_BACKFILL (150) per run. No existing field changed | gw_outcome_tracker.py | _backups/2026-11-10-next-session-grading/ |
| Test status section added | 01_System/CURRENT-SOURCES.md | _backups/2026-11-10-holdout-verdict-docs/ |

Verification 2026-11-10: feed dry run on 12 names without writing, then the 6:10 PM run (455 rows, exit 0): every fired row has day0 on or before the run date. Tracker dry run on scratch copies of the store: 995 signals, 0 pre-existing signal fields changed, 0 pre-existing scorecard fields changed, 49 buckets before and after.
Not done: the GW SLI Watch page does not show the new fields yet. The publish task was not changed.
Rollback: copy the backed-up file over the live one. The new fields are ignored by anything that does not read them.

## 2026-11-10 (evening): Best-tested setup card on the dashboard (Oliver: "fix what you need")
- GW SLI Watch page: new page file `gw-best.js` and one script tag in index.html (store version 105 to 107). Card sits at the top of the Simple tab.
- Rule shown (from the 11/06 3-Day + Daily report): calls only, 3-Day fired within 2 sessions or on deck, Weekly + 8-Day not both 3/4+, Daily 4/4 with %K under 80. Labeled paper only, with the out-of-sample result stated on the card.
- Reads the existing Running list data. No feed, publish-task or rule change.
- Backup and rollback: `_backups/2026-11-10-best-setups-card/`.
- Not verified in a browser at the time of the change.

## 2026-11-11: E*TRADE sign-in workarounds and dashboard notice (approved by Oliver)
Problem: the option pulls need a same-day E*TRADE sign-in. Missed mornings (11/06, 11/09, 11/10) left the option data and paper option log frozen at 11/05.

| Change | Where |
|---|---|
| Sign-in window re-opens at 10:00 AM, 12:30 PM and 3:00 PM on weekdays if not signed in (it exits at once if you are). Window closes itself after 2h20m so the next one can open | Task "GW ETrade Sign-In"; `setup_etrade_tasks.ps1` v5 keeps this on a re-run |
| Catch-up: a sign-in after 1:33 PM, when today's option file is missing, runs the option pull right away | `RUN_ETRADE_SIGNIN.bat` v2 |
| One reminder email a day when a pull finds no sign-in (scanner email settings; marker `cache\etrade_reminder_<date>.txt`) | `gw_etrade_options.py` (`_remind_signin`) |
| "Option data is old" notice under the Data check strip, with the last pull date | GW SLI Watch page file `gw-stale.js` |

Backup and rollback: `_backups/2026-11-11-etrade-signin/` (three files plus the task XML). Dashboard files: `_backups/2026-11-10-best-setups-card/`.
Verification 2026-11-11: scripts compile; reminder tested with the email call stubbed (1 email for 2 failed pulls in a day); catch-up condition evaluated; `--dry` pull lists 108 names. Not yet seen live: a real missed-sign-in day, a real catch-up pull, a real reminder email.

## 2026-11-19: GW Desk tab on the GW SLI Watch page (approved by Oliver: items 1, 3, 4, 6 and "a refreshed view such as an operating system")
| Change | Where |
|---|---|
| New default tab "Desk": status bar (as of, scanned, next 3-Day close, S&P 20-session move, market gate), index tape with 60-day sparklines and calls/puts gate lights, "Trade today?" panel (readiness rows meeting all 6 gates, plus names one market point away; My list + Discovery marked), market gate matrix, calls vs puts by S&P regime (next-session entry at 10 sessions), week by week, exit rules compared on the same signals (hold, day 5, stop -8%, +10%/-8%, half at +5%, trail), scorecard with signal-date counts and a Thin/Building/Usable sample tag | page files `gw-os.js`, `gw-os.css`; index.html: Desk button, `tab-desk`, default tab desk, two tags after gw-exits.js |
| Reads existing datasets only (run, market, readiness, outcomes, exit_paths, scorecard, idx_sp/nq/dj). No feed, publish task or rule change. Pool selector (All / Core without test lanes / My list + Discovery) is a page filter, not a rule | n/a |
Backup and rollback: store copy `files/index-backup-2026-11-19-v113.html`, local copies in `_backups/2026-11-19-desk/`. To roll back, restore index.html from the backup; the two new files are ignored once their tags are gone.
Research the same day (no rule change): `Claude outputs/2026-11-19-spent-and-market-tests/RESULTS.md`. The `_stage` subfolder there holds a transfer archive and can be deleted.
- 2026-11-19 (second pass, same approval thread): Desk gets "Major indexes" cards (Up/Down SLI on Weekly, 8-Day, 3-Day closed and forming, vs 20/50-day, 3-Day StochRSI, lean and late, the closes that turn each index GOOD; replaces the small tape), "Reversal lane in plain words" (the 3 checks, results with signal-date counts, tonight's names as one sentence each), and "Paper options: real quotes" (shadow log, stock move vs option result). New page file `gw-os2.js`, CSS appended to `gw-os.css`, one script tag. Store backup of the prior page: `files/index-backup-2026-11-19-v113.html`.
- 2026-11-19 (third pass): Desk panel "SLI fired, market says no": every readiness name whose 3-Day SLI has fired (or fires at the next close) with every gate met except the market, what the market needs and how many 3-Day points away. Scope buttons: My list + Discovery / all but wide scan / everything. New page file `gw-os3.js`, one script tag.
