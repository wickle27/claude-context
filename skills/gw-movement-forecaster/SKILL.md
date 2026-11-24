---
name: "gw-movement-forecaster"
description: "Estimates how many trading days a directional move has remaining. Standalone companion to gw-directional-validator. Trigger when Oliver says \"does this have legs\", \"how many days will this move last\", \"will this continue\", \"how long\", \"is there momentum here\", or uploads charts with a directional thesis and wants a short-term duration estimate. Reads SRSI position, MACD histogram size, and DM spread to estimate when lower TF momentum exhausts AND when larger TF structure pushes back. Outputs top-line verdict (YES + day range or LIKELY FLAT), a per-TF momentum table, and what ends the move. Short-term planning tool, not a GW entry signal. Run after gw-directional-validator when you want to know how long the move has."
---

---
name: gw-movement-forecaster
metadata:
  version: 1.3
  last_updated: 2026-08-09
  status: active
  changes: Added Companion Skills section naming gw-indicator-engine as the authority this file implicitly relies on for indicator behavior, matching the citation pattern in gw-daily-hitlist-monitor and gw-directional-validator. No estimation logic changed.
---

# GW Movement Forecaster (v1.3)

**v1.3 (2026-08-09):** Companion Skills section added for consistency with the rest of the GW skill family — this file reads SRSI/MACD/DM state without ever citing `gw-indicator-engine` as the parameter authority, unlike the other three GW skills. No trading logic changed.

**v1.2 (2026-07-18):** Daily Tripwire integration. When the machine's Daily Freshness Tier at last scan is 🔴 SPENT, the output leads with that state before the duration estimate — remaining-move estimates on a spent Daily are rearview by definition. No estimation logic changed.

## Purpose

Answer one question: **If I take this trade, how many trading days does the move run?**

This is a short-term planning tool. It identifies momentum regardless of full SLI chain alignment. It does NOT replace the gw-directional-validator. It runs after it — or standalone when Oliver has a directional thesis and wants to know if there are legs.

The larger TF chain can be counter to the thesis. That is not a blocker here. It is noted as a ceiling.

## When to Trigger

- "Does this have legs?"
- "How many days will this move last?"
- "Will this continue?"
- "How long does this run?"
- "Is there momentum here?"
- Chart upload + directional thesis + any duration question

## Required Inputs

1. Direction (calls or puts)
2. At minimum the lower 3 TFs: 3-Day, Daily, 233
3. All 6 TFs preferred for accurate ceiling estimate
4. If fewer than 3 lower TFs provided: ask for them before proceeding

---

## The Two Clocks

Every move is governed by two clocks running simultaneously. The shorter clock determines the effective window.

**Clock 1 — Momentum Exhaustion**
How long before the LOWER TFs (233, Daily, 3-Day) run out of directional steam.
- Driven by SRSI position (near extreme = near exhaustion)
- Driven by MACD histogram size and contraction rate
- Driven by DM spread (narrowing = weakening momentum)

**Clock 2 — Larger TF Pushback**
How long before the UPPER TFs (Weekly, 8-Day, Monthly) going OPPOSITE direction reassert and kill the move.
- Driven by counter-TF MACD histogram size and direction
- Driven by counter-TF SRSI urgency
- Driven by counter-TF DM spread and strength

**Effective Window = shorter of the two clocks.**

---

## Workflow

### Pre-Flight (Lightweight)

Confirm three things before analysis:

1. Direction stated by Oliver (calls or puts)
2. TFs received — list which are visible, flag any missing
3. Closed-candle status — identify which bars are closed vs developing. Rate-of-change estimates use closed candles only. Developing bars are noted as snapshots.
4. Machine tier at last scan, if a scan ran today (hitlist sheet Scan Flag column). Advisory only. If the tier is 🔴 SPENT, the Verdict section must lead with the spent warning.

No full 12-rule compliance check. This is a planning tool, not a gate-keeper.

---

### Step 1: Read Each TF for Momentum State

For each available TF extract:
- CC: MA2 vs MA3 — directional context only, not a gate
- SRSI: %K position (0-100) and whether %K is above or below %D
- MACD: histogram sign, size, and direction closed candle to closed candle
- DM: +DI vs -DI spread in points, which is dominant

**Parameter note:** MA2, MA3, SRSI, MACD, and DM here use the solved Fibonacci parameters in `gw-indicator-engine` (SMA(2)/displaced SMA(3), RSI13→Stoch21→%K SMA3/%D SMA5, MACD 8/21/5, DMI period 5) — never textbook defaults. This file describes momentum *behavior* (state, direction, rate), not the parameter values themselves; consult the engine for those.

Label each TF:
- **WITH thesis** — indicators aligned with Oliver's direction
- **COUNTER thesis** — indicators aligned opposite to Oliver's direction
- **MIXED** — indicators split

---

### Step 2: Clock 1 — Estimate Momentum Remaining (Lower TFs)

