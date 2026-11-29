# GW Trading Current Sources

Updated 2026-10-05 (2026-09-27 base). Test status refreshed 2026-11-24 (Grok review PR, proposed). The entry point for any AI or human reviewing the GW system.
Where an older document conflicts with the sources below, this order controls.

## READ FIRST: test status as of 2026-11-24

The rules below are the current rules, but their evidence has changed. Read these before proposing a rule, a test or a dashboard change. Added 2026-11-10 (Oliver: "proceed"); backup in `_backups/2026-11-10-holdout-verdict-docs/`.

| Date | Report (in `03_Journal/Review_Logs`) | Result |
|---|---|---|
| 2026-10-30 | `2026-10-30-put-tier-test/RESULTS.md` | No put rule passes (market tiers, early puts, REV pattern). P1 is -1.87% per signal day. Puts stay watch-only. |
| 2026-11-06 | `2026-11-06-gap-tests/2026-11-06-gap-test-report.md` | Call tiers A+/A/B FAILED the 2010-2018 holdout: edge +0.1% to +0.4% per signal day, not distinguishable from zero. Single-stock calls lost under every exit and contract. Recommendation: no live trades on these rules, freeze the rules, paper book continues as a forward test. |
| 2026-11-06 | `2026-11-06-gap-tests/2026-11-06-3day-daily-report.md` | Waiting for the Daily to turn removes the edge. Spent Daily and 3/4 Daily = skip (not half size). |
| 2026-11-10 | `Claude outputs/2026-11-10-tests/` | Repeat tests agree. New: the 2019-2026 universe is today's survivors (about +0.4 pt per 20 days vs the S&P); about 40% of the tier return is the S&P's own move on those days; tiers rest on about 24 separate market turns since 2019 (9 since 2024). |
| 2026-11-11 | `2026-11-11-earnings-blackout/RESULTS.md` | Earnings blackout: DROP (made modeled calls about 3 points worse in both periods). Rule-card calls lose at every cost level from 3% to 20%. The 11/06 "+4% out of sample" came from names without earnings history; on established names the rule card's stock edge is +0.2% and calls lose about 6%. |
| 2026-11-19 | `Claude outputs/2026-11-19-spent-and-market-tests/RESULTS.md` | Exploratory, no pass bar. SPENT is not a better entry over history; the live "SPENT wins" result is puts in one falling tape. The market gate decides how often you trade, not whether the trade works. |
| 2026-11-23 | `Claude outputs/2026-11-20-233-backtest/RESULTS.md` | 233 SETTLED tag dropped. 233 already running your way: 67% vs 40% at 10 sessions, 22 signal dates. Not a rule. |
| 2026-11-23 | `Claude outputs/2026-11-23-news-run-test/RESULTS.md` | News runs: no edge riding from the close. Kept as paper lane Trade D only. |

- The tier win rates quoted below (67% / 61% / 63%) are in-sample, per signal. Do not quote them as the expected result.
- Any new idea needs a pass bar written first and a run on 2010-2018 (`Claude outputs/2026-11-06-gap-tests/run_holdout.py`).
- Not in this repo: authority source 1 (GW Edge Cheat Sheet, Google Doc v3), `Claude outputs/2026-11-10-tests/`, `gw_pipeline`. Reviewers working from the repo cannot check them.
- Gate C (the Nov 13 "decide" gate on the Friday scorecard) is Oliver's decision and is open as of 2026-11-10.

## Authority order

