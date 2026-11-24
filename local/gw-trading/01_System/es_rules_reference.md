# GW System — Source-Verified Rules Reference
### Pulled directly from Gary's transcripts. These override any assumption.

**Corrected 2026-08-09.** Gary's quoted language below is untouched — his
words are the source of truth and are never edited. What changed is the
**operational interpretation** built on top of those quotes. This file
previously treated the 8-Day as pure awareness (no gating role) and the
Weekly alone as the deciding chart. The current system, confirmed across
`gw-directional-validator`, `gw-indicator-engine`, and the corrected
`gw_validator_prompt_chatgpt.md`, defines **the elephant / structural bias
as 8-Day + Weekly together** — both charts gate, not just the Weekly.
Monthly alone remains pure awareness/context, never a gate. This matches
Gary's own framing that Monthly, 8-Day, and Weekly are all "awareness, not
traded" charts distinct from the Daily/233 action charts — the correction
narrows *which of those awareness charts also functions as a structural
gate* (8-Day + Weekly), it does not add anything Gary didn't say. See the
Application notes below for what changed and why.

---

## The Four Active Charts vs. Awareness Charts

**Gary's exact language (Module 2):**
> "We don't trade the weekly chart. We're aware of the weekly chart. We don't trade the 8-day chart. We're aware of the 8-day chart. We don't trade the monthly chart. We're aware of the monthly chart. We don't trade a quarterly chart. We're aware of it."

**What this means — corrected 2026-08-09:**
| Chart | Role | Hard Blocker? |
|---|---|---|
| Monthly | Awareness / context only — note direction, flag as headwind if against | ❌ NO |
| 8-Day | **Elephant (structural bias), paired with Weekly** — part of the deciding layer | ✅ YES — as part of the 8-Day+Weekly pair, not alone |
| Weekly | **Elephant (structural bias), paired with 8-Day** — candle/CC direction must support the trade | ✅ YES — as part of the 8-Day+Weekly pair |
| 3-Day | Supporting evidence — 3+ hard touches required | ✅ YES |
| Daily | Entry chart — 3+ hard touches, candle color call | ✅ YES |
| 233 | Action chart — SLI (3-of-4 or 4-of-4) for entry signal | ✅ YES |

Neither 8-Day nor Weekly is a blocker in isolation the way Daily/3-Day/233
are — the gate is the **pair's combined read** (both scoring 3/4+ SLI in
the thesis direction), consistent with `gw-indicator-engine`'s screening
rule: "Score Weekly and 8-Day. Both need 3/4+ in the thesis direction."

---

## The Elephant (8-Day + Weekly) as Deciding Layer

**Gary's exact language (Module 2) — on the Weekly specifically:**
> "If it's the direction the weekly is going, I'm going to have a lot of confidence in that. If it's going against the direction of the weekly, then I'm almost certainly signing up for something that's going to be less than a week."

**Application — corrected 2026-08-09:** this quote is Gary speaking about
the Weekly specifically; the operational rule below extends the same
logic to the 8-Day, since the current system treats the two together as
the elephant. This extension is Oliver's system design decision, not a
direct Gary quote — flagged here so it isn't mistaken for one.
- 8-Day and Weekly both in trade direction = strongest structural support (READY or ALMOST depending on other gates)
- One of the two against trade direction = meaningful degradation, not an automatic block — expect shorter duration or weaker conviction
- Both against trade direction = the elephant fails; treat as MISSED or NOT A SETUP regardless of Daily/233 SLI
- Single weekly candle in direction = acceptable; two candles = preferred (Survivor 2 standard) — this candle-count preference is Gary's original Weekly-specific guidance and still applies to the Weekly leg of the pair

---

## The Core Trade Definition

**Gary's exact language (Module 2):**
> "Every trade is going to be centered around two chart time frames. Daily chart, 233 chart supported by the 3-day with awareness of the weekly."

**Translation — corrected 2026-08-09:**
- Decision is made on the Daily + 233
- 3-Day provides support/confirmation
- 8-Day + Weekly together (the elephant) provide structural direction confidence — both gate, not Weekly alone
- Monthly/Quarterly = context only

---

## Survivor Level Requirements for a Valid Candidate

**Survivor 1 standard:**
- Straight line information on the 233
- 3+ hard pieces of evidence on the next two bigger charts (Daily and 3-Day)

**Survivor 2 standard (adds):**
- Go to the weekly chart all by itself
- Call the color of the candle — must be in trade direction
- Prefer TWO weekly candles of that color

**Survivor 3 standard (adds):**
- Write a predictive paragraph (233 → Daily → 3-Day → Weekly collisions)
- Must predict objectively, not hopefully
- Predictive paragraph is the final gatekeeper before entry

---

## The Trade Movement We're Capturing

**Gary's exact language (Module 2):**
> "The trade movement that we're trying to capture is a combination of the 233 and daily charts movement. And when that movement looks to be over with, we're done."

**Key implication:**
- We exit when the 233 + Daily movement shows completion
- We do NOT stay in because the weekly "looks like it has room to go"
- The weekly is context, not an exit signal

---

## Smaller Charts (144, 89, 55, 34)

**Gary's exact language (Module 2):**
> "The smaller charts, the 144, 89, 55, and 34, they're the fleas. Too many students get caught up in looking at the 144, 89, 55, 34. Oh my gosh, it went up. They're vibrations, not movement."

**Application:** Never use sub-233 charts for trade decisions. They are noise.

---

## Trade Duration Expectations

**Gary's teaching (Module 2):**
- Trades expected to go 5 days (one week) from entry point
- Realistic range: 4 days minimum to 2 weeks maximum
- Trades under a week = typically because something was against the weekly
- "Shorter than a week is not quality trading. It's getting closer to vibration capture."

---

## The Monthly Against the Trade — Correct Framing

**What it means when Monthly is against trade direction:**
1. Note it in the permission sequence as a headwind
2. It does NOT block the verdict
3. If the elephant (8-Day + Weekly) is in trade direction with 3-Day support and Daily SLI → the setup can qualify as READY
4. The Monthly headwind may shorten the trade or signal a smaller move — factor into position sizing context

**What it does NOT mean:**
- NOT A SETUP because Monthly disagrees ← this was the error
- ALMOST because Monthly is against ← this was also wrong unless Monthly headwind creates genuine timing concern

---

*Last updated: 2026-04-19 — sourced from Module 2 transcript (Market Skills Module 2 Segment 1) and Survivor 3 Day 2 Afternoon Session*
