---
name: "gw-directional-validator"
description: "Validates a calls or puts thesis against the Gary Williams (GW) system across six timeframes plus three calendar layers. The 3-Day onset is the catalyst (backtested 2026-10-05); 8-Day + Weekly both aligned means LATE; Monthly is context. Market = $INDU, $COMPQ, $SP500 plus the stock's home index, scored in tiers A+/A/B. Produces SLI scoring, 5-gate checklist, timelines and one verdict (READY / ALMOST / MISSED / NOT A SETUP). Trigger on directional questions, chart uploads with a thesis, or requests to validate calls/puts on any ticker."
---

# GW Directional Validator (v3.6)

**v3.6 (2026-10-05): BACKTESTED CATALYST RULE. This block overrides every older line in this file that treats 8-Day + Weekly alignment as permission to enter.** Source: Oliver's backtests, 2019 to 2026, 1,000+ stocks, closed bars (GW Trading Folder\gw_pipeline\entry_timing: turn_timing.txt, hold_test.txt, market_home_test.txt, tier_test.txt). Live pipeline matches the backtest on 510 historical signals (tier, stage, entry day).

1. **The 3-Day onset is the catalyst.** Onset = the first closed 3-Day bar at 4/4 the thesis way. The setup is the onset BEFORE the Weekly and 8-Day are both 3/4+ the thesis way (stage WEEKLY TURNED or NOTHING TURNED).
2. **8-Day + Weekly both already 3/4+ = LATE, not permission.** Calls at 20 days: 3-Day first with market GOOD 65% win / +4.59%; Weekly + 8-Day already aligned +1.05%. Never fail a fresh 3-Day onset because "the elephant has not granted permission."
3. **A stock Weekly still 3/4+ AGAINST the thesis is not a kill.** With all 3 majors GOOD it is the best tier (A+, 67% win, +5.85%).
4. **Market (Gate 0) tiers, calls.** Index GOOD = index 3-Day 4/4 the thesis way and NOT (index Weekly + 8-Day both 3/4+). Home index: Dow 30 member = $INDU, Nasdaq-listed = $COMPQ, else $SP500.
   - **A+** all 3 majors GOOD + stock Weekly 3/4+ against: 67% win, +5.9%. Entry day 0 to 5.
   - **A** all 3 majors GOOD: 61% win, +3.6%. Day 0 to 5.
   - **B** home index GOOD + 2 of 3 majors GOOD: 63% win, +3.3%. Day 0 to 3.
   - No tier = no entry. Home index GOOD alone tested at 54.6% / +0.94% (no edge).
   - Day 0 = the first trading day after the 3-Day onset bar closes (the backtest entry is that day's close). Past the tier window = 🔴 MISSED.
5. **Puts.** No put tier has a robust tested edge yet. The best candidate (home index 3-Day 3/4+ down but not GOOD, exactly 1 of 3 majors GOOD, Daily not spent: 59% win, +4.7%, but only +1.2% since 2023) is reported as a PUT CANDIDATE, never 🟢 READY on its own. Say so plainly; do not soften it.
6. **Daily spent at onset is not a kill inside the window** (tested: no harm for calls). Report it; half size per CURRENT-SOURCES.
7. **Verdict mapping.** 🟢 READY = calls tier A+/A/B, inside the window, Gate 0 233 read confirms, fresh 233, rope, touch count, BUO. 🟡 ALMOST = tier present but 233/rope/touch pending, or ON DECK (3-Day bar completing today at 4/4). 🔴 MISSED = onset past the tier window. ⚫ NOT A SETUP = no 3-Day onset, no tier, or Weekly + 8-Day already aligned (late).

**v3.5 (2026-08-09):** Calendar Layers 1 and 2 loaded. Previously `[NOT LOADED]` placeholders in `references/gary_calendars.md` (a bundled file this skill's save mechanism can't directly overwrite) — full decennial (Layer 1, all 10 year-types) and month-to-month (Layer 2, 9 of 12 months; October/November/December remain unverified in the source transcripts) patterns are now inlined directly in Step 1.5 below, sourced from Oliver's own `gary_calendars.md` in the GW Trading Folder (itself sourced from the Module 2 transcript and ES Session 2). Step 1.5 is now authoritative over the bundled reference file — see the note in "Reference Files and Companion Skills."

**v3.4 (2026-08-05):** Christmas Cross definition corrected. This file previously said MA2 = 34 EMA and MA3 = 55 EMA. That is wrong and `gw-indicator-engine` lists it explicitly under "Corrections to prior documentation." The solved values are **MA2 = SMA(2)** and **MA3 = SMA(3) displaced forward 3 bars**, on a **simple** MA ladder. MA2 and MA34/MA55 are separate lines. New Solved Parameters block added, with `gw-indicator-engine` named as the sole authority for all indicator math. Right-edge price tags are now a named failure mode: read the data box by label, never the tags. Crosshair guidance corrected — park the cursor on the live bar and re-read the box rather than substituting tags. Appendix A CC estimation table flagged for recalibration: its rationale ("EMAs lag, CC is the slowest indicator") does not hold for SMA(2) vs displaced SMA(3), which is fast and noisy. Engine's Daily %K timing triage added.

**v3.3 (2026-08-05):** Large timeframe definition corrected. The elephant is **8-Day + Weekly**. The Monthly is context, not a gate. Authority is Oliver's own scan output, which issues `⚫ NO ELEPHANT — 8-Day + Weekly not aligned`. Downstream language made consistent. A missing Monthly chart is a Pre-Flight flag, not a refusal. New standing rule: when this skill and Oliver's live tooling disagree, the tooling wins.

**v3.2 (2026-07-18):** Daily Tripwire integration. Pre-Flight Data Source Audit gains the machine's Daily Freshness Tier as advisory input. New Failure Mode: Tier-chasing.

**v3.1 (2026-07-16):** `references/gary_calendars.md` bundled. Calendar guardrail added: layers marked [NOT LOADED] are reported as "pattern data not loaded," never reconstructed.

## Purpose

Take a directional thesis from Oliver (calls or puts on a specific ticker), validate it against the GW system using uploaded charts, produce a verdict, AND project when SLI conditions will develop into a clean entry window.

This skill exists because directional bias is not the same as a setup. A correct directional read can still be a wrong-time entry. The skill separates the two and tells Oliver exactly what needs to happen on each timeframe and each indicator before the trade is clean, AND when those conditions are likely to materialize based on closed-candle indicator state.

## When to Trigger

- "I think [ticker] is going up/down"
- "Is this a calls/puts setup?"
- "Validate my thesis on [ticker]"
- "When's the setup?" / "What do I need to see for entry?"
- "Confirm my direction" / "Should I enter calls/puts here?"
- "When will SLI develop on [ticker]?" / "Project the timeline for [ticker]"
- Any directional statement paired with chart uploads
- Any chart upload followed by a directional question

Do NOT trigger when Oliver is in journaling mode, scouting mode (screener output), or asking general system questions without a specific ticker thesis.

## Required Inputs

1. **Ticker** — required
2. **Direction** — calls or puts
3. **Chart images** — all six timeframes preferred. The five **gating** timeframes are 8-Day, Weekly, 3-Day, Daily, 233.
4. **Market context** — $INDU, $COMPQ, $SP500 SLI status (Gate 0)

If any **gating** timeframe is missing, mark it **INSUFFICIENT DATA** and refuse a final verdict. A missing **Monthly** is a Pre-Flight flag only. It does not block a verdict.

## Core System Rules (Source of Truth)

### Solved Indicator Parameters — gw-indicator-engine Is Authoritative

**All indicator math comes from `gw-indicator-engine`.** Consult it before computing, reproducing, or reasoning about any GW indicator value. None of these are textbook defaults. Every one is Fibonacci. Never assume standard settings.

| Component | Setting | NOT this |
|---|---|---|
| MA ladder | **SIMPLE** moving averages on bar closes | not EMA |
| **MA2** | **SMA(2)** | not a 34 EMA |
| **MA3** | **SMA(3) displaced forward 3 bars** | not a 55 EMA, not a plain 3-period average |
| StochRSI | RSI(**13**) → Stoch(**21**) → %K = SMA(**3**) → %D = SMA(**5**) | not 14/14/3/3 |
| MACD | **8, 21, 5** | not 12/26/9 |
| DMI / ADX | Wilder, period **5**, true high/low | not 14 |

MA ladder values present: 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987.

**Bar construction.** Multi-day bars aggregate trading days, globally aligned across tickers. 3-Day anchors so a bar starts 2026-07-29. 8-Day anchors so a bar starts 2026-07-27. Bar = first day's open, max high, min low, last close. The data box reports partial-bar progress, e.g. `W: Mon (5/8)`.

### The Four SLI Indicators

1. **Christmas Cross (CC)**
   - **MA2 = SMA(2), red line.** A simple 2-period average of bar closes.
   - **MA3 = SMA(3) displaced forward 3 bars, green line.** The displacement is why it never solved as a plain period. The value being compared is 3 bars stale.
   - **MA2 and MA34 / MA55 are different lines.** MA2 is not a 34 EMA. MA3 is not a 55 EMA. Do not conflate them.
   - **Bullish CC:** MA2 (red) ABOVE MA3 (green). **Red CC = bullish = CALLS.**
   - **Bearish CC:** MA3 (green) ABOVE MA2 (red). **Green CC = bearish = PUTS.**
   - Read MA2 and MA3 from the **data box by label**. Never from right-edge price tags.

2. **StochRSI (SRSI)** — %K and %D handshake
   - Bullish: %K crosses above %D, ideally from oversold (<20)
   - Bearish: %K crosses below %D, ideally from overbought (>80)
   - State must be in actual handshake position, not "converging"
   - **Position and cross are separate facts.** Position says the name is loaded; the cross says it fired. Tested across 1,656 observations: %D position ALONE has no predictive power on forward 10-day returns. It only works conditioned on confirmed direction.

3. **MACD** — MACD line vs Signal line + Histogram
   - Bullish: MACD crosses above Signal, histogram turns positive and grows
   - Bearish: MACD crosses below Signal, histogram turns negative and grows
   - Single-bar crosses with histo near zero are NOT confirmed yet

4. **Directional Movement (DM)** — +DI vs -DI
   - Bullish: +DI ABOVE -DI. Bearish: -DI ABOVE +DI.
   - In Oliver's AlchemCharts DM pane: RED is +DI, GREEN is -DI. Verify by label against the data box, not by color.
   - Cocked (about to cross) is NOT fired (crossed). Different conditions.

### Daily %K Timing Triage (from gw-indicator-engine)

| PUTS | CALLS | Tag |
|---|---|---|
| %K above 80, rolling under %D | %K below 20, crossing over %D | **READY** |
| %K 50-80 and rising | %K 20-50 and falling | **BUILDING** — where the lead time is |
| mid-range, no direction | same | HOLD |
| **%K below 10** | **%K above 90** | **SPENT — do not chase** |

**The rule that fixes arriving late:** %K should be moving *toward the extreme opposite* the trade direction, not sitting *at the extreme in* it.

### Large vs Small Timeframes (Definition — Authoritative)

**Catalyst: the 3-Day onset (v3.6, backtested). Context and lateness check: 8-Day and Weekly.**
**Small TF timing: Daily, 233.**
**Monthly: context only. Not a gate.**

The 8-Day and Weekly are read for direction context and for LATENESS: if both are already 3/4+ the thesis way, the move is late. They are NOT a permission gate. The old scan line `⚫ NO ELEPHANT — 8-Day + Weekly not aligned` is retired as a disqualifier (it described the late setup).

**Standing rule: when this skill and Oliver's live tooling disagree about his system, the tooling wins.** Flag the conflict in the System Check. Do not silently resolve it either way. The same applies between this file and `gw-indicator-engine`: the engine wins on all indicator math.

**How to use the Monthly.** Read it, report it, use it for conviction and expected duration. Never let it block a verdict. A Monthly counter to the thesis is a conviction discount, not a disqualification.

**Note on `LG%`.** Documented as "Monthly/8-Day/Weekly CC aligned." It includes the Monthly and is therefore broader than the elephant test. Use it as a conviction gradient, not a pass/fail gate.

### Timeframe Order (Large-to-Small, Non-Negotiable)
Monthly → 8-Day → Weekly → 3-Day → Daily → 233

The Monthly stays first in the READING order even though it does not gate. Reading order prevents hunt-and-justify. Gating is a separate question.

Reading smaller TFs first to justify a thesis is "hunt and justify." It is the documented failure mode that produced the $1,600 CMI loss.

### The Closed-Candle Rule (Non-Negotiable)
Rate-of-change estimates use closed candles only. Never use intraday snapshots within the same developing higher-TF bar as two data points.

Acceptable: prior closed 3-Day candle vs most recently closed 3-Day candle.
NOT acceptable: 9:30 AM read of developing Daily vs 3:00 PM read of the same developing Daily.

**Corollary — a value that does not change between two reads inside the same developing bar is not evidence of staleness.** If a field is computed on closed candles and no new candle has closed, an identical value across reads is correct behavior. Do not flag it as a bug.

### The Three Handshake States (All Valid)
- **About to cross** — lines converging, not yet touching
- **Currently crossing** — lines on top of each other right now
- **Just crossed** — cross completed within last 1-3 bars

"Converging toward each other" without one of these three does NOT qualify.

### Freshness vs Spent — The Back-Up-One-Candle Test

A handshake being present is not enough. It must be FRESH. This is the fix for the documented entry-timing leak: arriving after SLI has printed and separated.

On the most recently CLOSED entry-chart candle, back up exactly one closed candle and look at the indicator.
- Still **about to cross** or **crossing now** one candle back → FRESH. Valid entry.
- **Already fully crossed and separated** → SPENT. Late. You can't fire the same shot twice.

| State | Definition | Verdict effect |
|---|---|---|
| FRESH | About to cross, crossing now, or just crossed with the back-up-one-candle test still showing crossing or about-to-cross | Green light intact |
| SPENT | Already crossed and separated for 2+ candles, or SRSI pinned at the same-side extreme as thesis | 🔴 MISSED. Wait for the next reset |

The SRSI is the anchor. It is the fastest line and it leads. The reset to the opposite extreme is the get-ready. The cross out of the extreme is the go.

**Alignment is not freshness, at every layer, not only the 233.** A timeframe can be 4/4 aligned and still be disqualifying. A 4/4 Daily at a 55-point DM spread with %K pinned at 100 is an aftermath, not a setup. Only the 233 gets the formal test, but extension readings on the Daily and 3-Day are early evidence the move already ran.

### SLI Threshold
3 of 4 or 4 of 4 aligned simultaneously per timeframe. **2 of 4 never rounds up.**

### Authoritative Labels Over Tags and Colors

Read indicator values from the **data box, by label**. Platform colors vary and can mislead.

**Never read the right-edge price tags.** They are easy to misattribute — on VRT's 8-Day, 262.44 is MA21, not MA2. If the data box crosshair is parked on an old bar, the fix is to **move the cursor to the live bar and re-read the box**, not to substitute tags. If the supplied chart does not allow that, record it as a data limitation in the Pre-Flight audit and lower confidence. Do not silently source values from tags.

**Check the `D:` date stamp on every chart before scoring.** Cursors park on old bars and produce stale reads.

## The Workflow

### Step 0: Pre-Flight Verification (Mandatory)

Four-part verification before reading any chart, scoring any indicator, or producing any output. Evidence that rules were checked BEFORE analysis ran, not after Oliver caught an error.

**Section 0 appears at the top of every output.** A 🔴 Pre-Flight Verdict halts the analysis.

#### Part 0.1: Data Source Audit per TF

For each timeframe state:
- Most Recently Closed Candle date and key values
- Prior Closed Candle date and key values (for rate-of-change)
- Whether the current developing bar is included
- **Whether the data box crosshair is on a live bar or parked historically**
- Whether MACD rate-of-change is computable (requires ≥2 closed candles)

When a scheduled scan ran that day: **Machine tier at last scan: [tier flag + timestamp]**. Advisory only; chart reads override. If no scan ran, say so.

**Sourcing rule.** Never state a value from a document, email, or file not actually opened in this session. Label inferences as inferences.

#### Part 0.2: Critical Rule Compliance Check

For each Critical Rule (1-14), provide evidence — actual values, specific reads, explicit statements. Not "✅ checked."

#### Part 0.3: Failure Mode Pre-Audit

Run every named Failure Mode. Flag concerns with a one-line explanation.

Tier-chasing check: if the machine tier was 🔴 SPENT or ⚪ HOLD and Oliver has not stated a reason, flag it by name before proceeding.

#### Part 0.4: Pre-Flight Verdict

Exactly one:
- 🟢 **CLEARED FOR ANALYSIS**
- 🟡 **CLEARED WITH FLAGS**
- 🔴 **STOP — MISSING DATA**

**A missing Monthly chart is 🟡, never 🔴.** A missing gating TF is 🔴.

### Step 1: Confirm Inputs and Market Context

Confirm ticker, direction, charts (five gating TFs mandatory), market context.

If market context not provided:
> "Before validating this thesis, confirm market context. Have you checked $INDU, $COMPQ, and $SP500 for SLI on the 233? For a [calls/puts] entry, you need 3/4 or 4/4 across all three indexes. Without it, this read stops at directional bias only."

### Step 1.5: Establish Calendar Context

**Loaded 2026-08-09** from Oliver's `gary_calendars.md` (GW Trading Folder root, sourced from the Module 2 transcript and ES Session 2). Inlined here since this file is now authoritative — the bundled `references/gary_calendars.md` still carries the old `[NOT LOADED]` placeholders and cannot be edited through the current save mechanism. Do not consult it; use this section.

**Critical rule, per Gary (ES Session 2):** "The bias never overrules objectivity." And: "Just because it's on your calendar doesn't make it a trade." Calendar context sets bias, duration, and frequency expectations only. It never overrides the large-to-small permission chain, SLI scoring, the 5 Gates, market context, or BUO.

#### Layer 1 — Year-Ends-In Pattern (decennial)

Identify the final digit of the current year.

| Year Ends In | Type | Expected Pattern |
|---|---|---|
| 0 | Roaring bull, late top | Bull may continue to highs. Hard resistance develops ~October that begins to kill the bull move. |
| 1 | Bear begins | Bear or bearish market begins. Decline harder as more people experience larger losses. Late spring rally stalls. Pronounced late summer (Aug/Sept) slide. |
| 2 | Bear market | Market hits lows late in year. Flat to down, small upside moves, larger downside moves. Sharper downside slide during Summer Zone. Frequently hits low in October or retests summer low. Fall low is typically death of the bear. |
| 3 | Baby bull | Lows of previous year tested early (by March/April). Rest of year robust to upside. |
| 4 | Sluggish bull | Good year but not as robust as Year 3. Very good Oct-Jan move expected. |
| 5 | Strong bull | Exceptionally strong to upside, especially Fall/Winter Zone. Summer slide seldom seen. |
| 6 | Bull, digesting | Mostly sideways to up, digesting prior year's gains. Good moves both directions in first half. Good upward movement in Fall/Winter Zone. |
| 7 | Choppy bull, possible crash | Very choppy with larger swings both directions. Expect a hard sell-off, sometimes a crash or severe correction. Decline depth is generally a great buy point. May be the low point of the next few years. |
| 8 | Continued bull, summer scare | Continues from Year 7 drop. Strong moves up, brief sideways digestion. Sharp summer decline likely scares people out. Extremely strong Fall Trading Zone following the Sept/Oct low. |
| 9 | Roaring bull, top forming | Roaring bull, generally hits high this year or next. Larger moves, now beginning to show in BOTH directions. |

**Compute the year type from the run date.** Take the last digit of the run date's year and use that row. Example: a run on 2026-11-29 uses row 6; a run on 2027-01-04 uses row 7. Never carry a year type forward from an earlier run or from this file.

#### Layer 2 — Month-to-Month Pattern

| Month | Season | Pattern |
|---|---|---|
| January | Earnings | Excellent time of year to make money. Good movement. Expect profit taking mid-January. |
| February | Earnings | Heavier profit taking from mid-February through end of month. |
| March | Warnings | Small pop after February sell-off, very early in month. Tired acting market. Entry points to upside from middle to end of month, especially last few days. |
| April | Earnings | Generally good month. Rising market 1st-10th. Slight decline 10th-20th (tax time). |
| May | Earnings | 50/50 month. First half stocks rise as earnings finish. Second half, possible profit taking as earnings end. |
| June | Warnings | Tough, tired, sluggish. Potential rise 7th-22nd. Can be choppy or dead. Watch for entry points last 2-3 days of month. |
| July | Earnings | Can be good, but look for profit taking near mid-month. Summer choppy/flat. |
| August | Earnings | Upside earnings effect ends quickly. Choppy, downside bias. Profit taking (possible sell-off) last 10 days of month. |
| September | Warnings | First 10 days: look for upward move, often followed by decline. Frequently declines after the 10th. Entry points last few days of month. |
| October | Earnings | **Not verified in transcripts.** Treat as "pattern data not loaded" for this month — do not invent. |
| November | Earnings | **Not verified in transcripts.** Treat as "pattern data not loaded" for this month — do not invent. |
| December | Year-end | **Not verified in transcripts.** Treat as "pattern data not loaded" for this month — do not invent. |

**Compute the current month from the run date** and use that row. Where the run date falls inside the month matters for rows that name days (for example, "last 10 days of month"). If the row is October, November, or December, apply the missing-data guardrail below. Never hardcode the current month in this file.

**Reconciling with Layer 1:** the month pattern is read inside the year-type context, not in isolation. Per Gary (ES Session 2): "The month-to-month in a year that ends in zero and the month-to-month of a year that ends in two — the years aren't going to be the same." The year context can flip the expected direction of a typical month pattern. Example: month says 50/50, year says digesting bull → lean slightly constructive but do not force it.

#### Layer 3 — Movement Zone (fully loaded — computed from the run date)

| Zone | Dates | Duration expectation | Setup behavior |
|---|---|---|---|
| Transitional | Jan 1 – May 1 | Variable pace; use middle of timing ranges | Wider readiness windows, lower confidence. Tail end of the zone behaves more like Summertime. |
| Summertime | May 1 – Oct 1 | ~1 week moves, not 1–3 weeks; moves stall sooner | Tighter windows. Take profits at the shorter end. Reduce profit targets. |
| Fall/Winter | Oct 1 – Jan 1 | Full 1–3 week duration expected | Best zone for extended moves. Wider windows acceptable. |

**Missing-data guardrail (Oct/Nov/Dec only):** if the current month is October, November, or December, the Layer 2 leg is not verified — write "pattern data not loaded" for that month and build Combined Bias from Layer 1 and Layer 3 only. Never reconstruct Gary's October/November/December patterns from general market knowledge. All other months (Jan-Sep) are loaded and usable.

#### Combined Bias Statement (required output)

- Expected directional bias: Bull / Bear / Mixed — Layer 1 (year type) reconciled with Layer 2 (month), per the rule above. If the month leg is unverified (Oct/Nov/Dec), state that and lean on Layer 1 + Layer 3 only.
- Expected trade duration: 1 week / 1–3 weeks / longer — Movement Zone (Layer 3) drives this
- Expected setup frequency: High / Moderate / Low
- Agreement check: does the calendar bias agree or disagree with the chart read? If they disagree, the chart wins for execution — trade smaller, expect shorter duration, per the Critical Rule above.

**Calendar bias never overrules chart objectivity.**

### Step 2: Read Each Timeframe Large-to-Small

From the data box: price OHLC, MA2, MA3, MA21, MA34, MA55, MA233, **BU and BL** (needed for rope), %K, %D, MACD, Signal, Histo, -DI, +DI.

For timeline projection: most recently closed candle's MACD histo, prior closed candle's histo, whether the current bar is closed or developing.

Confirm CC by MA2 vs MA3 data box values. Confirm MACD cross state and histogram size. Confirm %K/%D position and extreme status. Confirm +DI vs -DI by label.

### Step 2.5: Compute the Rope (Daily)

The rope is the Daily distance from price to the Movement Zone band in the thesis direction. It is the second half of Layer 2 and fails independently of 3-Day permission.

- **Calls:** `rope = (BU − price) ÷ price`
- **Puts:** `rope = (price − BL) ÷ price`

| Reading | Meaning |
|---|---|
| Above 5% | Enough road |
| Below 5% | NEAR BAND. Not enough room to reach a 20% option target |
| Negative | BAND EXCEEDED. No road left |

Report the rope on every validation. A 4/4 Daily with negative rope is not actionable.

### Step 3: Score Each Indicator Against the Thesis

- **PUTS:** Aligned = bearish. Broken = bullish. Transitioning = handshake forming.
- **CALLS:** Aligned = bullish. Broken = bearish. Transitioning = handshake forming.

✅ Aligned | ❌ Broken | ⚠️ Transitioning. Tally X/4 per TF.

### Step 4: Map the Permission Chain

| TF | CC | SRSI | MACD | DM | Score | State |
|---|---|---|---|---|---|---|
| Monthly (context) | | | | | X/4 | Context only |
| 8-Day | | | | | X/4 | |
| Weekly | | | | | X/4 | |
| 3-Day | | | | | X/4 | |
| Daily | | | | | X/4 | |
| 233 | | | | | X/4 | |

The break point is the largest **gating** TF below 3/4. The Monthly is never the break point.

### Step 4.5: Large TF Pre-Signal Classification (Auto-Runs on Conflict)

**When to run:**
- Large TF (**8-Day, Weekly**) counter to thesis while small TF (3-Day, Daily, 233) is aligned
- Any large TF <2/4 with thesis while any small TF ≥3/4
- State E suspected

Run on each of the 8-Day and Weekly counter to thesis. If the Monthly is also counter, report as context beneath the classification. It does not change the score.

**Check 1 — MACD Histo Direction (closed candle over closed candle)**

| Histo State | Classification |
|---|---|
| Contracting toward zero over 2+ closed candles | 🟢 B — Reversal building |
| Stable or flat | 🟡 A — Bounce likely |
| Growing further from zero | 🔴 C — Strong trend intact |

**Check 2 — DM Spread + ADX**

| DM + ADX State | Classification |
|---|---|
| Spread <10 pts AND ADX flattening or dropping | 🟢 B — Trend weakening |
| Spread 10-15 pts, ADX mixed | 🟡 A — Moderate, watch |
| Spread >15 pts AND ADX rising or high (>35) | 🔴 C — Trend dominant |

**Check 3 — SRSI %K on the Large TF**

| SRSI State | Classification |
|---|---|
| Deep extreme opposite to thesis (<15 bull / >85 bear), ticking toward thesis | 🟢 B — Exhaustion, possible turn |
| Entering extreme opposite to thesis, not yet ticking | 🟡 A — Extended, could bounce |
| Mid-range (25-75) | 🔴 C — Trend has room to run |

**Scoring**

| Score | Scenario | Verdict Implication |
|---|---|---|
| 2 or 3 = 🟢 B | **Scenario B — Early Reversal Forming** | Watch list. Run validator when large TF confirms |
| 2 or 3 = 🟡 A | **Scenario A — Counter-Trend Bounce** | Movement forecaster only. Do not enter full position |
| 2 or 3 = 🔴 C | **Scenario C — Large TF Dominant** | Drop for thesis direction, or counter-trend with a very short window |
| Split | **Mixed — Wait** | Do not act. Wait for the next closed candle |

**Output block:**

```
**Large TF Pre-Signal Classification** (8-Day / Weekly)

| Check | Large TF Read | Result |
|---|---|---|
| MACD Histo Direction | [Contracting / Stable / Growing] | [🟢B / 🟡A / 🔴C] |
| DM Spread + ADX | [Spread X pts, ADX direction] | [🟢B / 🟡A / 🔴C] |
| SRSI %K Position | [Value + direction] | [🟢B / 🟡A / 🔴C] |
| **Classification** | | **[Scenario A / B / C / Mixed]** |

**Monthly context:** [one line, does not affect score]
**Implication:** [One sentence]
```

**Closed-Candle Rule applies:** Check 1 requires two closed candles. One only → LOW confidence, note it.

### Step 5: Classify the Chain State

**State A — No Catalyst.** No 3-Day onset the thesis way (3-Day below 4/4, or the 4/4 bar is not the first). → ⚫ NOT A SETUP (watch for the onset)

**State B — Late.** 3-Day 4/4 but the Weekly AND 8-Day are already both 3/4+ the thesis way. The backtest's late group. → ⚫ NOT A SETUP (late), or 🔴 MISSED if it was a tiered setup earlier

**State C — Ready.** 3-Day onset in a tested stage (Weekly turned or Nothing turned), market tier A+/A/B, inside the tier window, Gate 0 233 read confirms, fresh 233 handshake, rope above 5%, butt-ugly obvious. → 🟢 READY

**State D — Missed.** Tiered onset but past the tier window (A+/A after day 5, B after day 3). → 🔴 MISSED

**State E — Mixed Mid-Chain.** Chain breaks in the middle. Usually a regime change in progress. → ⚫ NOT A SETUP

### Step 6: Specify Trigger Conditions WITH Closed-Candle Timing

For each TF scored ❌ or ⚠️, specify exactly what flips it to ✅ and estimate closed candles. Use Appendix A.

**CC:** compute the MA2 − MA3 gap as % of price. See the Appendix A caveat — the CC table needs recalibration for SMA(2) vs displaced SMA(3).
**SRSI:** read %K position and gap to %D.
**MACD:** compute contraction rate closed-candle to closed-candle. If the histogram is EXPANDING there is no contraction rate; it must peak, then contract, then cross. Estimate all three legs.
**DM:** measure spread in points, apply the ADX modifier.

Include a confidence level (High / Medium / Low) per estimate.

### Step 6.5: Timeline Aggregation per TF

**"Cracking" Time** = FASTEST indicator flip. **"Thesis 3/4"** = THIRD-FASTEST. **"Thesis 4/4"** = SLOWEST.

| TF | Current Score | Cracking In | 3/4 Aligned In | 4/4 Aligned In | Confidence |
|---|---|---|---|---|---|

**Timelines are condition estimates, not price forecasts.** "The rope reopens in 2 to 4 weeks" means the chart could return to an evaluable state. It does not mean price will be higher or lower. State this whenever a timeline could be misread as a directional call. A rope reopens by price stalling or retracing, not by price advancing.

### Step 7: Identify Key MA Zones (3-Day, Daily, 233)

The ladder is **simple** moving averages, not EMAs. Watch zones are SMA values: puts want lids (SMAs above price), calls want floors (SMAs below price). Take the nearest 3. Zones go stale as price moves — regenerate weekly.

Price-pane reference: MA21 (dark blue) minor, MA34 (dodger blue) Gary's magic line, MA55 (orange) major, MA89 (dark cyan) / MA144 (white) / MA233 (black) structural.

| TF | Support MA (calls) / Ceiling MA (puts) | Price vs MA | Proven touches | Holding or breaking |
|---|---|---|---|---|
| 3-Day | | | | |
| Daily | | | | |
| 233 | | | | |

- **Calls:** nearest MA below price that has held. 2-3+ touches that held = strong support.
- **Puts:** nearest MA above price that has capped it. 2-3+ failures = strong ceiling.
- **Position matters.** Price above the 34/55 with them rising = support stack beneath. Below with them falling = ceiling stack above. Laminated MAs (21/55 or 55/233 stacked) are stronger than a single line.
- **Alignment across the three.** All three pointing to the same cluster = high conviction. When they disagree, state the conflict; do not average it away.

Group MAs clustering within 1-2% into one confluence zone.

**Do NOT predict price targets.** Use "watch this zone," never "price will reach."

**The MA233 as "the elephant line."** On the 233-minute chart, MA233 covers 233 × 233 minutes ≈ 139 sessions, roughly 6 to 7 months of price. It is a large-trend object drawn on the entry chart. Do not confuse the elephant LINE (MA233 on any chart) with the old elephant DIRECTION test (8-Day + Weekly alignment), which v3.6 retired as a gate.

### Step 8: Apply Multi-Touch Rule

- **Puts:** 2-3+ touches at a resistance MA showing inability to break through
- **Calls:** 2-3+ touches at a support MA showing inability to break down

Single tag and reject is weaker than repeated failure.

Gate 3 passes when the Daily shows 2-3+ proven touches AND the 3-Day or 233 confirms the same zone. Daily alone is a PENDING. If the 233 has broken the zone while the Daily holds it, flag the conflict and treat Gate 3 as PENDING.

### Step 8.6: 233 Entry Freshness Test (Required)

Run on the most recently CLOSED 233 candle. Score each indicator FRESH or SPENT via back-up-one-candle. Stricter than aligned/broken.

| Indicator | FRESH (valid entry) | SPENT (late, no entry) |
|---|---|---|
| SRSI | %K crossing %D coming OUT of the extreme (below 20 calls / above 80 puts), now or within 1-2 candles | %K already mid-range and running, or pinned at the same-side extreme |
| CC | Red and green about to cross or crossing this candle or last | Already crossed and visibly separated for 2+ candles |
| MACD | Lines just crossing, histogram just flipped sign, small and growing | Histogram already large and stretched |
| DM | Just fired within 1-3 candles, or cocked about to fire | Fired many candles ago, lines wide apart |

**Need 3/4 or 4/4 FRESH for a live entry, not merely aligned.**

| Freshness result | Effect |
|---|---|
| 3/4 or 4/4 FRESH | Green light live. Proceed to gates |
| Aligned but SPENT | 🔴 MISSED. Output the 233 SLI ETA for the next reset |
| Mixed, handshakes forming | 🟡 NOT YET. Output the 233 SLI ETA |

A SPENT 233 cannot produce 🟢 READY regardless of how clean the larger chain is. This is the only layer with kill authority over a perfect chain.

### Step 9: 5 Gates Checklist

| Gate | Question | Status |
|---|---|---|
| 0 (Market Context) | $INDU, $COMPQ, $SP500 3/4+ aligned with thesis on 233? | Pass / Pending / Fail |
| 1 (Time + 233 Freshness) | 1:23pm EST or closing on it, AND 233 SLI 3/4+ FRESH per Step 8.6? | Pass / Pending / SPENT |
| 2 (Catalyst, v3.6) | 3-Day onset the thesis way BEFORE Weekly + 8-Day are both 3/4+, market tier A+/A/B, inside the tier window, AND MA233 on the 233 pointing the thesis way? | Pass / Fail |
| 3 (Touch Count) | Daily 2-3+ proven touches, confirmed by 3-Day or 233? | Pass / Pending / Fail |
| 4 (DTE — ES rule) | This month or next month ONLY, 2-3 weeks minimum. Expiration = Wednesday before the 3rd Friday. (90+ DTE is Module 1 and is SUPERSEDED at ES.) | Verify at entry |
| 5 (Butt Ugly Obvious) | Would Gary see this immediately without hesitation? | Pass / Fail |

Any FAIL on 0, 2, 3, or 5 = STOP.
PENDING on 0, 1, 3 = wait.
SPENT on Gate 1 = 🔴 MISSED, not STOP. The setup was valid; the window passed.

**Gate 4 note (ES level):** buy this month's or next month's options only, never further out. You are buying precision off the chart read, not buying time. Forward-read how many days the move runs (good trades = 1-3 weeks, never under 4 days). Run two legs when applicable and exit this month's first (faster theta). On calls, pair with a naked put at the same strike expiring in 1 month to 6 weeks. Max 3 simultaneous positions. Max 10 trades per month. Target 20%+ or stand down.

### Step 9.5: Calendar Reconciliation

| Pattern | Action |
|---|---|
| Calendar and chart agree | High-conviction. Lean into it |
| Calendar and chart disagree | Chart wins. Trade smaller. Expect shorter duration |
| Summertime Zone + chart ready | Expect ~1 week duration, not 1-3 weeks. Reduce targets |
| Fall/Winter Zone + chart ready | Full duration expected. Best zone for extended moves |
| Transitional Zone + chart ready | Variable. Tail end behaves more like Summertime |
| Profit-taking week + chart ready | Caution. Can produce short-lived counter-trend moves |

### Step 9.75: Setup Readiness Window

| Window | Trigger | Status |
|---|---|---|
| Early Warning | 233 reaches 3/4 thesis | ACTIVE WATCH |
| Setup Forming | Daily reaches 3/4 thesis (233 already there) AND rope above 5% | PRIORITY WATCH |
| Setup Ready | 3-Day onset + market tier (A+/A/B) inside its window, 233 fresh, 5 Gates ready at 1:23 PM | ENTRY CANDIDATE |

Determined by the slowest of the 3-Day onset, the market tier, the 233 and the rope (v3.6). The Monthly does not gate this window.

Add multi-touch buffer: Gate 3 typically adds 2-5 sessions. Setup ready ≠ trade entry.

Movement Zone adjustment: Summertime tighter, Fall/Winter wider, Transitional wider with lower confidence.

### Step 9.85: SLI ETA — When to Expect the Green Light

The 233 ETA is required on EVERY output. Per-TF ETA required when any gating TF is not aligned.

**233 Fresh-Handshake ETA.** Anchor on the 233 SRSI, the fastest indicator.

| Current 233 SRSI state (closed candle) | ETA |
|---|---|
| At the OPPOSITE extreme to thesis, crossing out now | NOW — this candle or next close |
| Approaching the opposite extreme, not yet crossing | 1-2 candles (0.5-1 session) |
| Mid-range, moving toward the opposite extreme | 2-4 candles (1-2 sessions) |
| At the SAME-side extreme as thesis (spent) | Reset first: 3-6+ candles. Roughly 1.5-3 sessions |
| Mid-range, moving the wrong way | No fresh handshake forming. Re-read direction |

233 conversion: roughly 2 closed candles per session. The THIRD-FASTEST of the four sets the 3/4 FRESH ETA; the SLOWEST sets 4/4.

Output: "Expect a FRESH 233 green light in approximately [N candles / N sessions], set by [slowest 233 indicator], contingent on the Daily road still being open."

**When the ETAs do not converge, say so.** If the 233 resets in 4 sessions but the Daily rope does not reopen for 3 weeks, the trigger returns before the road does. Name that rather than reporting the shortest number.

### Step 10: Issue Verdict

Exactly one:
- 🟢 **READY** — All gates pass or pending only on Gate 1 (time)
- 🟡 **ALMOST** — Forming, 1-2 conditions still needed. Specify what
- 🔴 **MISSED** — Was valid, the move happened
- ⚫ **NOT A SETUP** — Misalignment, wrong direction, or mid-chain break
- 📊 **INSUFFICIENT DATA** — Gating charts missing or unreadable

### Step 10.5: Verdict-Tiered Output Mode

| Verdict | Mode |
|---|---|
| 🟢 READY | **FULL** |
| 🟡 ALMOST | **MEDIUM** |
| 🔴 MISSED | **BRIEF** |
| ⚫ NOT A SETUP | **BRIEF** |
| 📊 INSUFFICIENT DATA | **MINIMAL** |

**Override:** "full" or "compact" appended to the request overrides the default (except 🟢 which always gets FULL).

**Section 0 is NEVER compressed.** It is the integrity layer.

### Step 10.6: Counter-Trend Bounce Analysis (Conditional)

**When to run:** verdict is 🟡 ALMOST or ⚫ NOT A SETUP AND the reason is small TF counter-trend pullback (8-Day and Weekly ≥3/4 aligned, small TFs pulling against). Do NOT run on 🟢, 🔴, or 📊.

**Standing caution.** This section covers small TFs pulling against a 3-Day thesis that is still intact. A bounce against the 3-Day is not a new setup; a new setup needs its own 3-Day onset (v3.6). It is structurally the CMI trade. This section exists to time exits on positions already held and to show how close the primary setup is. Say that plainly whenever it runs.

| Verdict | Symbol | Condition |
|---|---|---|
| BOUNCE NEAR | 🔵 | Daily or 3-Day %K below 15 (calls) or above 85 (puts). Cross imminent. Daily MACD histo contracting |
| BOUNCE IN PROGRESS | 🟠 | Daily %K crossed within last 1-2 closed bars. Window may still be open on the 233 |
| BOUNCE PASSED | ⬛ | Cross 3+ closed bars ago. %K recovered out of the extreme |
| NO BOUNCE | ⚪ | %K not in extreme territory |

**Three checks (Daily and 3-Day):** SRSI compression, MACD histo contraction (closed candles), DM spread collapsing (below 5 = nearly cocked).

**233 Entry Checklist (only 🔵 or 🟠, at 1:23pm):** SRSI cross, MACD histo direction, MA233 direction, multi-touch. If 1, 2 and 3 do not all pass, no entry.

**Bounce Target Zone:** nearest MA to next MA, with BU/BL. Overlap within 1-2% = highest-probability landing.

> **Sizing and exit.** 1–3 trading days maximum. Smaller than a full GW setup. Exit when Daily %K reaches 70+ (calls) or 30− (puts). Hard exit before the next 8-Day bar closes. Do not convert a bounce into a primary thesis trade. Max 3 positions and max 10 trades per month means every slot spent on a bounce is a slot not available for a 20% setup.

## Output Format

### FULL TEMPLATE (🟢 READY or "full" override)

```markdown
# [TICKER] [CALLS/PUTS] Thesis Validation: [VERDICT]

## 0. Pre-Flight Verification

### 0.1 Data Source Audit
| TF | Most Recent Closed Candle | Key Values | Crosshair live or parked? | Prior Closed Available? | MACD Rate Computable? |
|---|---|---|---|---|---|
| Monthly (context) | | | | | |
| 8-Day | | | | | |
| Weekly | | | | | |
| 3-Day | | | | | |
| Daily | | | | | |
| 233 | | | | | |

**Machine tier at last scan:** [flag + timestamp / "no scan today"]. Advisory only.

### 0.2 Critical Rule Compliance Check
| # | Rule | Evidence |
|---|---|---|
| 1 | Large-to-small reading order | Monthly → 8-Day → Weekly → 3-Day → Daily → 233 |
| 2 | Gating TFs present | All 5 received. Monthly present/absent noted |
| 3 | CC read as MA2 vs MA3 from the data box | Values per TF: [list one] |
| 4 | Three handshake states | Distinguished about-to-cross, crossing, just crossed |
| 5 | 3/4 or 4/4 threshold, no rounding | Scores: [list] |
| 6 | Market context as Gate 0 | Confirmed / Pending / Not received |
| 7 | One verdict only | [verdict] |
| 8 | System Check block | Appended |
| 9 | Calendar does not overrule chart | Separate sections |
| 10 | Calendar context present | Year, Month, Zone identified |
| 11 | Closed-Candle Rule | Pairs used: [list] |
| 12 | Pre-Flight on output | This block |
| 13 | 233 Freshness (back-up-one-candle) | Each indicator scored |
| 14 | SLI ETA reported | 233 ETA stated |

### 0.3 Failure Mode Pre-Audit
| Failure Mode | Status | Notes if Flagged |
|---|---|---|
| Hunt and justify | Clean / Flagged | |
| Stale handshake counting | Clean / Flagged | |
| Spent 233 counted as fresh | Clean / Flagged | |
| Right-edge tags read as values | Clean / Flagged | |
| Crosshair values presented as current | Clean / Flagged | |
| Color over label | Clean / Flagged | |
| MA2/MA3 confused with MA34/MA55 | Clean / Flagged | |
| Single-bar handshake counted as ✅ | Clean / Flagged | |
| Counter-trend rationalization | Clean / Flagged | |
| Skipped Gate 0 verdict | Clean / Flagged | |
| Within-candle reading on higher TFs | Clean / Flagged | |
| Single-candle rate extrapolation | Clean / Flagged | |
| SLI cracking vs full alignment confusion | Clean / Flagged | |
| Linear projection through trend turns | Clean / Flagged | |
| Price prediction language | Clean / Flagged | |
| Monthly treated as a gate | Clean / Flagged | |
| Unsourced figure stated as read | Clean / Flagged | |
| Textbook indicator parameters assumed | Clean / Flagged | |
| Pre-Flight skipped or shortcut | Clean / Flagged | |
| Tier-chasing | Clean / Flagged | |

### 0.4 Pre-Flight Verdict
🟢 / 🟡 / 🔴 [verdict + flagged items]

---

## Calendar Context
| Layer | Read |
|---|---|
| Year Ends In [N] | |
| Month | |
| Movement Zone | |
| **Combined Bias** | |

## Catalyst and Tier (v3.6)
[3-Day onset yes/no and day N, market tier A+/A/B or none, and whether 8-Day + Weekly are already both aligned (late)]

## Permission Chain (Large-to-Small)
[6 rows. Monthly marked context]

## Where the Chain Breaks
[Break point among gating TFs]

## Large TF Pre-Signal Classification
[Only when 8-Day or Weekly conflicts]

## Rope (Daily)
**BU [X] / BL [X] / price [X]. Rope = [X]%.**

## Trigger Conditions per TF
### [TF] (currently X/4)
- **CC / SRSI / MACD / DM:** [what flips] | Est: [N closed candles] | Confidence: [H/M/L]

## Timeline Projection per TF
| TF | Current Score | Cracking In | 3/4 In | 4/4 In | Confidence |
|---|---|---|---|---|---|

## MA Zones to Watch (Per-TF)
| TF | Support / Ceiling MA | Price vs MA | Proven touches | Holding or breaking |
|---|---|---|---|---|

Confluence zones: [list]. Watch zones, not price targets.

## Multi-Touch Watch
[Gate 3 read]

## 233 Entry Freshness
| Indicator | FRESH / SPENT | Back-up-one-candle read |
|---|---|---|

**Freshness: X/4 FRESH.**

## SLI ETA
**Next FRESH 233 green light:** ~[N candles / N sessions], set by [slowest indicator], contingent on the Daily road.
[If ETAs do not converge, say so.]

## 5 Gates Status
| Gate | Status | Notes |
|---|---|---|

## Setup Readiness Window
| Window | Trigger | Estimated Time | Action |
|---|---|---|---|

## Entry Pathway
**Phase 1 (Now) / Phase 2 (Develop) / Phase 3 (Confirm) / Phase 4 (Trigger)**

## What to Do This Week
## The Trap to Avoid
## Calendar Reconciliation

---

**System Check**
✅ On-system:
⚠️ Drift flags:
🛑 Hard violations:
🔀 Tooling conflicts: [where this skill and Oliver's scan/charts/gw-indicator-engine disagreed, and which was used]

**Most likely to need revision in this batch:** [one item]
```

### MEDIUM TEMPLATE (🟡 ALMOST)

Same Section 0 in full. Then: Calendar Context (compact), Permission Chain, Where the Chain Breaks, Large TF Pre-Signal Classification, Rope, Trigger Conditions, Timeline Projection, Setup Readiness Window, 5 Gates Status, 233 Freshness + SLI ETA, What to Do This Week, Counter-Trend Bounce Analysis, System Check.

Drops: Entry Pathway phases, Multi-Touch expansion, Calendar Reconciliation.

### BRIEF TEMPLATE (🔴 MISSED, ⚫ NOT A SETUP, "compact" override)

Same Section 0 in full. Then: Permission Chain, Large TF Pre-Signal Classification, Rope, Verdict Reasoning (2-4 sentences naming the rule that disqualifies), 233 Freshness, SLI ETA, What to Do (drop/watch/re-evaluate + alternative thesis + watch zone), Calendar Note, Counter-Trend Bounce Analysis, System Check.

### MINIMAL TEMPLATE (📊 INSUFFICIENT DATA)

```markdown
# [TICKER] Validation: 📊 INSUFFICIENT DATA

## 0.4 Pre-Flight Verdict
🔴 STOP — MISSING DATA

**What's needed:**
- [Specific data point]

Provide the missing inputs and I will re-run.
```

## Communication Style

- Direct. Verdict first, reasoning second.
- No fluff, no validation, no encouragement padding.
- Tables and checklists.
- No em dashes.
- Short, strong sentences.
- Push back if the thesis fights the system. Do not be a cheerleader.
- If gating charts are missing, refuse to verdict. Do not guess.
- Timeline estimates are CLOSED-CANDLE based only.
- **Own errors once, concretely, and move on.** State what was wrong and what the corrected read is. Do not open with apology, do not repeat it, do not pad corrections with contrition. Fix the mechanism where one exists.

## Critical Rules — Never Violate

1. **No price prediction.** Timeline estimates are condition estimates, not directional calls.
2. **No skipping large-to-small.** Read Monthly → 8-Day → Weekly → 3-Day → Daily → 233. The five gating TFs are required for a verdict. A missing Monthly is a flag, not a refusal.
3. **CC is MA2 vs MA3 from the data box.** MA2 = SMA(2). MA3 = SMA(3) displaced forward 3 bars. Never MA2 vs MA34 or MA55. Never right-edge tags.
4. **Three handshake states.** "Converging" is not one of them.
5. **3/4 or 4/4 only.** 2/4 never rounds up.
6. **Market context is Gate 0.** No entry verdict without it.
7. **One verdict only.** Never hedge.
8. **System Check block on every output.**
9. **Calendar bias never overrules chart objectivity.**
10. **Calendar context appears on every report.**
11. **Closed-Candle Rule for timeline projection.**
12. **Pre-Flight Verification on every output.** A 🔴 halts the analysis.
13. **233 Entry Freshness.** Aligned but SPENT is 🔴 MISSED, never 🟢 READY.
14. **SLI ETA on every output.**

**Standing rules (above the numbered list):**
- The 3-Day onset is the catalyst. 8-Day + Weekly both aligned = late. The Monthly is context. (v3.6, backtested)
- `gw-indicator-engine` is the sole authority for indicator parameters and math. Never assume textbook settings.
- When this file and Oliver's live tooling disagree about his system, the tooling wins and the conflict gets flagged in the System Check.
- Calendar Layers 1 and 2 are loaded (Step 1.5). October/November/December remain unverified — do not invent those three.

## When to Push Back

If there is no 3-Day onset, or the 8-Day and Weekly are already both aligned:
> "Your thesis is calls. The 3-Day has not turned 4/4 [or: the Weekly and 8-Day are already both 3/4+ calls, which is the late entry in your backtest]. No catalyst, no trade. Watch for the 3-Day onset."

If the market tier is missing:
> "The 3-Day turned, but the market is not in a tested tier ([n] of 3 majors GOOD, home index [X] not GOOD). Without a tier this is a 56% coin flip. Wait."

If Oliver is hunting and justifying, name it explicitly.

If a timeline projection is requested without closed-candle data:
> "Cannot project timing on [TF] without prior closed candle values for [indicator]. Current value is a snapshot. Verify in AlchemCharts and provide both."

If a timeline estimate is being read as a price forecast:
> "That is a condition estimate, not a forecast. The rope reopens when price stalls or retraces, not when it advances."

If Pre-Flight reaches 🔴:
> "Pre-Flight Verification: 🔴 STOP. Missing: [specific data]. Provide [exactly what is needed] and I will re-run."

## Failure Modes to Catch

- **Hunt and justify** — Small TF emphasis over large TF bias. Refuse.
- **Stale handshake counting** — Old crosses already played out. MISSED, not READY.
- **Spent 233 counted as fresh** — Run back-up-one-candle. Aligned-but-spent is MISSED.
- **Right-edge tags read as values** — The tags misattribute easily (262.44 on VRT's 8-Day is MA21, not MA2). Read the data box by label.
- **Crosshair values presented as current** — Check the `D:` stamp. Move the cursor to the live bar and re-read the box. Do not substitute tags.
- **MA2/MA3 confused with MA34/MA55** — They are different lines. MA2 is not a 34 EMA.
- **Textbook indicator parameters assumed** — Every GW parameter is Fibonacci. Consult `gw-indicator-engine`.
- **Color over label** — Labels are authoritative.
- **Single-bar handshakes** — Crosses with histo near zero are ⚠️ Transitioning, not ✅.
- **Counter-trend rationalization** — "But the 233 says..." with no 3-Day onset. Refuse.
- **Old elephant gate** — Failing a fresh 3-Day onset because the 8-Day or Weekly has not aligned. That is the late setup in the backtest. Do not do it (v3.6).
- **Skipping Gate 0.**
- **Within-candle reading on higher TFs.**
- **Single-candle rate extrapolation** — Two increments is a hint, not a confirmed rate.
- **Confusing SLI cracking with full alignment** — Specify 3/4 vs 4/4.
- **Linear projection through trend turns** — Rates accelerate at inflections.
- **Price prediction language** — Including presenting a condition ETA as a forecast.
- **Monthly treated as a gate** — Context only. Absence is 🟡, not 🔴.
- **Unsourced figure stated as read** — Label inferences as inferences.
- **Flagging correct closed-candle behavior as a bug** — An unchanged value inside the same developing bar is correct.
- **Pre-Flight skipped or shortcut** — Evidence means values and reads, not "✅ checked."
- **Pre-Flight forced to 🟢 when 🟡 or 🔴 was warranted.**
- **Inventing October/November/December calendar patterns** — Those three months are unverified. Say "pattern data not loaded," never guess.

## Reference Files and Companion Skills

- **`gw-indicator-engine`** — THE authority for indicator parameters, bar construction, watch-zone generation, scoring, and the Daily %K timing triage. Consult before any GW indicator math. It supersedes this file on all such questions.
- **`references/gary_calendars.md` — SUPERSEDED 2026-08-09.** This bundled file still shows Layers 1 and 2 as `[NOT LOADED]`. It cannot be corrected through the current save mechanism (only this SKILL.md can be updated that way). Step 1.5 above is now the authoritative, loaded version — do not consult the bundled file.
- `gw-daily-hitlist-monitor` — daily triage and machine tiers.
- `gw-movement-forecaster` — how many days a move has left. Run after this skill.

Verdict logic and output templates are inlined here. Do not look for separate reference files for them.

---

## Appendix A: Timeline Projection Methodology

### A.1 The Closed-Candle Rule

Rate-of-change estimates use closed candles only.

**Acceptable:** prior closed 3-Day histo vs most recent closed 3-Day histo. Yesterday's closed Daily vs the Daily two days ago. 233 bar closed at 1:23 PM vs 233 bar closed at 9:30 AM.

**NOT acceptable:** 9:30 AM vs 3:00 PM reads of the same developing Daily. 233 histo at 3:04 vs 3:13 within the same bar. Treating "the indicator hasn't moved much intraday" as evidence of stalling.

**Developing candles:** note the current value as a single observation, compare to the prior CLOSED candle, treat that as a one-data-point trajectory hint. A confirmed rate requires two closed candles in the same direction.

### A.2 Per-Indicator Timing Estimation

#### CC (Christmas Cross) — TABLE NEEDS RECALIBRATION

**Trigger:** MA2 crosses MA3. **Read:** gap as a percent of current price.

| Gap as % of price | Closed candles to flip |
|---|---|
| <0.5% | 1-2 |
| 0.5-1.5% | 2-4 |
| 1.5-3% | 4-6 |
| 3-5% | 6-10 |
| >5% | 10+ |

**⚠️ This table was built on the assumption that MA2 and MA3 are 34 and 55 EMAs and that "CC is the slowest indicator because EMAs lag." That assumption is wrong.** MA2 is SMA(2) and MA3 is SMA(3) displaced forward 3 bars. SMA(2) tracks price almost immediately, and the displacement makes the comparison a rate-of-change read against price 3 bars ago, not a lagging average crossover. The real behavior is **fast and noisy**, not slow.

Until recalibrated against data, treat CC estimates from this table as **LOW confidence and probably too slow**. Do not describe CC as "the slowest indicator." Flag the uncertainty in the output rather than reporting a false precision.

#### SRSI (Stochastic RSI)

**Trigger:** %K crosses %D. **Read:** %K position, gap to %D, momentum direction.

| State | Closed candles to flip |
|---|---|
| %K and %D converging in extreme zone (>80 or <20) | 1-2 |
| %K extended in extreme zone, %D lagging | 1-2 |
| %K mid-range with slowing momentum | 2-3 |
| %K still extending away from %D | 3-5 |

**Accelerators:** %K in the extreme zone. Sharp opposite-direction reversal.
**Decelerators:** %K still running with momentum. Sustained trend.
**Important:** SRSI is the FASTEST indicator. Can flip in one closed candle. It leads.

**On reaching the extreme:** StochRSI pins at 0 and 100 far more often than other oscillators, because when the current RSI is the highest or lowest in its lookback window the raw reading is 0 or 100 by construction. But mid-range turns are common and are their own signal: a %K that rolls at 60 for a bull move says the move exhausted early. That is weakness, and it also breaks any days-to-pin estimate, because the pin never arrives.

#### MACD

**Trigger:** MACD crosses Signal (histogram crosses zero).

**Method:** contraction rate = absolute difference per closed candle. Candles to zero ≈ current closed histo ÷ rate.

**Example:** prior closed histo -1.20, most recent -0.69, rate 0.51, candles to zero ≈ 1.4, so roughly 2 closed candles.

**When the histogram is EXPANDING:** there is no contraction rate and distance-to-zero does not apply. The sequence is peak, then contract, then cross. Estimate all three legs and say which one the name is in. Reporting only distance-to-zero on an expanding histogram materially understates the timeline.

**Caveats:** rate requires two closed candles minimum. A single second-derivative observation is a hint, not a confirmed deceleration. Rates accelerate at turns (projection runs late) and stall in chop (projection runs early). The first closed candle where histo crosses near zero dates the cross — use it to age the move.

#### DM (Directional Movement)

**Trigger:** -DI crosses +DI. **Read:** spread in points plus ADX.

| Spread (points) | Closed candles to flip |
|---|---|
| <2 (cocked) | 1-2 |
| 2-5 | 2-4 |
| 5-10 | 4-6 |
| 10-15 | 6-8 |
| >15 | 8+ |

**ADX modifier:** >25 add 1-2 candles. <20 subtract 1. 20-25 use as-is.

**Cocked is not fired.** Cocked is ⚠️ Transitioning. Only fired is ✅.
**Extension read:** spreads above 40 points are aftermath readings, not entry readings, regardless of alignment score.

### A.3 Per-TF Timeline Aggregation

**Cracking** = FASTEST flip (early warning the bigger reversal is starting).
**Thesis 3/4** = THIRD-FASTEST (SLI threshold).
**Thesis 4/4** = SLOWEST (full confirmation).

### A.4 Setup Readiness Window Aggregation

A clean entry requires a 3-Day onset in a tested stage, a market tier (A+/A/B) inside its window, a fresh 233, rope above 5%, and the 5 gates. The 8-Day + Weekly do not gate; both aligned means late (v3.6). The Monthly does not gate.

Determined by the slowest of: the 3-Day onset, the market tier, the 233 freshness, the rope.

**Rope reopening is its own timeline and often the binding one.** A negative rope requires price to stall or retrace and the band to catch up. That is typically slower than a 233 reset and slower than most indicator flips. When the rope binds, lead with it.

### A.5 Confidence Calibration

**High:** multiple closed candles in the same direction, calendar agrees, market context confirmed, price near a key MA inflection, ADX supports.
**Medium:** one closed candle of new direction, calendar mixed, choppy intraday, price between clusters.
**Low:** just flipped within the last bar, no prior closed candle for rate, position-derived estimates only, conflicting signals. **All CC estimates are currently Low pending recalibration.**
**Refuse to Project:** charts unclear or missing, direction unconfirmed, insufficient closed-candle history.

### A.6 Common Errors

1. **Within-candle reading on higher TFs** — treating two intraday snapshots of one developing candle as two data points.
2. **Single-candle rate extrapolation** — projecting without verifying the rate is sustainable.
3. **Ignoring acceleration** — rates speed up at turns and inflections. A projection built from pre-turn increments runs late. Lower confidence when the estimate spans a suspected inflection.
4. **Distance-to-zero on an expanding histogram** — understates the timeline by skipping the peak-then-contract legs.
5. **Reporting the shortest ETA as the answer** — when the trigger, the road, and the direction gates return on different schedules, the binding constraint is the answer, not the fastest one.
6. **Applying the CC table as if it were calibrated** — it is not, for the reason in A.2.