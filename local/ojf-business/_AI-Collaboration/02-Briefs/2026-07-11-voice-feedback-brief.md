# OJF Project Brief — Voice Feedback Loop

Status: APPROVED by Oliver 2026-07-11. Drafted 2026-07-11 by Claude (Fable).

## Business problem
Post-session feedback to parents is the highest-value touchpoint OJF has (retention, referrals, proof of value) but writing it manually for 6–7 athletes after a session doesn't happen consistently. Feedback is either late, generic, or skipped.

## Customer (who uses or pays)
Parents of current athletes (retention driver, not direct revenue). Oliver is the internal user.

## Desired result
Every athlete's parent receives specific, on-brand session feedback the same day, with under 10 minutes of Oliver's effort total for a full session group.

## Revenue or time-saving opportunity
- Retention: consistent feedback is the strongest justification for package renewals ($180–480/renewal per decisions.md pricing).
- Time: ~45–60 min of writing per session day reduced to one dictation + one approval pass.
- Downstream: session records become the data source for progress reports and the spotlight/proof engine.

## User experience (customer's view)
Parent gets a short personal email the evening of the session: what their athlete worked on, a specific win, the development focus, and simple homework. Signed by Coach Oliver, in his voice.

## Owner workflow (what Oliver does)
1. After sessions, dictate notes into the Claude mobile app (regular chat) — athlete names + what happened. No formatting needed.
2. Paste the transcript into Claude Code.
3. Review the generated parent email drafts in Gmail's Drafts folder.
4. Edit if needed, hit send. That's it.

## Inputs
- Oliver's dictated session notes (pasted transcript)
- Athlete/parent contact info: JotForm onboarding submissions (forms 261445562551053, 260155865128056) via Drive folder "Oliver Jordan Football Athlete Onboarding & Waivers" and the onboarding spreadsheet
- Existing session history in `Athletes\Session Records\` (grows over time)

## Outputs
1. Per-athlete session record: `Athletes\Session Records\<athlete-name>.md` — running log: date, focus, wins, development priority, homework, private coach notes
2. Per-athlete parent email draft in Gmail (via ojf-athlete-assessment skill) — private coach notes NEVER included
3. Updated homework noted in the session record for next-session reference

## Required integrations
Gmail (draft creation — VERIFIED 2026-07-11), Google Drive (read onboarding data — VERIFIED 2026-07-11), JotForm (form lookup — VERIFIED 2026-07-11). Claude mobile app for capture (no integration needed; manual paste).

## Human approval points
- Oliver approves and sends every email himself from Gmail Drafts. Nothing auto-sends.
- Promotion to auto-send only per `_System\automations.md` rule 1 (30 clean days + explicit promotion).

## Privacy requirements
All athletes are minors. Session records stay in the local workspace/Drive — never in published content. Private coach notes kept in the session record only, never in parent-facing output. Parent contact info verified against JotForm data, never guessed. Per `_System\data-rules.md`.

## Minimum viable version
Paste transcript → Claude Code parses athletes → writes/updates session records → creates Gmail drafts → Oliver sends. No SMS, no automation triggers, no dashboard.

## Future enhancements (explicitly deferred)
SMS delivery, automatic transcript ingestion (skip the paste step), homework hub links in emails, progress-report generation, spotlight/proof engine integration, athlete roster dashboard.

## Success measurement
- Feedback emails sent same-day for ≥90% of sessions over 2 weeks
- Oliver's total time per session group ≤10 minutes
- At least one parent reply/positive reaction in the first 2 weeks
- Session records exist for every trained athlete

## Assigned builder: Claude Code
## Required capabilities (files, connectors, deployment, approvals)
Gmail draft creation ✅, Drive read ✅, JotForm read ✅, workspace file write ✅ — all verified in the active session 2026-07-11.
## Builder verification (how the builder proves the result works)
First live run = tonight's 6–7 athlete session batch. Builder shows: session record files created, Gmail drafts present with correct parent addresses, no private notes leaked into drafts. Oliver confirms send.
## Non-owner rule
Codex may review and recommend; it does not edit these files.
