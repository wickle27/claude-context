# Indicator Reading Procedures (AlchemCharts / QuantShare)

**Corrected 2026-08-09.** This file had four errors matching the class of
mistake already fixed in `gw_validator_prompt_chatgpt.md` and the skills:
(1) the whole MA ladder (MA21/34/55/233) was labeled "EMA" — they are
simple moving averages; (2) MA3's forward-3-bar displacement was missing
everywhere it appears; (3) "Common Misreads to Avoid" #1 stated MA2/MA3 in
the CC pane are "the same EMAs (34 and 55)" as the price-pane lines — this
is the exact debunked belief the current system corrects: MA2 = SMA(2) and
MA3 = displaced SMA(3) are separate objects from MA34/MA55, not a
different-colored render of them; (4) the Elephant Read section didn't
distinguish the elephant LINE (MA233, used for Gate 2 on the 233-min
chart) from elephant DIRECTION (8-Day + Weekly CC alignment, used for
structural bias). Fixes sourced from `gw-indicator-engine` (current
parameter authority) and `gw-directional-validator` v3.5.

## Data Box Field Reference

Each AlchemCharts panel has a data box in the top-left with values for the current bar. Read these as ground truth — they are more reliable than visual interpretation.

### Standard fields:
- **N** — Net change
- **O / H / L / C** — Open, High, Low, Close
- **# B/D** — Buy/Down ratio
- **MA2** — SMA(2) (red line in CC indicator pane)
- **MA3** — SMA(3), **displaced forward 3 bars** (green line in CC indicator pane). This displacement is why it never solved as a plain N-period average — always read the value, never estimate visually.
- **MA21** — 21 SMA (simple, not exponential)
- **MA34** — 34 SMA (dodger blue on price pane, simple, not exponential)
- **MA55** — 55 SMA (orange on price pane, simple, not exponential)
- **MA233** — 233 SMA (black on price pane, simple, not exponential) — the elephant *line*. Do not confuse this with elephant *direction*, which is the 8-Day + Weekly CC alignment (see Elephant Read section below).
- **BU / BL** — Movement Zone band, upper/lower. Read directly from the data box; do not derive from a self-computed Bollinger formula.
- **%K / %D** — StochRSI
- **MACD / Signal / Histo** — MACD components
- **-DI / +DI** — Directional movement

## Christmas Cross (CC) Read

**Source:** CC indicator pane only. Not the price pane MAs (they are simple
moving averages too, not EMAs — see Data Box Field Reference above).

**Lines:**
- Red line = MA2 = SMA(2)
- Green line = MA3 = SMA(3), **displaced forward 3 bars**. MA2 and MA3 are
  separate objects from the price-pane MA34/MA55 lines, not the same
  averages re-colored into a different pane. Always read MA2 and MA3 from
  the data box; visual estimation misses the displacement.

**Bullish CC state:**
- MA2 value > MA3 value
- Red line ABOVE green line in the pane
- Wider separation = stronger trend

**Bearish CC state:**
- MA3 value > MA2 value
- Green line ABOVE red line in the pane
- Wider separation = stronger trend

**Handshake state:**
- Lines within ~1% of each other = transitioning
- Lines crossed within last 1-3 bars = just crossed (fresh)
- Lines overlapping right now = currently crossing
- Lines converging visually but not yet touching = about to cross

**Do NOT:**
- Use MA2 vs MA55 (price pane orange) for CC reads
- Read CC from price pane visual alone — always confirm in CC pane
- Call CC "bullish" because red is above green visually if the value comparison contradicts

## StochRSI (SRSI) Read

**Source:** SRSI indicator pane (typically middle pane in AlchemCharts layout)

**Solved parameters (see `gw-indicator-engine` for the authoritative
values):** RSI(13) → Stoch(21) → %K = SMA(3) → %D = SMA(5). Not the
textbook 14/14/3/3. For the exact SPENT/READY/BUILDING thresholds by %K
position, use the Daily %K timing triage table in `gw-indicator-engine` —
SPENT is %K<10 (puts) / %K>90 (calls), not the 80/20 levels below, which
are general overbought/oversold reference points only.

**Lines:**
- %K — fast line (typically red)
- %D — slow line (typically green)

**Levels:**
- 80 line = overbought
- 50 line = midline
- 20 line = oversold

**Bullish state for thesis confirmation (calls):**
- %K crosses above %D
- Ideally from oversold (<20) or rising from below midline
- Best entries: cross at or below 20 with both lines turning up

**Bearish state for thesis confirmation (puts):**
- %K crosses below %D
- Ideally from overbought (>80) or falling from above midline
- Best entries: cross at or above 80 with both lines turning down

**Handshake quality:**
- Cross at extreme (above 80 for bearish, below 20 for bullish) = strongest
- Cross at midline = weaker
- Cross deep in counter-territory = caution; may be a fake-out

**Stale handshake warning:**
- If SRSI crossed several bars ago and lines are now stretched apart, the handshake is no longer fresh. Flag as MISSED, not READY.

## MACD Read

**Source:** MACD indicator pane (typically bottom-middle)

**Components:**
- MACD line (typically red)
- Signal line (typically green)
- Histogram (bars)

