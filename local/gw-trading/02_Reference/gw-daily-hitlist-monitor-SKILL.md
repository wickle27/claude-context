---
name: "gw-daily-hitlist-monitor"
description: "Reads Oliver's GW Hitlist Google Sheet, determines each Active ticker's Daily Freshness Tier (is the Daily fresh enough that the 233 is worth pulling in AlchemCharts today?), and returns a daily triage ranked tier-first, proximity-second. Use whenever Oliver says \"run my daily scan\", \"check my hitlist\", \"what's on my hitlist\", \"scan my watchlist\", \"daily hitlist update\", \"morning scan\", \"what should I look at today\", \"any stocks approaching setup\", or asks for status of his trading hitlist. Also trigger on management commands (\"add [TICKER] to my hitlist\", \"mark [TICKER] as triggered/closed/expired\", \"remove [TICKER]\"). Output is a tier-ranked triage (🚨 Pull Today / 🟡 Building / ⚪ Hold / 🔴 Spent / ⏰ Re-Validate / ⛔ Data Missing) plus market context reminder. All indicator math comes from gw-indicator-engine. Companion to gw-directional-validator."
---

# GW Daily Hitlist Monitor (v3.3)

**v3.3 (2026-10-05): BACKTESTED CATALYST RULE, overrides older elephant wording below.** The 3-Day onset (first closed 3-Day bar at 4/4 the thesis way) is the catalyst. The 8-Day + Weekly are laggards: both already 3/4+ the thesis way = LATE, not permission. Never demote or drop a name because the 8-Day or Weekly has not aligned. For every Active ticker also report: 3-Day onset (yes / no / day N since onset) and the market tier from the pipeline email (READY section: A+ 67% win, A 61%, B 63%; windows A+/A day 0 to 5, B day 0 to 3; day 0 = first trading day after the onset bar closes). Rank names with a tiered onset inside its window above every Daily tier. Puts have no robust tested tier yet: show the pipeline's PUT CANDIDATE label as-is. Source: GW Trading Folder\gw_pipeline\entry_timing\tier_test.txt.

**v3.2 (2026-08-09) — script bug found and corrected.** `hitlist_triage.py`'s zone selection was still v1 behavior (direction-blind nearest-absolute) despite the v3.1 changelog below claiming it was fixed. Confirmed: the deployed script had zero references to thesis direction, `on_thesis_side`, or `no_zone_on_thesis_side`. A calls setup could be pointed at overhead resistance — the exact bug v3.1 claimed was resolved. Corrected script (adds true thesis-side zone filtering, `on_thesis_side` field, `no_zone_on_thesis_side` fallback flag) delivered to Oliver's outputs folder. **This save mechanism cannot overwrite bundled non-SKILL.md files** — Oliver must manually replace `scripts/hitlist_triage.py` with the corrected version. Until that swap happens, treat every `nearest_zone` this skill reports as unverified for direction.

**Column-count conflict — partially resolved 2026-08-09.** Oliver confirmed the live `gw-hitlist-template` header row: 17 columns (A-Q), matching this skill's count. `gw-indicator-engine`'s claim of columns A-R (18) was stale and has been corrected there. But the *composition* still doesn't match the schema table below: the actual sheet has no `Date Added` column, and carries an undocumented `233 Hedge Note` column at Q. The table below is intentionally NOT corrected yet, pending Oliver's confirmation of (1) what `233 Hedge Note` holds and (2) whether `Date Added` is dropped entirely or tracked elsewhere. Do not write positionally against either the old or the confirmed count until that's resolved — read the header row live every time.

**v3.1 (2026-08-05) — CORRECTION, affects tier accuracy.** The computed-tier fallback specified textbook indicator settings: SRSI as RSI 14 → Stoch 14, %K 3, %D 3, and MACD as 12/26/9. Those are wrong for this system. `gw-indicator-engine` states the solved values and warns explicitly that none of the parameters are textbook. Any tier computed from the old settings did not match AlchemCharts and could mis-tier a name in either direction. Corrected below. `gw-indicator-engine` is now named as the sole authority for indicator math. Also: `hitlist_triage.py` v2 fixes direction-blind zone selection, and the sheet column count conflict is flagged for verification.

