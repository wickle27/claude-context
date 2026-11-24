# Timeline Projection Methodology

This file defines how to estimate when an SLI condition will develop on each timeframe based on the current closed-candle indicator state. Use this to convert a chart read into a target entry window.

**Corrected 2026-08-09.** Two fixes: (1) the CC section called MA2/MA3 "EMAs" — they are SMA(2) and SMA(3) displaced forward 3 bars, not exponential; (2) the readiness-window exception clause referenced "a large TF (Monthly, Weekly, 3-Day)" as the group that makes a thesis suspect if misaligned — the current system defines the elephant/deciding layer as 8-Day + Weekly, with Monthly as context only and 3-Day as separate supporting evidence. Source: `gw-indicator-engine-SKILL.md`, `gw-directional-validator-SKILL.md` v3.5.

## The Closed-Candle Rule (Non-Negotiable)

Rate-of-change estimates use closed candles only. Never use intraday snapshots within the same developing higher-TF bar as two data points.

### Acceptable comparisons
- Prior closed 3-Day candle histo vs most recently closed 3-Day candle histo
- Yesterday's closed Daily histo vs the Daily candle that closed two days ago
- 233 bar that closed at 1:23 PM today vs 233 bar that closed at 9:30 AM today (if AlchemCharts treats these as two closed bars)

### NOT acceptable comparisons
- 9:30 AM intraday read of the developing Daily candle vs 3:00 PM intraday read of the same developing Daily candle. This is one candle, not two.
- 233 histo at 3:04 PM vs 233 histo at 3:13 PM within the same developing 233 bar. Same bar.
- Treating "the indicator hasn't moved much intraday" as evidence the trend is stalling. The bar is not done.

### Why this matters
Within-candle values fluctuate as price moves through the bar. The only definitive read is the close. Treating midday snapshots as sequential data points produces fake contraction signals or fake stalling signals. Both lead to wrong timing estimates.

### How to handle developing candles
- Note the CURRENT VALUE as a single observation
- Compare to the PRIOR CLOSED CANDLE'S VALUE
- That comparison is a one-data-point trajectory hint, not a confirmed rate
- A confirmed rate requires at least two closed candles in the same direction

## Per-Indicator Timing Estimation

### CC (Christmas Cross)

**Trigger:** MA2 crosses MA3 (or vice versa)

**Read:** Gap between MA2 and MA3 as a percent of current price

**Estimation table:**

| Gap as % of price | Closed candles to flip |
|---|---|
| <0.5% | 1-2 |
| 0.5-1.5% | 2-4 |
| 1.5-3% | 4-6 |
| 3-5% | 6-10 |
| >5% | 10+ |

**Accelerators:**
- Strong opposite-direction price moves widen the MA2/MA3 delta (both simple moving averages — MA2 = SMA(2), MA3 = SMA(3) displaced forward 3 bars — not EMAs) and pull MA2 toward MA3
- Slope divergence (MA2 turning while MA3 still moving in old direction)

**Decelerators:**
- Sideways price action keeps both EMAs in lockstep
- Parallel slopes

**Important:** CC is usually the SLOWEST indicator on any TF because EMAs lag. Do not expect CC to flip first. Use it as a confirmation indicator, not a leading one.

### SRSI (Stochastic RSI)

**Trigger:** %K crosses %D

**Read:** %K position in the 0-100 range, gap to %D, momentum direction

**Estimation table:**

| State | Closed candles to flip |
|---|---|
| %K and %D converging in extreme zone (>80 or <20) | 1-2 |
| %K extended in extreme zone, %D following but lagging | 1-2 |
| %K mid-range with slowing momentum | 2-3 |
| %K still extending away from %D | 3-5 |

**Accelerators:**
- %K in extreme zone (above 80 for bearish flip, below 20 for bullish flip)
- Sharp opposite-direction price reversal

**Decelerators:**
- %K still climbing or falling with momentum
- Sustained price trend in same direction

**Important:** SRSI is usually the FASTEST indicator. Can flip in 1 closed candle. Watch it as the leading edge of a TF flip.

### MACD (The Critical Timing Indicator)

**Trigger:** MACD crosses Signal (histogram crosses zero)

**Read:** Histogram value AND closed-candle to closed-candle rate of change

**Estimation method:**

1. Identify prior closed candle's histo value
2. Identify most recently closed candle's histo value
3. Calculate contraction rate = absolute difference per candle
4. Closed candles to zero ≈ current closed histo value / contraction rate

**Example:**
- Prior closed 3-Day histo: -1.20
- Most recently closed 3-Day histo: -0.69
- Contraction rate: 0.51 per closed candle
- Current value: -0.69
- Candles to zero: 0.69 / 0.51 ≈ 1.4
- Estimated MACD cross: roughly 2 closed 3-Day candles away (6 trading days on 3-Day chart)

**Accelerators:**
- Sharp opposite-direction price moves
- Histogram acceleration (rate increasing closed candle over closed candle)
- Approaching key EMA levels that may cause sharp reversal

**Decelerators:**
- Choppy price action
- Histogram deceleration over recent closed candles
- Strong trend continuation pressure

**Critical caveats:**
- Rate of change requires AT LEAST TWO closed candle comparisons. One closed candle's histo value alone is not enough.
- Rates often accelerate at trend turns. Linear projection can underestimate.
- Rates can also stall. Linear projection can overestimate.
- Single-bar histo near zero is "currently crossing," not "about to cross."

### DM (Directional Movement)

**Trigger:** -DI crosses +DI (or vice versa)

