# GW TRADING SYSTEM: MASTER REFERENCE

> **2026-09-27 NOTE: read with the tested rules.** This file records Gary's system as taught.
> Five years of FMP data (2019 to 2026) changed how Oliver applies it:
> (1) entry is the 3-Day turn while the Weekly and 8-Day have not both aligned; full 8-Day + Weekly 4/4 showed no edge;
> (2) the market gets the same 3-Day / Weekly / 8-Day read (QQQ);
> (3) Gate 0 on the 233 showed no edge over 3 years and is a caution, not a stop;
> (4) spent = half size; (5) 21 to 45 DTE, 50% stop, $1,000 cap.
> Detail: GW Edge Cheat Sheet and `01_System/CURRENT-SOURCES.md`.

**ES (Enhanced Studies) level. Version 2, 2026-09-07.**
Sourced from Module 1 Manual, Module 2 Manual, Survivor 1 and 3 transcripts, Charting Webinar, ES Sessions 1-4, plus live AlchemCharts reverse-engineering (2026-08-02) and screener backtest (2026-08-01).

Use this as the system-of-record. Where a manual and an ES session conflict, ES wins. Where documentation and the live-chart solve conflict, the live-chart solve wins.

---

## PART 1: CORE PRINCIPLES

### 1. Large-to-small permission chain
`Monthly → 8-Day → Weekly → 3-Day → Daily → 233`

Permission flows down only, never up. Read the charts first, then see whether a trade qualifies. Do not hunt for a trade and then find evidence to justify it.

### 2. The animal model

| Chart | Name | Role | Traded? |
|---|---|---|---|
| Quarterly | Big picture | Chart reading starts here | No |
| Monthly | The herd | Elephant is emotionally tied to it | No |
| 8-Day | Bridge | Weekly-to-Monthly awareness | No |
| Weekly | The elephant | Sets direction. Power and mass. | No |
| 3-Day | Condition of the rope | Want 2-3 candles in direction | No |
| Daily | The rope | How much road is available | No |
| 233-min | The dog | Movement chart. Entry chart. | Yes |
| 144/89/55/34 | The fleas | Vibration, not movement | Never |

Rope is 100 yards each way, 200 yards total travel. The dog moves fast and freely inside it. The elephant moves slowly and changes direction more slowly still. The dog can never move the elephant. The elephant can drag the dog anywhere.

Consequence: a clean 233 signal against the elephant with no rope is a dead trade, regardless of how good it looks.

### 3. We trade the dog's movement, not price direction
No price targets exist in this system. The only legitimate reads are direction, freshness, and duration.

### 4. Straight Line Information (SLI)
Four indicators only: **Christmas Cross, StochRSI, MACD, Directional Movement.** Moving average lines are not indicators. Bollinger Bands are not indicators. They are potential support and resistance.

**Threshold: 3 of 4 or 4 of 4.** Not 4 of 4. Any one of the four may be missing.

Valid position, on a closed candle only:
- Just about to cross (nearly touching, separation barely visible)
- Crossing right now
- Just crossed (test: back up one candle, must find crossing or about-to-cross)
- DM only: a fired trigger substitutes for a cross. Count one, never both.

Disqualifiers:
- **Ribboning.** No separation, reads as one two-colored line. Component drops out.
- **Miles apart.** Wide separation is not "about to cross."
- **Firing twice.** DM cannot count a fired trigger two candles running.
- **Candle-driven reads.** A red candle makes a bearish cross look real when lines are far apart. Turn candles off if unsure.

SLI is counted only on closed candles: 1:23pm EST or after 4:00pm EST.

### 5. SLI by itself means nothing
Every trade must have SLI. SLI is not a trade and not even the starting line. It must sit in context with the next two bigger charts, the market, and the rope.

### 6. Butt ugly obvious from 6 to 8 feet
Seconds, no magnifying, no measuring, no investigating. If it takes work to see, it is not there.

### 7. Market context first
Read $INDU, $COMPQ, $SP500 on the 233. Score all four indicators per index. Need 3/4 or 4/4 aligned. Market SLI direction sets calls or puts. No index read means no live entry call. Going with the market is the easy road. ES students may go against it but must know they are doing it and must not be surprised by a short trade.

