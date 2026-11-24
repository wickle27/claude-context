# Output Examples by Verdict Type

These examples illustrate the expected output structure for each verdict type. Use them as a template, not as a script — adapt to the specific ticker and conditions.

**Corrected 2026-08-09.** Fixed: (1) prose summaries citing "Weekly/Monthly/3-Day" as the deciding read without mentioning 8-Day — the elephant is 8-Day + Weekly together; (2) "EMA Zones to Watch" mislabeled as EMAs — the MA ladder is simple moving averages; (3) Gate 2 called "233 EMA" — it's MA233, a simple moving average, and it's the elephant *line*, distinct from elephant *direction*; (4) "DTE target: 90+ days" in Example 3 — that's the superseded Module 1 rule; current ES-level Gate 4 is "this month or next month ONLY, 2-3 weeks minimum." Source: `gw-indicator-engine-SKILL.md`, `gw-directional-validator-SKILL.md` v3.5.

---

## Example 1: ⚫ NOT A SETUP (Counter-Trend / Wrong Direction)

> Oliver's thesis: NVDA calls. Large TFs all bearish.

```markdown
# NVDA CALLS Thesis Validation: ⚫ NOT A SETUP

## Bias Confirmation
Your thesis fights the elephant. 8-Day is 0/4 bearish, Weekly is 4/4 bearish — both elephant legs against calls. Monthly (context) is 3/4 bearish too. Calls are not on the table.

## Permission Chain (Large-to-Small)

| TF | CC | SRSI | MACD | DM | Score | State |
|---|---|---|---|---|---|---|
| Monthly | ❌ Bearish | ⚠️ Oversold | ❌ Bearish | ❌ Bearish | 0/4 | Wrong direction |
| 8-Day | ❌ Bearish | ❌ Bearish | ❌ Bearish | ❌ Bearish | 0/4 | Wrong direction |
| Weekly | ❌ Bearish | ❌ Bearish | ❌ Bearish | ❌ Bearish | 0/4 | Wrong direction |
| 3-Day | ❌ Bearish | ❌ Bearish | ❌ Bearish | ❌ Bearish | 0/4 | Wrong direction |
| Daily | ❌ Bearish | ⚠️ Oversold | ❌ Bearish | ❌ Bearish | 0/4 | Wrong direction |
| 233 | ❌ Bearish | ⚠️ Oversold | ❌ Bearish | ❌ Bearish | 0/4 | Wrong direction |

## Where the Chain Breaks
The chain doesn't break — the entire chain is pointing the opposite direction from your thesis. This is not a setup-timing issue. It is a directional misread.

## The Real Read
This ticker is a PUTS candidate, not a CALLS candidate. If you want a calls play, find a different ticker. If you want to trade this ticker, flip the thesis.

## What to Do
- Drop NVDA from the calls hit list
- If you want to evaluate it as a puts candidate, request a new validation
- Move on to your other calls candidates

---

**System Check**
✅ On-system: Direction conflict identified, no entry verdict issued, push-back delivered  
⚠️ Drift flags: None  
🛑 Hard violations: None  

**Most likely to need revision in this batch:** None. This is a clear directional refusal.
```

---

## Example 2: 🟡 ALMOST (Setup Forming)

> Oliver's thesis: NFLX puts. Large TFs bearish, small TFs in oversold bounce.

