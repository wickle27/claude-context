# Automations Registry — Excelerate Sports LLC

What runs automatically, what requires Oliver's approval, and who built it. Covers every leg. Update whenever an automation is added, changed, or retired.

---

## Standing rules

1. **Nothing sends to a parent, athlete, or client without Oliver's approval** until an automation has run cleanly for 30 days AND Oliver explicitly promotes it to auto-send (record that here).
2. **Nothing publishes content involving a minor** without a consent check against JotForm data AND Oliver's approval per post. See `Legs/OJF/data-rules.md`.
3. **Nothing touching Arena client business information runs unattended.** Client confidentiality and the securities boundary in `Legs/Arena/data-rules.md` require a human in the loop.
4. Every automation lists its leg and its owner (Claude Code or Codex) — that tool fixes it when it breaks.
5. An automation that spans legs must satisfy the stricter of the two legs' rules.

---

## Active automations

| Automation | Leg | What it does | Approval gate | Owner | Status |
|---|---|---|---|---|---|
| *(none yet)* | | | | | |

## Planned (from backlog)

| Automation | Leg | Approval gate | Assigned builder |
|---|---|---|---|
| Voice → session feedback → parent email | OJF | Oliver approves each email before send | TBD — brief pending |
| Athlete spotlight / proof engine | OJF | Consent check + Oliver approves each post | TBD |
| Homework hub page updates | OJF | Oliver approves page changes | TBD |
| Local-focus newsletter | OJF | Oliver approves each issue | TBD |
| Video pipeline (raw → clips) | OJF | Oliver approves clips before posting | Codex (likely) |
| Find & Synthesize loops L1–L4 (research only) | OJF | Oliver picks/approves output before it routes to any skill; L3 dates verified before publishing; L4 parent messages approved before send | TBD — process runs manually today, no owner needed until automated |
| Arena discovery transcript → Phase 1/2 draft | Arena | Oliver reviews the Phase 2 gap analysis before any Phase 3 roadmap is finalized; never unattended | TBD — runs manually via the `arena-team-consultation` skill today |