**v3 (2026-07-18):** Daily Freshness Tier ladder replaces proximity as the headline ranking. The machine stops trying to approximate the 233 and answers one question per name: "Is the Daily fresh enough that the 233 is worth pulling in AlchemCharts today?" Proximity demotes to within-tier tiebreaker. Rationale: feed fidelity is HIGH on the Daily and larger, LOW on the 233 (no 233-minute bars on any feed). The Daily SRSI reset is the direct precursor to a fresh 233 handshake.

**v2.1 (2026-07-16):** `hitlist_triage.py` bundled at `scripts/hitlist_triage.py`.

## Purpose

Trigger-once, daily-use skill. Reads the GW Hitlist sheet, determines the Daily Freshness Tier per Active ticker, fetches current price, ranks tier-first and zone-proximity-second. Tells Oliver which 1-3 stocks deserve an AlchemCharts pull today, and the order to read them in.

Companion to `gw-directional-validator`. The validator decides if a setup is real. This skill decides which watched names have a fresh enough Daily to bother reading.

## The Hard Boundary

The engine narrows and times. **It never says enter.** It reports the Daily tier, distance to zone, and a Pull Today flag. The 233 SLI read, spent vs fresh at the entry chart, and the rope judgment stay manual on AlchemCharts at the closed candle. Any output that reads like an entry call is a bug. Triage points at charts. It does not pull triggers.

Two more hard rules:
- All Daily reads use CLOSED daily candles only. Never read a developing bar.
- Never approximate the 233 from intraday bars (1-hour, 4-hour, or otherwise). The 233 belongs to AlchemCharts. Permanently out of scope.

## Indicator Parameters — gw-indicator-engine Is Authoritative

**Consult `gw-indicator-engine` before any indicator math. None of these are textbook defaults. Every one is Fibonacci.**

| Component | Setting | NOT this |
|---|---|---|
| MA ladder | **SIMPLE** moving averages on bar closes | not EMA |
| MA2 | **SMA(2)** | not a 34 EMA |
| MA3 | **SMA(3) displaced forward 3 bars** | not a 55 EMA, not a plain 3-period average |
| **StochRSI** | **RSI(13) → Stoch(21) → %K = SMA(3) → %D = SMA(5)** | **not 14/14/3/3** |
| **MACD** | **8, 21, 5** | **not 12/26/9** |
| DMI / ADX | Wilder, period **5**, true high/low | not 14 |

Watch zones are SMA values from that ladder. **Puts want lids (SMAs above price). Calls want floors (SMAs below price).** Take the nearest 3. Regenerate weekly as price moves.

## The Daily Freshness Tier Ladder

Thesis direction comes from the sheet Direction column. All conditions on closed daily candles.

| Tier | Flag | Conditions | Meaning |
|---|---|---|---|
| 2 | 🚨 PULL TODAY | Daily SRSI %K crossed %D out of the extreme in thesis direction (from below 20 for calls, above 80 for puts) on the last closed candle or the one prior, AND Daily MACD histo flipped sign in thesis direction. 3-Day onset the thesis way not yet LATE (Weekly + 8-Day not both 3/4+). | Daily is fresh. Confirm 233 in AlchemCharts before 1:23 PM |
| 1 | 🟡 BUILDING | Daily SRSI %K moving toward the opposite extreme (resetting), not yet crossed. MACD histo contracting toward zero. | Daily reset in progress. Not yet. Watch |
| 0a | ⚪ HOLD | Daily SRSI mid-range and running, or no reset forming | Nothing today |
| 0b | 🔴 SPENT | Daily SRSI pinned at the same-side extreme as thesis (%K above 90 for calls, below 10 for puts) | Entry here is chasing. Wait for the next reset |

Thresholds align with the engine's Daily %K timing triage: READY at 20/80, SPENT beyond 10/90, BUILDING in between and moving toward the opposite extreme.

