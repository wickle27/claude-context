---
name: "gw-indicator-engine"
description: "The solved AlchemCharts indicator parameters and bar-alignment rules for Oliver's GW trading system. Use whenever computing, reproducing, or reasoning about GW indicator values (Christmas Cross, SRSI, MACD, DM, watch zones) from price data, screening a ticker list for the GW hitlist, or running gw_scan.py. Consult before any GW indicator math — the parameters are all Fibonacci and none are textbook defaults."
---

# GW Indicator Engine — Solved AlchemCharts Parameters

Reverse-engineered 2026-08-02 from AlchemCharts screenshots. **All 16 oscillator values
reproduce within 0.5%. OHLC and moving averages exact to the cent.**

**Updated 2026-08-09:** sheet column count corrected from a stale A-R (18) claim to the
confirmed A-Q (17). See "Corrections to prior documentation." Screener defect section also
updated with a concrete spot-check.

**None of these are textbook defaults. Every one is Fibonacci. Never assume standard settings.**

---

## The parameters

| Component | Setting | NOT this |
|---|---|---|
| **MA ladder** | **SIMPLE** moving averages on bar closes | not EMA |
| **MA2** | SMA(2) | — |
| **MA3** | **SMA(3) displaced forward 3 bars** | not a plain N-period average |
| **StochRSI** | RSI(**13**) → Stoch(**21**) → %K = SMA(**3**) → %D = SMA(**5**) | not 14/14/3/3 |
| **MACD** | **8, 21, 5** | not 12/26/9 |
| **DMI / ADX** | Wilder, period **5**, true high/low | not 14 |

MA ladder values present: 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987.

**MA3's forward displacement is why it never solved as a period.** Best-fit N scattered
5 / 8 / 9 / 11 across tickers because the value being compared was 3 bars stale.

---

## Bar construction

Multi-day bars aggregate **trading days**, not calendar days, and are **globally aligned
across all tickers** — not per-symbol.

| Timeframe | Rule |
|---|---|
| Daily | as-is |
| Weekly | calendar week, Friday close |
| Monthly | calendar month |
| **3-Day** | every 3 trading days, anchored so a bar starts **2026-07-29** |
| **8-Day** | every 8 trading days, anchored so a bar starts **2026-07-27** |

Bar = first day's open, max high, min low, **last close** of the block.

Verified: anchoring on 2026-07-27 puts 2023-10-03 exactly on a block boundary, and all 8
OHLC fields on both bars matched to the cent.

The data box reports partial-bar progress, e.g. `W: Mon (5/8)` means 5 of 8 sessions elapsed.

---

## Watch zones are SMA values

Confirmed on 15 recorded levels across ALAB, MYRG, COST, GOOGL — **14 matched an SMA within
1%**, most inside 0.3%. Chance baseline for a 3-of-3 sweep is 4-8% per ticker.

- **Puts** want lids: SMAs **above** price
- **Calls** want floors: SMAs **below** price
- Take the nearest 3
- Zones go stale as price moves and different SMAs become relevant. Regenerate weekly.

Schema for the hitlist sheet: **bare comma-separated numbers only** — `378, 387, 403`.
No dollar signs, no labels, no ranges. Anything else breaks the daily scan parser.

---

## Scoring

Four indicators, equal weight. **3 of 4 or 4 of 4 survives. 2 of 4 never rounds up.**

| Indicator | Bullish when | Bearish when |
|---|---|---|
| **CC** | MA2 > MA3 (red above green) | MA3 > MA2 (green above red) |
| **SRSI** | %K > %D | %K < %D |
| **MACD** | histo positive | histo negative |
| **DM** | +DI > −DI | −DI > +DI |

**Green Christmas Cross = bearish = PUTS. Red Christmas Cross = bullish = CALLS.**

---

## Daily %K timing triage

| PUTS | CALLS | Tag |
|---|---|---|
| %K above 80, rolling under %D | %K below 20, crossing over %D | **READY** |
| %K 50-80 and rising | %K 20-50 and falling | **BUILDING** — where the lead time is |
| mid-range, no direction | same | HOLD |
| **%K below 10** | **%K above 90** | **SPENT — do not chase** |

**The rule that fixes arriving late:** %K should be moving *toward the extreme opposite* the
trade direction, not sitting *at the extreme in* it.

Position and cross are separate facts. Position says the name is loaded; the cross says it
fired. Tested 2026-08-02 across 1,656 observations: SRSI %D position **alone** has no
predictive power on forward 10-day returns. It only works conditioned on confirmed direction.

---

## The script

`gw_scan.py` implements all of the above. Lives in Oliver's outputs folder.

```
pip install requests pandas numpy
set FMP_API_KEY=<key>
python gw_scan.py --calibrate          # verify against hardcoded VRT bars first
python gw_scan.py --file tickers.txt --csv out.csv
```

