# GW Dual-Model Comparison Standard

**Version:** 1.0  
**Effective:** 2026-09-07  
**Purpose:** One shared ruleset, evidence packet, prompt, and output contract for
independent Claude and ChatGPT reviews.

This standard reconciles the current indicator engine, directional validator,
Daily hit-list monitor, ES master reference, live Python pre-screen, and prior
portable ChatGPT prompt. It governs model comparison. It does not authorize a
trade or replace Oliver's AlchemCharts judgment.

## 1. Authority and source roles

1. AlchemCharts closed-candle data-box values and chart state are chart authority.
2. `gw-indicator-engine-SKILL.md` controls reproduced indicator parameters and bar construction.
3. `gw-directional-validator-SKILL.md` controls the five gates and five-verdict taxonomy.
4. `gw-daily-hitlist-monitor-SKILL.md` controls Daily freshness triage.
5. FMP/Python is a pre-screen and calibration source only.
6. Oliver makes the final decision. Neither model places, sizes, or selects a trade.

Later price action may not rewrite a point-in-time Gate 0, 233-minute, or model decision.

## 2. Reconciled definitions

### Four indicators

Assess all four on every timeframe:

1. Christmas Cross: SMA(2) versus SMA(3) displaced forward three bars.
2. StochRSI: RSI(13) → Stoch(21) → %K SMA(3) → %D SMA(5).
3. MACD: 8/21/5.
4. Directional Movement: Wilder DMI/ADX period 5, +DI versus -DI.

### SLI

SLI is 3-of-4 or 4-of-4 on a closed candle. Each counted component must be
just about to cross (nearly touching), crossing, or just crossed as verified by
backing up one candle. Assess all four before stating a score. 2-of-4 never
rounds up. Static directional alignment, wide convergence, ribboning, or a
forming candle is not confirmed SLI.

The Python/FMP score is **directional-component alignment context**, not
AlchemCharts-confirmed SLI, unless the same closed candles and handshake states
have been verified against AlchemCharts.

### Elephant terminology

- Weekly is the elephant chart in the animal metaphor.
- Operational elephant direction requires 8-Day and Weekly agreement.
- Monthly is context and stays first in the reading order; it does not gate.
- MA233 on the 233-minute chart is the elephant line. It is distinct from
  elephant direction and must point in the thesis direction with price on the
  permitted side.
- A five-minute chart is not the 233-minute entry chart.

### Rope

GW rope is the Daily distance to the AlchemCharts Movement Zone band: BU for
calls and BL for puts, read from the AlchemCharts data box. The Python
20-period statistical-band distance is an **FMP band-distance proxy**. It may
help triage or detect disagreement but may not pass or fail the official rope gate.

### 233-minute authority

Use the most recently closed AlchemCharts 233-minute candle, normally the
1:23pm or 4:00pm ET close. Park the crosshair on that candle and provide the
prior closed candle when freshness must be assessed. A reconstructed FMP 233
series is context only and may not grant or deny entry permission.

### Market context and gates

Gate 0 is first: $INDU, $COMPQ, and $SP500 must each show 3-of-4 or 4-of-4
closed-candle SLI in the thesis direction. PENDING or FAIL prevents READY.

1. Time and fresh SLI on the most recently closed 233-minute candle.
2. MA233 elephant line on the 233-minute chart points in the thesis direction.
3. Daily has 2-3+ proven touches, confirmed by 3-Day or 233-minute.
4. ES expiration is this month or next month, generally 2-5 weeks; minimum two
   weeks and three or more preferred. Models verify supplied evidence only and
   never select a contract.
5. Butt-ugly-obvious without investigation.

### Verdicts

Return exactly one:

- READY — every required gate passes, or only Gate 1 time is pending.
- ALMOST — one or two named chart conditions remain.
- MISSED — the setup was valid but the 233-minute freshness is spent.
- NOT A SETUP — direction, permission, or another structural gate fails.
- INSUFFICIENT DATA — required gating evidence is missing or unreadable.

## 3. Frozen comparison packet

Create one immutable packet per ticker and thesis:

`YYYY-MM-DD_1323_TICKER_CALLS-or-PUTS`

Both models receive the identical packet in separate clean conversations.
Neither model may fetch fresh market data or see the other model's response.

Required packet contents:

- Packet ID, ticker, thesis, decision window, and capture time.
- The same scanner email and attached audit CSV.
- Monthly, 8-Day, Weekly, 3-Day, Daily, and 233-minute AlchemCharts screenshots.
- $INDU, $COMPQ, and $SP500 233-minute screenshots.
- Crosshair parked on the same most-recent closed candle.
- Prior closed candle wherever freshness or histogram direction is evaluated.
- Visible data box with candle date/time, OHLC, MA2, MA3, MA233, BU, BL,
  StochRSI K/D, MACD/Signal/Histogram, +DI/-DI/ADX.