**The 3-Day onset is the catalyst; 8-Day + Weekly both aligned = late (v3.3, backtested).** The Monthly is context, not a gate. Matches `gw-directional-validator` v3.6. The scan's old `⚫ NO ELEPHANT — 8-Day + Weekly not aligned` line is retired as a disqualifier.

Rules that govern the ladder:
1. The Tier 2 trigger is STRICT: both the SRSI cross AND the MACD histo flip. Do not loosen without five logged live mismatches against AlchemCharts reads (keep them in sheet Notes or a tuning log).
2. Within a tier, rank by proximity. **Proximity NEVER promotes a name across tiers.** Price at the zone with a spent Daily is not a pull. Price 3% out with a fresh Daily is.
3. If the tier cannot be determined, mark TIER UNKNOWN and fall back to proximity-only for that name, clearly labeled. **Never guess a tier.**
4. **A mid-range SRSI cross is not a Tier 2 cross.** The scan's `FRESH_BULL` / `FRESH_BEAR` tokens describe cross direction and recency, not qualification. A %K crossing up at 58 is FRESH_BULL and is still not a Tier 2 event, because it did not come out of the reset zone. Check the %K value, not just the token.

## Tier Data Sourcing (priority order)

1. **Today's Scan Flag (sheet Scan Flag column)**, if a scheduled scan already stamped a tier today. Trust it, do not recompute.
2. **Scanner email signals**, if available in session context. FRESH_BULL / FRESH_BEAR in the thesis direction counts as Tier 2 evidence **only when the %K value confirms it came out of the reset zone** (below 20 calls / above 80 puts). Otherwise it is Tier 1 at best.
3. **Computed from market data**: pull daily OHLC history (FMP connector preferred; `historical-price-eod/full` — DM needs high and low) and compute Daily SRSI as **RSI(13) → Stoch(21) → %K = SMA(3) → %D = SMA(5)** and MACD as **(8, 21, 5)** histo direction across the last two closed candles. **Do not use textbook settings.**
4. **TIER UNKNOWN**: none of the above worked. Proximity-only for that name, flagged.

## When to Trigger

Scan phrases: "run my daily scan", "check my hitlist", "what's on my hitlist", "scan my watchlist", "daily hitlist update", "morning scan", "what should I look at today", "any stocks approaching setup".

Management commands: "add [TICKER] to my hitlist", "mark [TICKER] as triggered / closed (win) / closed (loss) / expired", "remove [TICKER]", "update [TICKER] status to [STATUS]".

## Required Inputs

| Input | Source |
|---|---|
| Hitlist sheet | Sheet ID `1mpZeTfFJBnDaoeLHt9UOyvvN5_Uakz-v0pTR2GLQsL4`, worksheet `gw-hitlist-template` |
| Daily tier per ticker | Sourcing priority order above |
| Current price per ticker | Market-data connector `quote` tool preferred; web search fallback, one per Active row |
| Date | Current session date |

## Sheet Schema

| Column | Type | Notes |
|---|---|---|
| Date Added | YYYY-MM-DD | When ticker entered hitlist |
| Ticker | Symbol | |
| Direction | calls / puts | Drives the tier logic. Must be one of the two |
| Verdict | 🟢/🟡/🔴/⚫ | From last validation |
| Thesis | Short text | The WHY |
| Re-Entry Trigger | Short text | The WHAT |
| Watch Zones | Comma list of bare numbers | See schema lock below |
| Calendar Context | Short text | 3 calendar layers compact |
| Trade Duration Expected | Short text | From movement zone |
| Status | Status value | Active / Triggered / Closed (Win) / Closed (Loss) / Expired / Stale |
| Last Reviewed | YYYY-MM-DD | Staleness clock |
| Notes | Short text | Flags, refusals, observations, tuning log |
| Alert Stage | WATCH-A / ALERT-B | Set by scheduled scans. This skill reads, never writes ARMED/TRIGGERED |
| Scan Price | Number | Stamped by scheduled scans |
| Scan Dist % | Text | Stamped by scheduled scans |
| Scan Flag | Tier flag | Priority 1 tier source |
| Scan Time | Text | Timestamp of last scan stamp |

