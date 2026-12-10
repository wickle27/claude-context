# GW Module 2 re-scoped backtest: preregistration

Written Fri 2026-12-04, 3:36 PM ET, before any Module 2 outcome number was computed or read.
Scope: stock direction only. No option prices. Everything here is a lead, not a trade signal. No AI places trades.
This file is new. The frozen baseline (`00-PREREG.md`, `RESULTS.md`, `code/`) and forward test A (`/workspace/gw-forward/`) are not changed.
The locked evening scanner (`/workspace/gw-shortlist/code/scan.py`, sha256 in `gw-shortlist/LOCKED-SHA256.txt` L6) is not touched.

## 0. What is already known before this test (disclosed)
- The frozen 3-year baseline results are known: V1 Gary calls 5-session edge -0.57% DROP, puts +0.32% WATCH; V2 (V1 + market 233) calls -0.46%, puts +0.12%, both DROP (`RESULTS.md` L23 to L28).
- This test reuses the frozen engine output `data/work/full.pkl` (one row per fresh 233 SLI bar, with outcomes and the same-day baseline). The Module 2 subset of those rows (Daily SLI added, V1 band and %K gates removed) has not been computed or looked at.
- The only new feature is Daily SLI, computed from the frozen daily cache with the frozen V1 indicator code (`code/ind.py` `sli()`), imported read only.

## 1. Pass bar (copied from the frozen V1 bar, `00-PREREG.md` L93 to L99; no newer locked bar was found)
Each variant, calls and puts separately, on the deciding window.

| Result | Rule |
|---|---|
| TOO FEW | Under 40 leads or under 15 distinct dates |
| PASS | 40+ leads, 15+ dates, date-weighted edge of +0.7% or more vs a random same-day stock, AND 55%+ of dates with positive mean edge |
| DROP | Date-weighted edge below +0.3% (with 40+ leads and 15+ dates) |
| WATCH | Anything else with enough leads (edge from +0.3% to under +0.7%, or edge +0.7%+ with under 55% of dates positive) |

- Edge = signed move minus the same-date, same-slot mean move of every universe stock (the V1 UNCOND baseline, `00-PREREG.md` L90). Signed so positive = the predicted way.
- Each date counts once: average the edge within a date first, then across dates (`00-PREREG.md` L91).

## 2. Deciding window
- Oliver asked for a "5-15 trading day swing hold window". A single deciding window is needed for one verdict.
- **Deciding window = 5 sessions** (close 5 trading days after the entry day), to stay comparable to the frozen 5-day baseline.
- **10 and 15 sessions are secondary.** They are reported with the same bar applied, but they do not decide PASS or DROP.
- This choice is fixed now and will not be changed after results are seen.

## 3. Module 2 entry, as coded (source: Module 2 Presentation Notes, `gary-manuals/Module 2 Presentation Notes.ocr.txt`)
Notes p.9 (OCR L185 to L201): "SLI on the markets 233-chart. SLI on the stocks 233-chart (aware of /in context with the daily ...) Three (3) or more items of hard support on the next 2-bigger charts combined (daily and 3-day)". p.23 (OCR L540 to L544) repeats the same three items.

| Item | Coded as | Source of the code rule |
|---|---|---|
| Stock 233 SLI | Fresh SLI 3/4+ the trade's way on a closed 233 bar (A 13:23 or B 16:00). Entry = that bar's close | V1 (a), `00-PREREG.md` L46 to L55, L65 |
| Daily SLI | Fresh SLI 3/4+ the trade's way on the last closed Daily bar as of the 233 bar (A bar: prior session's Daily; B bar: same session's Daily), same handshake rule as the 233 | New for this test. Rule from `00-PREREG.md` L46 to L55 and L78. Oliver's request names "233+Daily SLI". Note: p.9 says "aware of / in context with the daily"; it does not use the word SLI for the Daily. Requiring a Daily SLI is therefore at least as strict as p.9 |
| 3+ hard support, Daily + 3-Day combined | V1 (b), M1 p.43 items | `00-PREREG.md` L65, L70 to L76 |
| Market 233 SLI | At least one of ^DJI, ^IXIC, ^GSPC with a fresh 233 SLI the trade's way on the same bar or one of the 2 bars before | V2 definition, `00-PREREG.md` L67. Data has it, so it is included |
| Short list (movers top third) | Top third of the universe by 15-session mean absolute daily dollar move, and $2.00+ | V1 (e), `00-PREREG.md` L27 (M2 Notes p.12 to 13). This is a coded proxy for Gary's autowave ranking, carried from the frozen prereg |
| Dropped from V1 | (c) Daily lower band body touch in last 3 Daily candles, (d) Daily %K below 80 | Not in M2 Notes p.9. `gw-calls/V2-GARY-SPEC.md` L111 marks (d) "NO GARY SOURCE" |
| Dedupe | At most one lead per ticker per direction per 5 sessions | V1, `00-PREREG.md` L65 |

