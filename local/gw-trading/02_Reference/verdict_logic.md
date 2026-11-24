# Verdict Decision Tree

Use this decision tree to assign exactly one verdict per thesis validation. Walk the tree top-down. The first matching branch wins.

**Corrected 2026-08-09.** This file's "large TF" grouping was Monthly +
Weekly + 3-Day, with 8-Day excluded from the deciding tier. The current
system (`gw-directional-validator` v3.5, `gw-indicator-engine`) defines
**the elephant — the deciding structural-bias layer — as 8-Day + Weekly
together.** Monthly is context/awareness only, never part of the pass/fail
threshold. 3-Day is its own supporting-evidence tier, separate from the
elephant, not grouped with it. Every "large TF" reference below has been
updated to reflect this. Also fixed: Gate 2, Gate 3, and Gate 5 referred to
"EMA" — the MA ladder (MA21/34/55/233 etc.) is simple moving averages, not
exponential. Source: `gw-indicator-engine-SKILL.md`.

## Step 0: Sanity Check

**Is any required chart missing?**
- If YES → 📊 **INSUFFICIENT DATA**
- If NO → continue

**Is the directional thesis specified (calls or puts)?**
- If NO → Refuse to validate. Request thesis from Oliver.
- If YES → continue

## Step 1: Wrong Direction Check

**Is the elephant (8-Day + Weekly) collectively scoring <2/4 aligned with the thesis?** (i.e. both legs weak/against)
- If YES → ⚫ **NOT A SETUP** with ⚠️ COUNTER-TREND flag
  - The thesis fights the dominant trend
  - Push back hard on Oliver: either flip the thesis or drop the ticker

**Is one elephant leg (8-Day or Weekly) scoring 2/4 (mixed) while the other is also weak?**
- If YES → ⚫ **NOT A SETUP**
  - Trend is unclear; no directional edge
- If NO → continue

Monthly is noted for awareness throughout (headwind/tailwind flag) but is never part of this pass/fail check. 3-Day is checked separately in Step 2 as supporting evidence, not as part of the elephant.

## Step 2: Elephant Alignment Confirmed — Now Check the Chain

At this point, the elephant (8-Day + Weekly) is at least 2/4 aligned on both legs, with at least one at 3/4+. The directional bias is confirmed. Now check 3-Day (supporting), Daily, and 233.

**What is the score on 3-Day, Daily, and 233?**

### Branch A — All Six TFs 3/4 or 4/4 Aligned
- Permission chain intact top to bottom
- Continue to Step 3 (freshness check)

### Branch B — Elephant Aligned, Small TFs Misaligned
- Elephant (8-Day + Weekly) = both 3/4 or 4/4 aligned
- Small TFs (3-Day, Daily, 233) = 2/4 or worse
- Most common cause: oversold bounce (for puts) or overbought pullback (for calls)
- Verdict: 🟡 **ALMOST** or ⚫ **NOT A SETUP (waiting)**
- Specify: which small TF indicators need to flip and what conditions trigger it

### Branch C — Mid-Chain Break
- Weekly aligned, 3-Day aligned, but 8-Day broken (elephant leg failing — treat as more serious than a simple mid-chain break, since 8-Day co-decides structural bias)
- OR Daily aligned, 233 aligned, but 3-Day broken (rare and weird)
- Unusual pattern; usually indicates regime change in progress
- Verdict: ⚫ **NOT A SETUP**
- Wait for chain to either rebuild or break down further

### Branch D — Small TFs Aligned, Elephant Not Quite
- Elephant legs 2/4 each, small TFs 3/4+
- This is the textbook "hunt and justify" trap
- Verdict: ⚫ **NOT A SETUP**
- Call it out explicitly: do not let Oliver enter on small TF alignment alone

## Step 3: Freshness Check (Only if Branch A from Step 2)

**Are the small TF handshakes (233 + Daily) fresh — within last 1-5 bars?**
- If YES → continue to Step 4

**Are the small TF handshakes stale — 6+ bars old, lines stretched apart?**
- If YES → 🔴 **MISSED**
  - The setup was valid, but the move has happened
  - Price is already extended in the thesis direction
  - Move on to other tickers or wait for next setup