Data source: FMP `historical-price-eod/full` (needs OHLC — DM requires high and low).
FMP has no practical daily cap. Alpha Vantage free tier caps at 25 requests/day.

---

## Screening a list for the hitlist

Pre-filter only. The gates decide whether a trade happens.

1. Score Weekly and 8-Day. Both need 3/4+ in the thesis direction.
2. Tag the Daily %K. Reject SPENT.
3. Generate watch zones from the SMA ladder.
4. Verdict: **ADD** (Weekly and 8-Day pass, %K BUILDING or READY), **WATCH** (bridge weak),
   **SKIP** (spent or Weekly weak).

Add ADD names to the GW Hitlist sheet as Status = Active, Verdict **blank** — a pre-screen is
not a validation. Let the scheduled gate tasks decide from there.

**Sheet:** ID `1mpZeTfFJBnDaoeLHt9UOyvvN5_Uakz-v0pTR2GLQsL4`, worksheet `gw-hitlist-template`,
columns **A-Q (17 columns)** — confirmed 2026-08-09 against the live header row. This file
previously said A-R (18), which was wrong; that claim conflicted with
`gw-daily-hitlist-monitor`'s count and has been corrected here. Note: the confirmed header
composition does not fully match `gw-daily-hitlist-monitor`'s documented schema either — see
that file's Sheet Schema section for the open items (`Date Added`, `233 Hedge Note`). Google
Sheets via Zapier. Read the sheet first, single-row `add_row`/`update_row` only, never the
`_lines` variants, read back every write. **Never duplicate a ticker at any Status** — check
the full sheet before adding.

---

## Known screener defect (AlchemCharts, unresolved as of 2026-08-02)

The screener intermittently fails to apply its criteria. Proven by contradiction: on the same
session, `Green CC 8-Day + SRSI %D>80 Daily + Any MA Daily` returned 6 symbols while
`Green CC 8-Day` alone returned 0. Under AND logic a single-criterion screen must be a
superset. The session also degrades — the same screen returned 16 correct names, then 58
identical for both directions, then 0.

**Detection:** result count over ~15 is a strong signal the filters dropped (15 clean runs
returned 4-15 names; 7 broken runs returned 31-77). **But size is not sufficient** — a 6-name
and 12-name pair was also broken. Neither is the disjointness check, because SRSI %D>80 and
%D<20 are mutually exclusive and produce false-clean lists.

**The only reliable verification: spot-check the Christmas Cross on 2-3 returned names against
the chart, or against gw_scan.py.** Note the word "returned" — this means names that came out
of an actual Screener tool run with filter criteria applied, not names pulled up individually
from a watchlist. Reading a chart for a ticker Oliver typed in directly proves nothing about
whether the screener's filter logic is working, because no filter was applied.

Workaround: restart the application, run the screen as the first action of a fresh session.

**Status: still unresolved as of 2026-08-02, unconfirmed since.** A 2026-08-09 attempt to
spot-check this using PLTR and COHR charts turned out not to be a valid test — both names were
pulled from Oliver's watchlist directly, not returned by a Screener tool run, so no filter
criteria were actually being tested. (Their CC/SRSI/MACD/DM readings are accurate as
individual data points, just not evidence about the screener.) **To actually close this out:**
Oliver runs the Screener tool itself with `Green CC 8-Day` alone, notes the result count and
names, then runs it again combined with `SRSI %D>80 Daily + Any MA Daily`, notes that count and
names, and reports both. If the combined (more restrictive) screen ever returns more names than
the single-criterion screen, or a returned name's own chart contradicts the filter criteria it
supposedly matched, the defect is still live.

---

## Corrections to prior documentation

- The glossary calls the MAs "EMAs". **They are simple moving averages.**
- Project instructions say "MA2 (red, 34 EMA) vs MA3 (green, 55 EMA)". **MA2 and MA34/MA55 are
  separate lines.** MA2 = SMA(2), MA3 = displaced SMA(3).
- **Read the data box, never the right-edge price tags.** The tags are easy to misattribute —
  262.44 on VRT's 8-Day is MA21, not MA2.
- **Check the `D:` date stamp on every chart before scoring.** Cursors park on old bars and
  produce stale reads.
- **2026-08-09: sheet column count corrected.** This file said columns A-R (18). The live
  header row (confirmed by Oliver) has 17 columns, A-Q. `gw-daily-hitlist-monitor` had the
  right count but the wrong column composition — see that file for the still-open items.

## Companion Skills

- `gw-directional-validator` — consumes these parameters for every chart read and SLI score. This engine supersedes that file (and any other GW document) on indicator math.
- `gw-daily-hitlist-monitor` — daily triage; sources its Daily %K timing triage and watch-zone rules from here.
- `gw-movement-forecaster` — momentum duration estimates; the SRSI/MACD/DM values it reads come from these parameters.