Apply to each LOWER TF (233, Daily, 3-Day) that is WITH thesis.

#### SRSI Position → Bars Remaining

| SRSI State | Bars Remaining |
|---|---|
| Just crossed, %K mid-range (40-60) | 3-5 bars |
| Extended zone (60-75 bull / 25-40 bear) | 2-4 bars |
| Entering extreme (75-85 bull / 15-25 bear) | 1-3 bars |
| Deep extreme (85-90 bull / 10-15 bear) | 1-2 bars |
| At extreme (>90 bull / <10 bear) | 0-1 bars |
| In extreme, stalling or rolling back | 0 bars — exhausting |

#### MACD Histogram → Modifier

| Histo State | Adjustment |
|---|---|
| Small and growing (early cross, fresh momentum) | Add 2-3 bars |
| Moderate and stable | Neutral |
| Large and stable | Add 1 bar |
| Contracting closed candle over closed candle | Subtract 1-2 bars |
| Near zero (<0.25 absolute) | Subtract 2 bars — stall imminent |

Rate of contraction requires at least TWO closed candles in same direction. If only one closed candle available, note confidence as LOW and widen the range.

#### DM Spread → Confirmation or Subtraction

| DM State | Adjustment |
|---|---|
| Wide (>15 pts), trending with thesis | Add 1 bar |
| Moderate (8-15 pts) | Neutral |
| Narrow (2-8 pts) | Subtract 1 bar |
| Cocked — about to fire with thesis | Add 1 bar |
| Fired against thesis | Subtract 2 bars |

#### Bars to Trading Days Conversion

| TF | Trading Days per Bar |
|---|---|
| Monthly | 20-22 days |
| 8-Day | 8 days |
| Weekly | 5 days |
| 3-Day | 3 days |
| Daily | 1 day |
| 233-min | 0.5 days (roughly 2 bars per session) |

#### Clock 1 Result (corrected aggregation — days, not bars)

1. For EACH lower TF aligned with thesis, compute its bars-remaining estimate (SRSI base + MACD and DM modifiers).
2. Convert EACH TF's estimate to trading days using the conversion table (e.g., 2 bars on the 233 = 1 day; 3 bars on the Daily = 3 days; 2 bars on the 3-Day = 6 days).
3. Take the LOWEST value **in trading days** across those TFs. That TF is the momentum bottleneck.
4. Report which TF and which indicator set the bottleneck.

Do NOT take the minimum in bars across TFs — bars are not comparable across timeframes and the minimum-bars TF is often not the minimum-days TF.

---

### Step 3: Clock 2 — Estimate Larger TF Pushback (Upper TFs)

For each UPPER TF (Monthly, 8-Day, Weekly) going COUNTER to thesis:

#### Counter-TF MACD Histo + DM → Pushback Timing

| Histo State | DM State | Pushback Timing |
|---|---|---|
| Large, growing against thesis | Wide, fired against | NEAR TERM: 2-5 trading days |
| Large, stable | Moderate | MEDIUM: 5-10 days |
| Moderate, contracting | Moderate | EXTENDED: 8-15 days |
| Small, contracting toward zero | Narrowing | LATE: 10-20 days |
| Near zero or crossed with thesis | Any | MINIMAL — counter TF weakening, not near-term threat |

#### Counter-TF SRSI → Pushback Urgency Modifier

| Counter-TF SRSI | Effect |
|---|---|
| In extreme zone (>85 or <15) | Reduce pushback urgency — counter trend overstretched |
| Mid-range, moving toward extreme | Standard timing — use table as-is |
| Just crossed counter direction from mid-range | Increase urgency — fresh counter momentum |

#### Clock 2 Result
Take the SHORTEST pushback timing across all counter-direction upper TFs. This is the Larger TF Pushback estimate.

---

### Step 4: Determine the Effective Window

Compare both clocks. The shorter one is the effective window.

| Outcome | What It Means |
|---|---|
| Clock 1 shorter | Move runs out of small-TF steam before larger structure fights back. Exit signal: lower TF exhaustion (SRSI rolling, MACD histo contracting). |
| Clock 2 shorter | Larger structure reasserts before small TFs exhaust. Exit signal: upper counter-TF indicators firing. |
| Both equal | Squeeze scenario. High urgency to take first profits immediately. |

---

### Step 5: Flat Diagnosis

Issue LIKELY FLAT (or MOVE LIKELY OVER) when:

| Condition | Result |
|---|---|
| Lower TFs mixed — half with thesis, half counter | LIKELY FLAT — no directional edge |
| ALL lower TFs COUNTER to thesis | NOT A MOVE in the thesis direction — no Clock 1 exists. State this plainly and point Oliver back to gw-directional-validator; the thesis itself is in question, not the duration. |
| All lower TFs: SRSI 40-60, MACD histo near zero, DM spread <3 | LIKELY FLAT — no momentum present |
| Clock 2 within 1-2 days AND Clock 1 shows minimal momentum | LIKELY FLAT — larger structure already winning |
| Lower TFs at extreme with MACD histo contracting | MOVE LIKELY OVER — exhaustion territory, not entry |