```markdown
# NFLX PUTS Thesis Validation: 🟡 ALMOST

## Bias Confirmation
Your directional read is correct. Elephant: Weekly 4/4 bearish, 8-Day 2/4 (broken leg — see below). 3-Day 3/4 bearish (supporting), Monthly 3/4 bearish (context). The dominant trend is down, but 8-Day being the weak elephant leg means the structural bias isn't fully confirmed yet, and the small TFs are in an oversold bounce. Not ready yet.

## Permission Chain (Large-to-Small)

| TF | CC | SRSI | MACD | DM | Score | State |
|---|---|---|---|---|---|---|
| Monthly | ✅ Bearish | ⚠️ Oversold turning | ✅ Bearish | ✅ Bearish | 3/4 | Aligned |
| 8-Day | ✅ Bearish | ⚠️ Approaching cross | ❌ Bullish handshake | ❌ Bullish handshake | 2/4 | Broken |
| Weekly | ✅ Bearish | ✅ Bearish, falling | ✅ Bearish | ✅ Bearish | 4/4 | Strongly aligned |
| 3-Day | ✅ Bearish | ⚠️ Rolling over | ✅ Bearish | ✅ Bearish | 3/4 | Aligned |
| Daily | ✅ Bearish | ⚠️ Oversold | ❌ Bullish handshake | ✅ Bearish | 2/4 | Broken |
| 233 | ✅ Bearish | ❌ Bullish handshake | ❌ Bullish | ✅ Bearish | 2/4 | Broken |

## Where the Chain Breaks
Break point: 8-Day and below. Weekly (elephant leg) and 3-Day/Monthly (supporting/context) aligned for puts, but 8-Day — the other elephant leg — is showing a fresh bullish handshake from an oversold bounce, same as Daily and 233. This is a "waiting for setup" state, and the elephant itself isn't clean yet.

## Trigger Conditions Required for Clean Entry

### 233-minute (currently 2/4)
- **CC:** Stay bearish (MA2 below MA3). Currently at 87.33 vs 87.75. Watch for any bullish cross here as a failure signal.
- **SRSI:** Currently bullish at 68/66. Needs to top out preferably above 80, then %K crosses below %D for a fresh bearish handshake.
- **MACD:** Currently bullish at -1.25 vs -1.47, histo +0.22. Needs MACD to cross back below Signal, histogram flip to red and grow.
- **DM:** Already bearish. -DI 31, +DI 25. Just needs to stay this way.

### Daily (currently 2/4)
- **CC:** Already bearish. Stay there.
- **SRSI:** Currently oversold at 15/6. Needs to bounce into mid-range (40-60), then roll over with %K crossing below %D from a higher level.
- **MACD:** Currently weak bullish handshake at -2.83 vs -2.87, histo +0.04. Needs to fail (histo back to negative bars growing).
- **DM:** Already bearish.

### 8-Day (currently 2/4)
- **MACD:** Weak bullish handshake (histo +0.25). Needs to fail and roll back negative.
- **DM:** Just crossed bullish (+DI 31, -DI 28). Needs to flip back (-DI back over +DI).

## SMA Zones to Watch

| Zone | SMAs (simple moving averages) | Significance |
|---|---|---|
| 89-90 | 233 MA34 (89.98), 8-Day MA2 (88.98) | First resistance test |
| 91-92 | Daily MA21 (91.57), Weekly MA2 (87.22) | Stronger resistance |
| 94-95 | Daily MA34 (94.68), Daily MA55 (94.71), 233 MA55 (94.09) | **Magic line zone** — highest probability rejection |

Current price: 86.90. Watching for rally into these zones with rejection.

## Multi-Touch Watch
Need 2-3 touches at the 94-95 zone with rejection. Single tag and reject is weaker. Multiple failures = butt ugly obvious.

## 5 Gates Status

| Gate | Status | Notes |
|---|---|---|
| 0 (Market Context) | PENDING | Confirm $INDU, $COMPQ, $SP500 SLI on 233 in bearish direction |
| 1 (1:23pm) | N/A | Not at entry time |
| 2 (Elephant line) | PASS | MA233 (simple moving average) on 233-min at 91.79, declining, price below. Distinct from elephant direction (8-Day+Weekly), which is not yet clean — see Bias Confirmation. |
| 3 (Multi-Touch) | PENDING | Waiting for rally into resistance zone |
| 4 (DTE) | Verify at entry | Target Aug-Oct 2026 expirations |
| 5 (Butt Ugly Obvious) | FAIL (currently) | Small TFs showing bullish handshakes — not obvious |

## Entry Pathway

**Phase 1 (Now):** Stock at 86.90, small TF bounce in early stages. Do not enter.

**Phase 2 (Develop):** Watch for rally into 89-90, then 91-92, then 94-95 zones. SRSI on 233 needs to push above 80.

**Phase 3 (Confirm):** At resistance zone, watch for: failure to break through (2-3 touches), 233 SRSI rolling over from above 80, 233 MACD crossing back bearish with growing red histogram.

**Phase 4 (Trigger):** All six TFs back to 3/4+ bearish, market context bearish, multi-touch confirmed, time gate at 1:23pm.

## What to Do This Week
- Add NFLX to hit list with note: "Waiting for bounce-and-reject at 89-95 zone"
- Set price alerts at 89, 92, 94
- Check 233-min and Daily nightly during Hit List Review
- Confirm market context in your daily routine
- **Do not chase** if it keeps falling without a bounce. No bounce = no clean setup = move on.
- **Do not enter** until all conditions above align AND it is 1:23pm

## The Trap to Avoid
Shorting too early into the bounce. The smaller TFs are screaming "bounce starting." Entering puts now means fighting that move and likely getting stopped on the rally to resistance. Wait for the bounce to top out and confirm rejection before entry.

---

**System Check**
✅ On-system: Large-to-small chain applied, 5 gates referenced, market context required, no price prediction (zones only)  
⚠️ Drift flags: Multi-touch rule applied to resistance for puts — extension of Gary's support count rule. Verify against Module 2 / ES sessions.  
🛑 Hard violations: None  

**Most likely to need revision in this batch:** The 8-Day MACD scoring as ❌ when histogram is only +0.25 — this is a borderline call. Could argue ⚠️ Transitioning is more accurate.
```