### 8. Trade when it is easy
If 300 symbols produce one candidate, do not trade. Good days produce stock after stock. Being slightly overwhelmed by candidates is the correct condition. The lone ranger trade is the wrong one.

### 9. Hard evidence on the Daily and 3-Day
Minimum three hard support items from Daily and 3-Day combined. Auto wave lines are soft.

| Elephant relationship | Exit rule |
|---|---|
| Trade **with** the elephant | Soft components alone do not force an exit |
| Trade **against** the elephant | Soft components alone are enough to exit |
| Elephant **sideways** | If Daily plus 233 show enough exit components, call it over |

### 10. Forward chart reading
Assess what the chart will be at 1:23pm before you get there. Cold probability read, delivered like a weather forecast. No hope, no hype. This is what sizes the option expiration.

### 11. Selectivity
Max 10 trades per month. No credit for firing all 10. No requirement to trade at all. Trade the best-moving option prices, not the cheapest stock and not alphabetical order. Buy movement, not vibration.

### 12. Duration
1 to 3 weeks. A week is five business days. Sideways is not tolerated at the start of a trade or at the end.

### 13. Listen to the charts
Tell the charts what they say and you get it wrong every time.

---

## PART 2: THE CHARTS IN ALCHEMCHARTS

AlchemCharts is mandatory in the program. Same textbook for everyone.

### Time frames on the workspace

| Time frame | Checked | Use |
|---|---|---|
| Quarterly | Periodic | Chart reading starts here |
| Monthly | End of month | Herd, awareness |
| 8-Day | Awareness | Weekly-to-Monthly bridge |
| Weekly | Daily | Direction, every trade |
| 3-Day | Daily | Rope condition, every trade |
| Daily | Daily | Rope, every trade |
| 233-min | 1:23pm and after 4:00pm EST | Entry and decision chart |
| 144/89/55/34 | Never | Fleas |

Every trade uses the entry chart plus the next two bigger charts minimum.

### On-chart components
Bollinger Bands (called bullish bands), moving average ladder, auto wave lines (soft evidence only), purple trigger line on the DM pane, four indicator panes.

### Moving average ladder
Survivor 1 and 2 level: 21, 55, 233 only. Survivor 3 and above: nine lines.

| MA | Color |
|---|---|
| 21 | Dark blue |
| 34 | Dodger blue |
| 55 | Orange |
| 89 | Dark cyan |
| 144 | White |
| 233 | Black |
| 377 | Brown |
| 610 | Dark violet |
| 987 | Fuchsia |

Set thickness above 0 to enable a line. Turn DW (display window) on so values appear in the data box. Save so it persists across all charts.

MAs are potential support and resistance. They apply pressure to candles. They are not indicators and never count toward SLI.

### The four indicators

| Indicator | Bullish | Bearish |
|---|---|---|
| Christmas Cross | MA2 (red) above MA3 (green) | MA3 (green) above MA2 (red) |
| StochRSI | %K above %D | %K below %D |
| MACD | Histogram positive | Histogram negative |
| Directional Movement | +DI (red) above -DI (green) | -DI (green) above +DI (red) |

Notes:
- **MACD histogram** measures only the distance between the two lines. The midpoint line just says which line is on top. No independent meaning.
- **DM colors:** red is +DI, green is -DI.
- **Extreme SRSI readings are exhaustion, not entry.**

### Purple trigger line
Placed manually between 8 and 10 on the DM pane, based on your own read across 2 to 4 monitor widths.

- **Cocked:** red or green DM line touching or below the purple line, on a closed candle
- **Red fired:** up movement
- **Green fired:** down movement
- **Cocked is not fired**

### 233 timing
Candles close at 1:23pm and 4:00pm EST. If you arrive at 1:24 or 1:25, back the chart up so you are reading 1:23 information, not the next forming candle. Never score a forming candle.

---

## PART 3: THE ACTUAL ALCHEMCHARTS PARAMETERS

Reverse-engineered from live AlchemCharts screenshots, 2026-08-02. All 16 oscillator values reproduced within 0.5%. OHLC and moving averages exact to the cent.

**Every parameter in this system is a Fibonacci number. None are textbook defaults. Never assume standard settings.**