| # | Source | Authority for |
|---|---|---|
| 1 | GW Edge Cheat Sheet (Claude doc) and Google Doc "GW System: What We Learned (v3)" | Current trading rules, tested 2026-09-26/27: market stage, 3-Day turn, spent = half size, Gate 0 = caution, focus list |
| 2 | `01_System/GW_OPERATING_MAP.md` | What runs when, every script, every switch, change history |
| 3 | `gw-indicator-engine` skill (copy in `02_Reference`) | Indicator math and bar construction. Verified to the cent: MA = simple average (MA3 shifted 3), BU/BL = MA21 +/- 2 std of 21 bars, 8-Day = 8 trading days anchored 2026-07-27 |
| 4 | `gw-directional-validator`, `gw-daily-hitlist-monitor`, `gw-movement-forecaster` skills (copies in `02_Reference`) | Chart-reading procedure and verdict wording. Where they treat Gate 0 as a hard stop or 8-Day + Weekly 4/4 as the entry signal, source 1 controls |
| 5 | `01_System/es_rules_reference.md` and `04_Education` | Gary's own words and materials. Never edited |
| 6 | `01_System/2026-09-07-gw-system-master-reference-v2.md` | Gary's system as taught. Read with the 2026-09-27 note at its top |
| 7 | `01_System/GW_DUAL_MODEL_COMPARISON_STANDARD.md`, `gw_dual_model_output.schema.json`, `CHATGPT_PROJECT_INSTRUCTIONS_RECONCILED.md` | Only if running side-by-side Claude and ChatGPT reviews (not used as of 2026-09-27) |

## Rules that changed on 2026-09-26/27 (tested, see the cheat sheet)

- Entry is the 3-Day turn, not 8-Day + Weekly 4/4. The Weekly gives direction; the 8-Day gives timing and should not be aligned yet.
- The market gets the same read: QQQ 3-Day 4/4 your way, Weekly + 8-Day not both aligned.
- Gate 0 on the 233 is a caution, not a stop. A Gate 0 PUTS read warns puts buyers about bounce risk.
- Spent (Daily %K pinned) = half size. **Superseded 2026-11-06: spent = skip (see test status).**
- Options: 45 to 60 DTE, $1,000 max premium, 2 open max, 50% stop, day-5 review, time exit by trading day 20. (2026-10-28, Oliver approved: matches the 2026-10-13 rulebook in gw_trade_rules.py; was 21 to 45 DTE with a day-5 exit. Backup in _backups/2026-10-28-dte-rule/.)

## Rules that changed on 2026-10-05 (tested, see gw_pipeline/entry_timing/tier_test.txt)

- Gate 2 is the 3-Day CATALYST: a 3-Day onset before the Weekly + 8-Day are both 3/4+. Weekly + 8-Day both aligned = LATE (calls +1.05% vs +4.59%). Never require Weekly + 8-Day to enter.
- Market = $INDU, $COMPQ, $SP500 (the three majors, replaces QQQ) plus the stock's HOME index (Dow 30 = $INDU, Nasdaq-listed = $COMPQ, else $SP500). Map: gw_pipeline/entry_timing/home_index.csv.
- READY tiers (calls): A+ 3 majors GOOD + stock Weekly 3/4+ against (67% win, +5.9%, days 0-5); A 3 majors GOOD (61%, +3.6%, days 0-5); B home GOOD + 2 of 3 majors (63%, +3.3%, days 0-3). Day 0 = first trading day after the 3-Day onset bar closes. **Win rates are in-sample. Tiers failed the 2010-2018 holdout (see test status).**
- Puts: no robust tier. PUT CANDIDATE (watch only): home 3-Day 3/4+ down, not GOOD, 1 of 3 majors GOOD, Daily not spent (59%, +4.7%, weak since 2023).
- Email: READY section, ON DECK (3-Day bar completing today on intraday price), PUT CANDIDATES, SCOUT list. Subject and SMS lead with READY. The old chain list (Weekly + 8-Day first) is reference only.
- Live tiers match the backtest on 510 historical signals (tier, stage, entry day).
- Project instructions file: GW_Project_Instructions_2026-10-05.md. Skills: gw-directional-validator v3.6, gw-daily-hitlist-monitor v3.3.

## Folder rules

- `01_System`: live rules and operating references only.
- `02_Reference`: skill reference copies (installed skills are the live versions).
- `03_Journal`: `trades` (E*TRADE imports, trade_log.csv), `plans` (daily trade plans), `Chart_Evidence` (saved AlchemCharts screenshots).
- `04_Education`: Gary's source material on the PC. In the repo it holds plain-language guides for Oliver (see `00-GW-INDEX.md` section 8). `05_AlchemCharts_Workspaces`: chart workspaces.
- `gw_pipeline`: ALL scripts and batch files (moved there 2026-09-27). Change only with a dated backup in `_backups` and a dry run.
- `_backups`: rollback copies only, never active logic.