**Read:** Spread between +DI and -DI in points, plus ADX strength

**Estimation table:**

| Spread (points) | Closed candles to flip |
|---|---|
| <2 (cocked) | 1-2 |
| 2-5 | 2-4 |
| 5-10 | 4-6 |
| 10-15 | 6-8 |
| >15 | 8+ |

**ADX modifier:**
- ADX >25 (strong trend): add 1-2 candles to the estimate
- ADX <20 (weak trend): subtract 1 candle from the estimate
- ADX 20-25: use table as-is

**Accelerators:**
- Strong opposite-direction price thrust
- ADX dropping (trend weakening)

**Decelerators:**
- Strong sustained ADX
- Continued directional price pressure

**Important:** Cocked is not fired. Cocked counts as ⚠️ Transitioning in scoring. Only fired counts as ✅ Aligned.

## Per-TF Timeline Aggregation

For each timeframe currently misaligned with thesis, produce three time estimates:

### "Cracking" Time
When does the TF drop below 3/4 aligned with its CURRENT direction (which is counter to thesis)?
- Time = FASTEST indicator flip
- Use this for: early warning that bigger-picture reversal is starting

### "Thesis 3/4 Aligned" Time
When does the TF reach 3/4 aligned with the THESIS?
- Time = THIRD-FASTEST indicator flip
- Use this for: SLI threshold confirmation for the thesis

### "Thesis 4/4 Aligned" Time
When does the TF reach full 4/4 alignment with the thesis?
- Time = SLOWEST indicator flip
- Use this for: full confidence confirmation

### Required Output per TF

| TF | Current Score | Cracking In | 3/4 Aligned In | 4/4 Aligned In | Confidence |
|---|---|---|---|---|---|
| Monthly | X/4 | N candles | M candles | P candles | High / Med / Low |

## Setup Readiness Window Aggregation

A clean entry requires all six TFs at 3/4 or 4/4 aligned with thesis, plus market context, plus the 5 gates.

### Three Readiness Windows

**Early Warning Window**
- Smallest TF (233) reaches 3/4 thesis
- Watch list status: ACTIVE
- Action: monitor closely, set alerts

**Setup Forming Window**
- Daily reaches 3/4 thesis (with 233 already there)
- Watch list status: PRIORITY
- Action: check market context, prepare to verify

**Setup Ready Window**
- All six TFs at 3/4+ thesis aligned
- 5 Gates ready to check at 1:23 PM
- Watch list status: ENTRY CANDIDATE
- Action: run full 5 Gate verification on next 1:23 PM check

### Aggregation Logic

The Setup Ready window is determined by the SLOWEST TF that still needs to flip. Usually this is the Daily or 3-Day (the small TFs that are bouncing in counter-direction).

Exception: if the elephant (8-Day or Weekly) is the misaligned one, the entire thesis is suspect. See Step 1 of the verdict tree (Wrong Direction Check).

## Confidence Calibration

### High Confidence in Timeline (tight window)
- Multiple closed candles showing same direction of indicator movement
- Calendar context agrees with direction
- Market context already confirmed
- Price near key EMA inflection levels
- ADX or trend strength supporting the move

### Medium Confidence (wider window)
- Only one closed candle of new direction so far
- Calendar mixed or neutral
- Choppy intraday price action
- Price between EMA clusters

### Low Confidence (wide range, flag uncertainty)
- Indicators just flipped within last bar
- No prior closed candle to compare against for rate
- Conflicting signals across indicators

### Refuse to Project
- Charts unclear or missing
- Direction not yet confirmed by even one closed candle
- Asked to project on Monthly or Weekly with insufficient closed-candle history

## Common Errors

### 1. Within-Candle Reading on Higher TFs
Treating 9:30 AM and 3:00 PM snapshots of the same developing higher-TF candle as two data points. They are not. Use closed candles only.

### 2. Single-Candle Rate Extrapolation
Saying "histo dropped 0.5 in one candle, so in 4 candles it will cross zero" without verifying the rate is sustainable across multiple closed candles.

### 3. Ignoring Acceleration
At trend turns, contraction rates often accelerate. Linear projection underestimates speed.

### 4. Ignoring Deceleration
When a setup is "almost ready" for many sessions without crossing, indicator momentum is decelerating. Linear projection overestimates speed.

### 5. Confusing SLI Cracking with Full Alignment
"3-Day might turn bearish in 2 candles" can mean either (a) SLI cracks to 3/4 for puts, or (b) full 4/4 bear. These are different timelines. Always specify which.

### 6. Projecting Beyond the Data
Estimating timelines on TFs with too few closed bars visible in the chart, or where data box is unreadable. Refuse to project.

### 7. Ignoring Multi-Touch Requirement
Even if SLI develops, Gate 3 (multi-touch) may delay entry. Setup ready ≠ trade entry. Multi-touch usually adds 2-5 sessions to the entry timeline.

## Application Notes

### Calendar Reconciliation
The timeline must be reconciled with movement zone expectations:
- Fall/Winter Zone: Indicator setups have more room to develop. Wider timeline windows acceptable.
- Summertime Zone: Setups happen faster but shorter duration. Tighten windows but expect shorter holds.
- Transitional Zone: Variable. Wider windows with lower confidence.

### Acceleration Watch
After two closed candles of contraction in the same direction, watch for acceleration in the THIRD closed candle. Acceleration is the leading edge of a real trend turn. Deceleration in the third closed candle suggests a fake-out.

### Refresh Discipline
Recompute timelines after each closed candle on the relevant TF. Do NOT extrapolate yesterday's timeline forward without refresh.