| Component | AlchemCharts setting | Textbook default |
|---|---|---|
| MA ladder | 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987 | varies |
| MA type | **Simple**, not exponential | — |
| MA2 | SMA(2) | — |
| MA3 | SMA(3) **displaced forward 3 bars** | — |
| StochRSI | RSI(13) → Stoch(21) → %K = SMA(3) → %D = SMA(5) | 14/14/3/3 |
| MACD | 8, 21, 5 | 12/26/9 |
| DMI / ADX | Wilder, period 5, true high/low | 14 |
| Entry chart | 233 minutes | — |

### Bar construction
Multi-day bars aggregate **trading days**, not calendar days, and are globally aligned across all tickers, not per-symbol.

| Timeframe | Rule |
|---|---|
| Daily | As-is |
| Weekly | Calendar week, Friday close |
| Monthly | Calendar month |
| 3-Day | Every 3 trading days, anchored so a bar starts 2026-07-29 |
| 8-Day | Every 8 trading days, anchored so a bar starts 2026-07-27 |

Bar equals first day's open, max high, min low, last close of the block. The data box reports partial-bar progress, for example `W: Mon (5/8)` means 5 of 8 sessions elapsed.

### Watch zones are SMA values
Confirmed on 15 recorded levels across ALAB, MYRG, COST, GOOGL. Fourteen matched an SMA within 1%, most inside 0.3%.

- Puts want lids: SMAs **above** price
- Calls want floors: SMAs **below** price
- Take the nearest 3
- Regenerate weekly. Zones go stale as price moves and different SMAs become relevant.

---

## PART 4: THE CHRISTMAS CROSS, DEFINITIVE

### What it actually is
The Christmas Cross is the red and green line pair in the CC indicator pane. It is **not** the 34 EMA versus the 55 EMA. Any documentation saying that predates the chart solve and is wrong.

| Line | Setting |
|---|---|
| MA2 (red) | Simple moving average, period 2 |
| MA3 (green) | Simple moving average, period 3, **displaced forward 3 bars** |

Both are simple, not exponential. MA2 and MA3 are separate lines from MA34 and MA55 on the price pane. Do not substitute.

MA3's forward displacement is why the line never solved as a plain period. Best-fit N scattered across 5, 8, 9, and 11 depending on ticker, because the value being compared was three bars stale.

### Reading it
- Read the **data box**, never the right-edge price tags. Tags are easy to misattribute. Example: 262.44 on VRT's 8-Day is MA21, not MA2.
- Check the `D:` date stamp on every chart before scoring. Cursors park on old bars and produce stale reads.
- CC pane only. The price pane has its own MA ladder and is not the CC.

| Condition | Direction | Trade |
|---|---|---|
| MA2 (red) above MA3 (green) | Bullish | CALLS |
| MA3 (green) above MA2 (red) | Bearish | PUTS |

**Red Christmas Cross equals bullish equals calls. Green Christmas Cross equals bearish equals puts.**

### Valid handshake states
Closed candle only. One of three:
1. **Just about to cross.** Nearly touching, separation barely visible. Daylight visible from six to eight feet means it does not count.
2. **Crossing now.** Sitting on top of each other.
3. **Just crossed.** Back up one candle. If that candle shows crossing or about-to-cross, it counts. If the lines were clearly apart, it does not.

### What does not count
- **Spread apart.** Red simply being above green is not a handshake. Lines must be converging into a cross.
- **Ribboning.** One two-colored line. Component drops out entirely.
- **Candle-driven reads.** The CC has nothing to do with the candle.
- **Anything requiring measurement.**

### Weight
One of four SLI indicators. Threshold is 3 of 4 or 4 of 4. The CC is not mandatory.

---

## PART 5: BACKTEST FINDINGS

### DM does not replace the Christmas Cross. Tested and closed 2026-08-01.
81 observations. Backtest dates 6/12, 6/26, 7/02.

| Metric | Variant A: Christmas Cross | Variant B: DM |
|---|---|---|
| Win rate | 43.2% | 45.9% |
| Win/loss ratio | 1.27 | 1.00 |
| Average loss | -3.76% | **-11.11%** |
| Wins holding at week 3 | 79% | 53% |
| Already-spent rate | 25.0% | 32.4% |
| Avg return, all names | +2.13% | **-4.57%** |

DM led win rate by 2.7 points, inside the pre-set 10-point tie band, so no change was made. DM loses roughly three times as much when wrong and its wins reverse. Do not revisit without new evidence.