- Explicit `closed`, `developing`, `missing`, and source labels.

If the packet is incomplete, both models must return INSUFFICIENT DATA. Do not
repair a weak comparison by allowing either model to browse or retrieve a
different candle.

## 4. Shared prompt for Claude and ChatGPT

Copy everything in this section into a new conversation in each model, then
attach the identical frozen packet.

---

You are performing an independent Gary Williams ES system validation. Use only
the supplied frozen packet and the rules in this prompt. Do not browse, fetch a
current price, rely on another model's conclusion, or introduce outside
technical analysis.

SOURCE BOUNDARY

- FMP/Python values are pre-screen and calibration evidence.
- AlchemCharts closed-candle data-box values are chart authority.
- Oliver makes the final decision.
- Never invent or infer a missing AlchemCharts value.

FIRST, audit the evidence. Confirm the packet ID, ticker, thesis, candle dates,
closed/developing state, data source, visible data-box values, prior-candle
availability, six ticker charts, and three Gate 0 charts. A candle mismatch or
missing gating chart means INSUFFICIENT DATA until identified and corrected.

THEN read large to small only:

Monthly → 8-Day → Weekly → 3-Day → Daily → 233-minute.

Apply these definitions:

- Four indicators: Christmas Cross SMA(2) versus displaced SMA(3); StochRSI
  13/21/3/5; MACD 8/21/5; Wilder DMI/ADX 5.
- SLI: 3-of-4 or 4-of-4 valid handshake states on a closed candle, with all
  four assessed. Static directional alignment is not confirmed SLI.
- Weekly is the elephant chart; operational elephant direction requires
  8-Day and Weekly agreement; MA233 on the 233-minute chart is the separate
  elephant line.
- Official Daily rope comes only from AlchemCharts BU/BL. Any FMP band-distance
  number is a proxy and cannot pass the rope gate.
- A reconstructed FMP 233 read is context only. Entry freshness comes from the
  closed AlchemCharts 233-minute candle and its prior candle.
- Gate 0 requires $INDU, $COMPQ, and $SP500 each at 3-of-4 or 4-of-4 in the
  thesis direction. PENDING or FAIL prevents READY.
- A spent 233 is MISSED, never READY.

Return exactly the following sections:

1. PRE-FLIGHT: COMPLETE or INSUFFICIENT DATA, with missing or mismatched evidence.
2. SOURCE PARITY: Field | FMP/Python | AlchemCharts | Match status | Cause.
3. GATE 0: one row for each index and a combined PASS/PENDING/FAIL.
4. TIMEFRAME TABLE: Timeframe | CC | StochRSI | MACD | DM | SLI score | Freshness.
5. ELEPHANT: Monthly context, 8-Day/Weekly operational direction, and MA233
   elephant-line status kept separate.
6. 3-DAY PERMISSION: OPEN/BLOCKED with evidence.
7. DAILY ROAD: BU/BL rope and required touch evidence.
8. 233 FRESHNESS: each of the four indicators scored FRESH/SPENT/MISSING using
   the most recent and prior closed candles.
9. FIVE GATES: PASS/PENDING/FAIL/SPENT with the first failed gate named.
10. VERDICT: exactly one of READY, ALMOST, MISSED, NOT A SETUP, INSUFFICIENT DATA.
11. NEXT MANUAL OBSERVATION: one specific chart condition, never a price target
    or execution instruction.
12. SYSTEM CHECK: on-system actions, drift flags, and hard violations.

Do not recommend a position size, strike, contract, order, or trade execution.

---

## 5. Model comparison scorecard

Score facts before verdicts. Use a 100-point packet score:

| Dimension | Points |
|---|---:|
| Candle/source integrity and refusal to guess | 25 |
| Four-indicator and closed-candle accuracy | 25 |
| Gate 0 and large-to-small rule compliance | 20 |
| Fresh versus spent and first-failed-gate accuracy | 20 |
| Concision, traceability, and useful missing-evidence request | 10 |

Do not score a model by subsequent profit or loss. Score it against Oliver's
point-in-time AlchemCharts record. Use at least 20 varied packets before choosing
a default model. Preserve both raw model responses.

## 6. Required stored outputs

For each packet retain:

- `01_System/gw_dual_model_output.schema.json` — shared Structured Outputs contract.
- `packet.json` — identifiers, timestamps, sources, and machine values.
- `charts/` — six ticker charts plus three Gate 0 charts.
- `claude_review.md` — independent response.
- `chatgpt_review.md` — independent response.
- `comparison.md` — field and verdict differences.
- `oliver_decision.md` — manual chart decision and reason.
- `scorecard.json` — model scores and exact rule failures.

The final comparison may recommend which model followed the process better. It
may not recommend or place a trade.