### Not coded (stated now)
- **Weekly candle call** (red, white, doji, IDK; Notes p.31 to 32, OCR L750 to L769): an Oliver chart read. No coded proxy is used. It is recorded as an Oliver-read filter that is **not applied**. Every result below is before this filter.
- **Autowave** (Notes p.12, OCR L271): not coded (`gw-calls/V2-GARY-SPEC.md` L246, O11). The movers proxy above stands in for the short list ranking only.
- **Sub-index path** (Notes p.9 to 11): no sub-index research file exists. Not coded.
- **"Obvious" / "butt ugly obvious"** (Notes p.25): not coded.
- **Exit rules** (7-hour rule, 3-candle rule, hard vs soft exit components, elephant direction): this test grades fixed holds only (5, 10, 15 sessions). The frozen baseline already graded Gary's exits for V1 (`RESULTS.md` L39). Exits are not re-graded here.
- **Elephant direction** (Notes p.27 to 28): an exit-side rule in the Notes, not an entry gate. Reported as an exploratory split only (Weekly state score 3+ the trade's way vs not).

## 4. Universe
- **Primary (deciding): the frozen V1 universe**, 383 of 384 tickers of `data/gw_scan_2026-11-24_123pm.csv` (`RESULTS.md` L5). Survivorship bias as stated in `00-PREREG.md` L26.
- **Tighter list of names Oliver actually watches: not found.** I searched `/workspace` for a documented watchlist. `gw-shortlist/universe.txt` L1 to L4 is the same 384-name build scan list and says "NO GARY SOURCE". No file names a tighter list as names Oliver watches.
- **Secondary, labeled unconfirmed:** the 43 tickers with `source` = `core` (25) or `hitlist` (18) in the same scan file (`00-PREREG.md` L25). These are a documented subset of the build scan, but no file says they are the names Oliver watches. Reported, not deciding.

## 5. Variants (calls and puts separately)
| Name | Rule | Role |
|---|---|---|
| **M2** | Stock 233 SLI + Daily SLI + 3+ hard support + market 233 SLI + movers top third, primary universe | **Deciding** |
| M2-nomkt | M2 without market 233 SLI | Secondary |
| M2-noDSLI | M2 without Daily SLI (= V2 without V1 band and %K gates) | Secondary |
| M2-core | M2 on the 43 core + hitlist names | Secondary (tighter universe, unconfirmed) |
| M2-core-nomkt | M2-nomkt on the 43 core + hitlist names | Secondary |

## 6. Period and data
- Leads 2023-11-01 to 2026-11-03, same as the frozen full run (`00-PREREG.md` L119). Data: frozen caches under `data/daily/` and `data/m5/`, read only.
- Comparison: the frozen 5-session baseline numbers in `RESULTS.md` L17 to L28 (V1 and V2 rows). Numbers are quoted, not recomputed.

## 7. Calendar (Module 1), context only
Source: `/workspace/gw-calls/MODULE1-CALENDAR.md` (verbatim M1 v_10 extract). L13: "Context only. Not a rule." The calendar does not block entry in any cited text, so it is **not a gate**. Reported as exploratory splits of the M2 variants:
- Fall / Winter zone, Oct 1 to Jan 1 (M1 p.17, calendar file L93);
- December profit-taking window, Dec 1 to Dec 8 (M1 p.10, calendar file L73);
- SUPER 6: last 3 trading days of a month plus first 3 trading days of the next (M1 p.21, calendar file L77). Gary says "days"; trading days are our reading (calendar file L106);
- Year ending in 6: entry dates in 2026 (M1 p.12, calendar file L25). Only Jan to Nov 2026 is in the window; no December of a year ending in 6 has outcome data.
All splits are exploratory and cannot change a verdict.

## 8. Evening short list (green / yellow / red), fixed now
For the latest closed session with data, on its 16:00 233 bar and same-day Daily, for each ticker and direction:
- **Not on short list:** outside the movers top third / $2+ (Notes p.12 to 13). Counted, not listed.
- **Green:** every coded entry item passes (stock 233 SLI, Daily SLI, 3+ hard support, market 233 SLI) AND the Oliver reads (weekly candle call, autowave) are confirmed. Oliver reads are unknown to me, so **no row can be Green** in this file.
- **Yellow (a):** every coded item passes; Oliver reads pending.
- **Yellow (b):** stock 233 SLI passes and exactly one of Daily SLI, 3+ hard support, market 233 SLI fails. Known issue: the dashboard draft's Yellow rule (b) was too wide (82 near-misses on Dec 3, per the brief). This version requires the stock 233 SLI, which should narrow it; counts are reported.
- **Red:** on the short list but fails the core entry: no stock 233 SLI, or 2+ coded items fail.
- 8-Day + Weekly alignment is shown as a consideration, not a blocker (dashboard colors, Oliver Dec 4 2:07 PM ET, per the brief). The locked scanner still uses 8-Day AND Weekly as a hard gate; that is not changed.
- Data for the list: 5-minute bars after 2026-11-24 are fetched new from FMP into this test's own folder. The key is read in code only.

## 9. Rules for after the results
- No parameter is tuned after results are read. Any later variant is labeled exploratory.
- This file is not edited after results are computed.