**DM's failure mode: it fires late.** Median CC win lands week 1. Median DM win lands week 2. Seven of 17 DM wins reversed to negative by week 3, versus one of 19 for the CC. DM surfaces moves already in progress.

### Other findings from the same run
- **2 to 3 week expirations are correctly sized** for Christmas Cross setups. Median win lands week 2, 79% still hold at week 3. ES expiration rule needs no adjustment.
- **Drop leveraged and inverse ETFs at the screener stage.** KORU was the worst result in the entire backtest at -50.6%.

### Screener integrity checks
**Size diagnostic:** any GW screen returning more than roughly 15 names has silently dropped the directional criterion. Re-run it. Do not use it. Fifteen clean runs returned 4 to 15 names. Seven broken runs returned 31 to 77. Nothing landed between 16 and 30.

**Overlap check by variant:**
- Christmas Cross: Green and Red are mutually exclusive. **Any overlap means the run is broken.**
- DM: both DIs can be under 10 on a choppy name. Only identical lists indicate a broken run.

Size alone is not sufficient. The only fully reliable verification is spot-checking the Christmas Cross on 2-3 **returned** names against the chart. Names pulled from a watchlist prove nothing, because no filter was applied to them.

---

## PART 6: ES-LEVEL OVERRIDES

ES supersedes Module 1 and Module 2 wherever they conflict.

| Item | Module 1 / 2 | **ES rule** |
|---|---|---|
| Call expiration | 3-4 months | **This month, never past next month. 2 to 5 weeks.** Minimum 2 weeks to expiration, 3+ preferred. |
| Expiration date | Third Friday | **The Wednesday before the third Friday.** Close by 4:00pm that Wednesday even if the trade is still working. |
| Strike | One OTM, auto wave calculation | One OTM. No auto wave calculation on the two-position ES trade. |
| Structure | Buy calls, sell naked put | **Buy this month AND next month, same strike.** Exit this month's first for faster time decay, then objectively assess holding next month's. |
| Sizing | Fixed time | **Sized to the forward read.** Option should expire 1 to 2 weeks past where you expect the trade to end. |
| MA lines | 21, 55, 233 | Nine-line ladder |

**Any note saying 90+ DTE or 3-4 months is Module 1 and is dead at ES level.**

Naked puts still stand from Module 2: sell a naked put every time you buy a call, same strike, once cleared for naked options. Requires a margin-enabled account. Contract counts never match. Calls always far outnumber naked puts.

---

## PART 7: THE THINGS THAT LOSE MONEY

1. **Trading the 233 in isolation.** The 233 SLI is not a trade signal. It is a green light that counts only after direction and rope are already confirmed.
2. **Hunting and justifying.** Once you are hunting, you will construe evidence.
3. **Telling the charts what they say** instead of listening.
4. **Trading the fleas.** 144/89/55/34 are vibration.
5. **Calling wide-spread lines "about to cross."**
6. **Counting a DM trigger twice.** You cannot fire the same shot twice.
7. **Making one component the component.** No single MA, band, or indicator is the thing.
8. **Doing math on how far it already moved.** Nothing in the system says a move is "too far" to enter.
9. **Chasing the lone ranger trade.**
10. **Trading vibration instead of movement.**
11. **Entering when SRSI is already pinned at the extreme in your direction.** Late by definition. Wait for the reset.
12. **Treating a fresh 233 cross as permission when the Daily is still pulling the other way.** The dog flips first every time.

---

## PART 8: WHAT IS NOT PART OF THIS SYSTEM

Do not import any of the following into a GW read:
- Price targets or price forecasting of any kind
- Bollinger Band plus RSI screening as a GW signal (valid only as an upstream candidate sourcing filter, never as an SLI input)
- Standard 70/30 RSI thresholds
- Textbook indicator defaults (14-period RSI, 12/26/9 MACD, 14-period DMI)
- Exponential moving averages
- Candlestick pattern analysis outside the named GW patterns (Doji, Tweezer, Hammer, with supporting items)
- Order flow, tape reading, volume delta, footprint charts, DOM
- Any outside aggregator or Wall Street screening method

Alpha Vantage or FMP indicator output is not AlchemCharts GW-configured output unless the Fibonacci parameters in Part 3 are applied. Treat external indicator data as a screening filter only. Any shortlisted name still requires a full validation run in AlchemCharts before it is tradeable.