**Bullish state for thesis confirmation (calls):**
- MACD line crosses above Signal line
- Histogram flips from negative to positive (red bars to green bars)
- Histogram bars growing taller in green = trend strengthening

**Bearish state for thesis confirmation (puts):**
- MACD line crosses below Signal line
- Histogram flips from positive to negative (green bars to red bars)
- Histogram bars growing taller in red = trend strengthening

**Handshake quality by histogram size:**
- Histo at zero or within +/- 0.1 = currently crossing (not yet decisive)
- Histo 1-3 bars old with small magnitude = just crossed (fresh but weak)
- Histo growing for 3+ bars with increasing magnitude = confirmed handshake

**Critical reads:**
- If MACD/Signal are within 0.05 of each other, the cross is essentially happening right now — score as ⚠️ Transitioning, not ✅
- If MACD/Signal have separated >10% of recent range, this is a mature trend, not a fresh handshake

**Failed handshake recognition:**
- If you see a histogram cross 1-2 bars ago and the bars are now shrinking back toward zero, the cross may fail. Mark as ⚠️ Transitioning until next bar confirms.

## Directional Movement (DM) Read

**Source:** DM indicator pane (typically bottom pane in AlchemCharts layout)

**Lines:**
- +DI (positive directional indicator) — typically green
- -DI (negative directional indicator) — typically red

**Bullish state for thesis confirmation (calls):**
- +DI ABOVE -DI
- +DI rising, -DI falling = strengthening
- Wider gap = stronger trend

**Bearish state for thesis confirmation (puts):**
- -DI ABOVE +DI
- -DI rising, +DI falling = strengthening
- Wider gap = stronger trend

**Cocked vs Fired distinction:**
- **Cocked** — Lines converging, one about to cross the other, but not yet
- **Fired** — Lines have crossed and are diverging in the new direction

A "cocked" DM is NOT a confirmed handshake. Only "fired" counts as aligned.

**Handshake states for DM:**
- About to cross (cocked) — lines converging within 1-2 points
- Currently crossing — lines on top of each other
- Just fired — crossed within last 1-3 bars with visible separation

## Elephant Read (233 SMA line vs. elephant direction)

**Two different things share the name "elephant" — do not conflate them:**
- **Elephant LINE** — MA233 (simple, not exponential) on any chart's price
  pane, most relevant on the 233-min chart for Gate 2 below.
- **Elephant DIRECTION** — the structural bias, defined as **8-Day +
  Weekly CC alignment**. Monthly is context/conviction only, never a gate.
  This is the definition used for state classification and the "large
  timeframe" checks elsewhere in the system. Do not substitute the MA233
  line's slope for this when the task calls for elephant direction.

This section covers the elephant LINE, used specifically for Gate 2.

**Source:** Price pane on 233-minute chart

**Visual:**
- Black line on price pane
- MA233 in data box (simple moving average, not exponential)

**Direction reads:**
- Sloping up = bullish elephant
- Sloping down = bearish elephant
- Flat (horizontal) = no directional bias, do not trade

**Price position:**
- Price above elephant = bullish bias confirmed (for calls)
- Price below elephant = bearish bias confirmed (for puts)
- Price near elephant (within 1-2%) = test zone, watch for rejection/break

**Gate 2 application:**
- For calls: elephant sloping up AND price above = PASS
- For puts: elephant sloping down AND price below = PASS
- Anything else = FAIL or PENDING

## Reading Order Within Each Timeframe

Always read in this order to avoid bias:
1. Price + MAs on price pane (orientation) — simple moving averages, not EMAs
2. CC pane (MA2 vs MA3) — primary directional read
3. SRSI pane (%K vs %D) — momentum read
4. MACD pane (line + histo) — trend strength read
5. DM pane (+DI vs -DI) — directional confirmation
6. Tally score for the TF
7. Move to next TF in large-to-small chain

Do NOT jump between timeframes. Complete each TF fully before moving on.

## Common Misreads to Avoid

1. **Using price-pane MA34/MA55 colors for CC** — These are dodger blue and orange. The CC pane uses MA2 (red) and MA3 (green). **These are not the same averages re-colored into a different pane — they are separate objects.** MA2 = SMA(2), MA3 = SMA(3) displaced forward 3 bars; MA34/MA55 are plain 34- and 55-period SMAs. Confusing them was a documented error in earlier project instructions, corrected 2026-08-05.

2. **Counting a transitioning state as confirmed** — A handshake that is forming is not the same as one that has fired. Only confirmed states count toward SLI score.

3. **Stale handshake counting** — If MACD crossed 10 bars ago and is now stretched, that is no longer "just crossed." The setup was earlier. Now it's MISSED or matured.

4. **Reading DM as cocked = confirmed** — Cocked is not fired. Cocked counts as ⚠️ Transitioning. Fired counts as ✅ Aligned.

5. **Visual estimation of CC instead of data box** — Always confirm CC via MA2 and MA3 values in data box. Visual reads can be misled by zoom level or color rendering.

6. **Counting touching/crossing as fresh after the fact** — If you see lines crossed in the data box but the cross happened 5+ bars back, that is "established," not "fresh."