**⚠️ Column-count conflict — partially resolved 2026-08-09.** Oliver confirmed the live header row: 17 columns (A-Q), matching this skill's count, not `gw-indicator-engine`'s old A-R (18) claim — that file was stale on column count and has been corrected. But the *composition* above still doesn't match the live sheet: the actual header has no `Date Added` column, and carries an undocumented `233 Hedge Note` column at Q (last column) that isn't in this table at all. **This table is not yet corrected** pending Oliver's answers on (1) what `233 Hedge Note` holds and (2) whether `Date Added` is dropped or tracked elsewhere. Read the header row before any write and use what the sheet actually has. Do not write positionally against any hardcoded count in this file.

### Schema lock on Watch Zones

- Comma-separated bare numbers only. No `$`, no labels, no ranges with dashes.
- Good: `107, 103, 96, 89, 81`
- Bad: `$107 (MA34), 103-104, ~96`
- Non-numeric tokens and any value ≤ 0 are flagged `bad_zone`; the engine continues with the valid ones. Zero valid zones = ⛔ DATA MISSING, not ranked.
- Zones do not need to be pre-sorted.

## The Workflow

### Step 1: Load the sheet
Read via the Google Drive connector's `read_file_content` tool with the sheet ID above. Tool names vary by session — search for `read_file_content` if not loaded.

Fallback:
> "I can't reach the sheet right now. Paste the current Active rows and I'll run the scan."

### Step 2: Filter to Active rows
Process only Status = Active.

### Step 3: Determine the Daily tier per Active ticker
Apply the sourcing priority order. Record the tier, an evidence one-liner (e.g. "Daily SRSI crossed up from 18, histo flipped +"), and the source used (scan stamp / email / computed / UNKNOWN).

### Step 4: Fetch current price per ticker
Prefer a `quote` tool, batched if supported. Fallback: one web search per Active ticker. Capture percent change today when available (enables the wrong-way flag). Cap at one lookup per Active row.

### Step 5: Run the proximity engine (within-tier sort only)

Build the input JSON and run the bundled script. Do not compute distances by hand.

```bash
python3 <this-skill's-directory>/scripts/hitlist_triage.py input.json
```

Stdlib only. If it cannot run at all, STOP and tell Oliver. No mental arithmetic.

**Engine v2 selects the zone by thesis direction:** calls get the nearest floor at or below price, puts the nearest lid at or above. v1 picked nearest-absolute regardless of direction and could point a calls setup at overhead resistance. If no zone exists on the correct side, v2 falls back to nearest-absolute and raises `no_zone_on_thesis_side` — treat that row as degraded and regenerate its zones.

**Verify before trusting this.** As of 2026-08-09 the bundled script was found to still be running v1 logic despite this description. Confirm `scripts/hitlist_triage.py` has actually been replaced with the corrected version before relying on `on_thesis_side` or `no_zone_on_thesis_side` in output. If those fields are absent from a run's output, the old script is still in place — flag it and do not trust `nearest_zone` for direction.

Use the engine's `distance_pct`, `nearest_zone`, `side`, `on_thesis_side`, `stale`, and `flags`. Its proximity buckets are the WITHIN-TIER sort key only. The tier ladder decides what gets pulled.

| Engine flag | Meaning | Oliver does |
|---|---|---|
| `stale` (Last Reviewed > 7 days) | ⏰ RE-VALIDATE | Re-run the validator before trusting zones or tier |
| `no_zone_on_thesis_side` | Zones are on the wrong side for the thesis | Regenerate watch zones from the SMA ladder |
| no price or no valid zones | ⛔ DATA MISSING | Fix the row or check manually |

Thresholds (`at_zone_pct`, `approaching_pct`, `stale_days`) overridable per run. Defaults 1.0, 3.0, 7.

### Step 6: Format the report, tier-first

Order: Tier 2 (by distance ascending), Tier 1 (same), then footers.