---

### Step 6: Apply Calendar Context

Do not multiply estimates. Adjust where in the range to target profits.

| Movement Zone | Dates | Direction |
|---|---|---|
| Summertime | May 1 - Oct 1 | Target SHORTER end of the window. Moves stall sooner. |
| Transitional | Jan 1 - May 1 | Use MIDDLE of the range. Variable pace. |
| Fall/Winter | Oct 1 - Jan 1 | Target LONGER end of the range. Moves have follow-through. |

---

### Step 7: Output Format

Use this exact structure every time:

```
# [TICKER] [CALLS/PUTS] Movement Forecast

## Pre-Flight
- Direction: [Calls / Puts]
- TFs received: [List]
- Missing TFs: [List or None — if missing lower TFs, request before proceeding]
- Closed bars: [Daily closed Y/N, 233 closed Y/N, others developing]

---

## Verdict
[If machine tier at last scan was 🔴 SPENT: lead with "Daily is SPENT per today's scan — this estimate is rearview by definition. Wait for the next reset." then the verdict line.]
[🟢 YES — X to Y trading days of legs]
[🟡 LIMITED — X to Y trading days, ceiling risk at approximately Day X]
[🔴 LIKELY FLAT — one sentence reason]
[⚫ MOVE LIKELY OVER — lower TFs showing exhaustion]

## Movement Window

| Clock | Estimate | What Drives It |
|---|---|---|
| Clock 1 — Momentum Exhaustion | X trading days | [Which TF / which indicator runs out first, in days] |
| Clock 2 — Larger TF Pushback | Y trading days | [Which counter-TF reasserts and when] |
| **Effective Window** | **[shorter] trading days** | **[What ends the move]** |

## What Ends the Move
[One to two sentences. Name the specific indicator on the specific TF that ends the move first, and what signal to watch for as the exit warning.]

## Per-TF Momentum Breakdown

| TF | vs Thesis | SRSI State | MACD Histo | DM State | Est. Bars | Est. Days | Role |
|---|---|---|---|---|---|---|---|
| Monthly | Counter/With | [state] | [size + direction] | [state] | — | — | [Role] |
| 8-Day | | | | | | | |
| Weekly | | | | | | | |
| 3-Day | | | | | X bars | Y days | |
| Daily | | | | | X bars | Y days | |
| 233 | | | | | X bars | Y days | |

**Role legend:**
- DRIVES — primary momentum source, leading the move
- SUPPORTS — aligned and confirming, not primary driver
- NEUTRAL — mixed signals, not adding or subtracting
- CEILING — counter-direction, will eventually stop the move
- REVERSAL RISK — counter-direction AND pushback is near-term

## Calendar Note
[Zone name. One sentence: take profits at early / middle / late end of the range.]

---
**System Note:** This is a short-term planning tool. Not a GW entry signal. Full SLI chain alignment is not required. Larger TF counter-direction is a ceiling, not a trade blocker. Use alongside gw-directional-validator, not instead of it.
```

---

## Closed-Candle Rule (Applies Here)

Rate-of-change estimates for MACD histogram use closed candles only. Do not compare two intraday snapshots of the same developing bar. If only one closed bar is available for a TF, note confidence as LOW and widen the day range by 1-2 days.

## Common Errors to Avoid

1. **MACD histo size vs direction confusion.** Size predicts how long the trend lasts. Direction (positive or negative) tells you which way it runs.
2. **Ignoring SRSI exhaustion.** A 3-Day with %K at 92 has almost no bars left regardless of other signals.
3. **Over-weighting Monthly pushback.** Monthly being counter is not a same-week threat unless the histo is large AND SRSI is mid-range and moving with force.
4. **Issuing day estimates without rate data.** If two closed candles are not available for MACD rate, mark confidence LOW and widen the range.
5. **Forgetting the Calendar modifier.** In Summertime Zone, take profits at the shorter end of the window.
6. **Price prediction.** Never say "price will reach X." Say "this TF has approximately Y bars of momentum before exhaustion."
7. **Running this without direction from Oliver.** Always require a stated thesis before proceeding. Do not infer direction from chart momentum alone.
8. **Taking the Clock 1 minimum in bars instead of days.** Convert each TF to trading days first. Bars are not comparable across timeframes.

## Companion Skills

- **`gw-indicator-engine`** — authority for all indicator parameters (MA ladder, SRSI, MACD, DM settings) and bar construction. This file describes momentum state and rate, not parameter values; consult the engine for those.
- `gw-directional-validator` — decides whether a setup is real. Run this forecaster after the validator, not instead of it.
- `gw-daily-hitlist-monitor` — supplies the Daily Freshness Tier used as advisory input in Pre-Flight step 4.