---

## Example 3: 🟢 READY

> Hypothetical: all TFs aligned, fresh handshakes, market context confirmed, multi-touch present.

```markdown
# XYZ PUTS Thesis Validation: 🟢 READY

## Bias Confirmation
All six timeframes aligned bearish, including both elephant legs (8-Day and Weekly) at 4/4. Fresh handshakes on small TFs. Multiple touches at 94-95 resistance. This is butt-ugly obvious.

## Permission Chain (Large-to-Small)

| TF | CC | SRSI | MACD | DM | Score | State |
|---|---|---|---|---|---|---|
| Monthly | ✅ | ✅ | ✅ | ✅ | 4/4 | Strongly aligned |
| 8-Day | ✅ | ✅ | ✅ | ✅ | 4/4 | Strongly aligned |
| Weekly | ✅ | ✅ | ✅ | ✅ | 4/4 | Strongly aligned |
| 3-Day | ✅ | ✅ | ✅ | ✅ | 4/4 | Strongly aligned |
| Daily | ✅ | ✅ Fresh cross from 78 | ✅ Fresh cross | ✅ | 4/4 | Just fired |
| 233 | ✅ | ✅ Fresh cross from 82 | ✅ Fresh cross | ✅ | 4/4 | Just fired |

## Where the Chain Breaks
It doesn't. Top to bottom alignment. Permission chain intact.

## 5 Gates Status

| Gate | Status | Notes |
|---|---|---|
| 0 (Market Context) | PASS | $INDU 4/4, $COMPQ 3/4, $SP500 4/4 bearish on 233 |
| 1 (1:23pm) | PENDING | Currently 12:45pm EST. Wait 38 minutes. |
| 2 (Elephant line) | PASS | MA233 (simple moving average) sloping down, price below |
| 3 (Multi-Touch) | PASS | 3 touches at 94-95 zone, all rejected |
| 4 (DTE — ES rule) | Verify at entry | This month or next month ONLY, 2-3 weeks minimum. Sept 2026 expirations fit that window. |
| 5 (Butt Ugly Obvious) | PASS | No hesitation |

## Entry Plan

**Time:** 1:23pm EST
**Confirmation window:** 1:23pm-1:24:45pm (45 seconds after candle close)
**Trade direction:** PUTS
**DTE target:** This month or next month ONLY, 2-3 weeks minimum (ES rule — 90+ days is the superseded Module 1 rule)
**Position sizing:** Per your standard sizing rules

## Exit Management
- Manage at every closed candle on the 233-min
- Cut on first sign of 233 SLI flipping (SRSI cross up + MACD cross up = warning)
- Target: 20%+ minimum

---

**System Check**
✅ On-system: All gates verified, no price prediction, large-to-small chain confirmed, fresh handshakes  
⚠️ Drift flags: None  
🛑 Hard violations: None  

**Most likely to need revision in this batch:** Verify Daily and 233 SRSI handshakes are truly fresh (within last 1-3 bars). Stretched handshakes would flip this to 🔴 MISSED.
```

---

## Example 4: 🔴 MISSED

> All TFs aligned but move has played out.

```markdown
# ABC PUTS Thesis Validation: 🔴 MISSED

## Bias Confirmation
You're right directionally. All six TFs bearish. But the move has already happened.

## Permission Chain (Large-to-Small)

[Table showing 4/4 across all TFs but indicators stretched]

## Why MISSED
- Daily MACD crossed bearish 12 bars ago, histogram stretched at -3.2
- 233 SRSI fired bearish 18 bars back, now at 22 (deep in oversold)
- Price already down 18% from the 94-95 rejection zone
- No support count opportunity left at current levels

The setup was valid 2 weeks ago. The "butt ugly obvious" entry would have been then. Now you're chasing.

## What to Do
- Do not enter here. Risk/reward is upside down at this stage.
- Watch for the next setup cycle: either a bounce-and-reject pattern or a continuation after consolidation
- Add to hit list as "active downtrend, wait for re-entry pattern"
- Move on to fresher candidates

---

**System Check**
✅ On-system: Stale handshake identified, no chase entry  
⚠️ Drift flags: None  
🛑 Hard violations: None  

**Most likely to need revision in this batch:** None. Stale handshake call is clear.
```