```markdown
# Daily Hitlist Scan — [DATE]

Daily went fresh on: [Tier 2 tickers in order] — pull these in AlchemCharts.
[If none:] No Tier 2 names today. Closest to fresh: [name], [tier], [what's missing].

## Summary
- Active: [n] | 🚨 Pull Today: [n] | 🟡 Building: [n] | ⚪ Hold: [n] | 🔴 Spent: [n] | ⏰ Re-Validate: [n] | ⛔ Data Missing: [n]

## 🚨 Pull AlchemCharts Today (Tier 2, in read order)
| Rank | Ticker | Dir | Tier Evidence | Price | Zone | Dist % | Note |
|---|---|---|---|---|---|---|---|

## 🟡 Building (Tier 1 — Daily reset in progress)
| Ticker | Dir | Tier Evidence | Price | Zone | Dist % |
|---|---|---|---|---|---|

## 🔴 Spent (do not chase)
[One line each: ticker, why spent, "wait for the next reset."]

## ⏰ Re-Validate (stale > 7 days)
## ⛔ Data Missing / TIER UNKNOWN
## ⚪ Hold (brief)

## Recommended Action
[1-3 steps. Lead with the top Tier 2 name. If no Tier 2, state what would promote the closest Tier 1 name.]
```

Keep Hold, Spent, and Data Missing short. The signal is the Tier 2 block.

### Step 7: Management commands

**Add ticker:** capture Ticker, Direction, Thesis, Re-Entry Trigger, Watch Zones (schema-locked), Calendar Context, Trade Duration. Default Status = Active, Last Reviewed = today. Read the sheet first, single-row `add_row`/`update_row` only, never the `_lines` variants, read back every write. **Never duplicate a ticker at any Status** — check the full sheet before adding.

**Update status:** set Status, set Last Reviewed = today. If Closed, prompt for outcome note.

**Remove ticker:** confirm first. Suggest Expired over delete to keep history.

### Step 8: Market context reminder

Always end with:
> "Market context reminder: before pulling AlchemCharts on any 🚨 ticker, run $INDU, $COMPQ, $SP500 SLI on the 233 first. If the indexes don't confirm direction, the trade is dead regardless of individual chart quality."

## Token Efficiency

| Limit | Reason |
|---|---|
| One price lookup per Active ticker | Cap usage |
| Tier computation only when no scan stamp or email signal exists | Priority order caps indicator calls |
| No chart pulls in this skill | Validator's job |
| Engine run is free | Local Python |
| More than 15 Active rows, ask before full scan | Suggest pruning Triggered/Closed |

> "Your hitlist has [n] active tickers. Want the top 10 by most recent Last Reviewed, or the full scan?"

## Critical Rules

1. Do not predict price. Report tier, distance, and action only.
2. Do not validate setups. Triage points at charts. It does not call entries.
3. Tier first, proximity second. Proximity never promotes across tiers.
4. Closed daily candles only. Never read a developing bar.
5. Never approximate the 233 from intraday data.
6. Tier 2 trigger stays strict (SRSI cross AND MACD histo flip) until five logged live mismatches justify review.
7. Never guess a tier. TIER UNKNOWN is a valid output.
8. Always end with the Gate 0 market context reminder.
9. **Never use textbook indicator parameters.** `gw-indicator-engine` is authoritative. Every GW parameter is Fibonacci.
10. **A FRESH_BULL / FRESH_BEAR token is not a qualifying cross on its own.** Check the %K value against the reset zone.
11. Read the sheet header row before writing. Do not write positionally against a hardcoded column count.
12. **Do not trust `nearest_zone`/`on_thesis_side` from `hitlist_triage.py` output until the 2026-08-09 corrected script is confirmed in place.** If those fields are missing from a run, the old v1 script is still deployed.

## Companion Skills

- **`gw-indicator-engine`** — authority for all indicator parameters, bar construction, watch-zone generation, and the Daily %K timing triage. Supersedes this file on any such question.
- `gw-directional-validator` — decides whether a setup is real. Run after this skill flags a name.
- `gw-movement-forecaster` — how many days a move has left.