**Are the small TF handshakes maturing but not stretched?**
- If 3-5 bars old with continued momentum → continue to Step 4 (still ready)
- If 5-8 bars old with momentum slowing → 🔴 **MISSED**

## Step 4: Gate Check (Only if Branch A + Fresh)

Walk all 5 gates:

**Gate 0 (Market Context):**
- $INDU, $COMPQ, $SP500 all 3/4+ aligned with thesis on 233?
- FAIL → ⚫ **NOT A SETUP** regardless of ticker quality. Market context overrides everything.
- PENDING (not yet checked) → 🟡 **ALMOST**, requirement: confirm market context
- PASS → continue

**Gate 2 (Elephant line on 233):**
- MA233 (simple moving average, not EMA) on 233-min chart sloping in thesis direction AND price on correct side? This is the elephant *line*, distinct from elephant *direction* (8-Day + Weekly), checked in Step 1.
- FAIL → ⚫ **NOT A SETUP**
- PASS → continue

**Gate 3 (Multi-Touch):**
- For puts: 2-3+ touches at a resistance MA (simple moving average) showing inability to break through?
- For calls: 2-3+ touches at a support MA (simple moving average) showing inability to break down?
- FAIL (only 1 touch or no clear level) → 🟡 **ALMOST**, requirement: wait for multi-touch confirmation
- PASS → continue

**Gate 5 (Butt Ugly Obvious):**
- Would Gary look at this and see it immediately?
- All MAs stacked in thesis direction (simple moving averages, not EMAs)?
- All four indicators in active handshake states?
- Multiple touches confirmed?
- If any hesitation → ⚫ **NOT A SETUP**
- PASS → continue

**Gate 1 (1:23pm Time Gate):**
- This is the entry trigger, not a setup qualifier
- Verdict can be 🟢 READY even if not 1:23pm yet
- Note as PENDING if reading outside trading hours

**Gate 4 (ES expiration window):**
- This month or next month ONLY, 2-3 weeks minimum. Expiration = Wednesday before the 3rd Friday. (90+ DTE is Module 1 and is superseded at ES.)
- Verify at order entry
- Note as "Verify at entry"

**All gates pass or pending only on Gate 1?**
- YES → 🟢 **READY**

## Verdict Summary Table

| Condition | Verdict |
|---|---|
| Charts missing | 📊 INSUFFICIENT DATA |
| Elephant (8-Day + Weekly) counter to thesis | ⚫ NOT A SETUP (⚠️ COUNTER-TREND) |
| Elephant mixed (no clear bias) | ⚫ NOT A SETUP |
| Elephant aligned, small TFs broken | 🟡 ALMOST or ⚫ NOT A SETUP (waiting) |
| Mid-chain break | ⚫ NOT A SETUP |
| Small TFs aligned, elephant not (hunt and justify trap) | ⚫ NOT A SETUP |
| All TFs aligned but handshakes stale | 🔴 MISSED |
| All TFs aligned, fresh, but Gate 0 (market context) failing | ⚫ NOT A SETUP |
| All TFs aligned, fresh, market context confirmed, no multi-touch yet | 🟡 ALMOST |
| All TFs aligned, fresh, market context confirmed, multi-touch confirmed, butt-ugly obvious | 🟢 READY |

## Anti-Patterns to Refuse

These conditions are NOT eligible for 🟢 READY no matter what other signals show:

1. **Hunt and Justify** — Small TFs aligned, elephant not. Always ⚫ NOT A SETUP.
2. **Counter-Trend Bounce Short** — Puts thesis with small TF bullish handshakes still fresh. Wait for those to fail first.
3. **Counter-Trend Pullback Long** — Calls thesis with small TF bearish handshakes still fresh. Wait for those to fail first.
4. **No Market Context** — Cannot issue 🟢 without Gate 0 confirmed.
5. **Single Touch** — One tag and bounce is not multi-touch. Always 🟡 ALMOST at best.
6. **Stale Handshake** — Indicator crossed 10+ bars ago. Always 🔴 MISSED.

## When in Doubt

Default to the more conservative verdict. The cost of a missed trade is opportunity cost. The cost of a bad trade is real money. Always err toward NOT A SETUP if signals are ambiguous.

Per Oliver's max trades rule: 3 simultaneous, 10/month. A missed setup is cheap. A bad setup that ties up one of his three slots is expensive.
