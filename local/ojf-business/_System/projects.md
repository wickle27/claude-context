# Project Registry — Excelerate Sports LLC

This is the source of truth for project ownership across every business leg. One builder owns each project. The other AI may review and recommend changes but does not edit the project files.

**Every project names its leg.** The leg determines which brand, pricing, and data rules apply. See `_System/README.md`.

| Project | Leg | Status | Builder | Brief | Last result | Next action |
|---|---|---|---|---|---|---|
| Voice feedback | OJF | Ready | Claude Code | [Approved 2026-07-11](../_AI-Collaboration/02-Briefs/2026-07-11-voice-feedback-brief.md) | Gmail, Drive, JotForm access verified 2026-07-11; brief approved by Oliver | First live run with tonight's session batch (doubles as build verification) |
| Homework Hub | OJF | Ready | Codex | [Approved 2026-07-11](../_AI-Collaboration/02-Briefs/2026-07-11-homework-hub-brief.md) | Brief approved by Oliver; Netlify access NOT yet verified in a Codex session | Oliver hands brief to Codex → Codex verifies Netlify access → audits movement assets → builds MVP |
| Video pipeline | OJF | Backlog | Codex | Pending | - | Define minimum viable processing workflow |
| Local newsletter | OJF | Backlog | Claude Code | Pending | - | Select sending platform and approved local sources |
| Athlete HQ | OJF | Testing | Claude Code | Confirmed current app via chat 2026-11-16 (GitHub `athletehq`; roadmap in repo `docs/ROADMAP.md`) | Phase 1 built, not live. Phase 2 (check-in roster, session plan and recap, progress view, edit and archive, family schedule type) built and tested on branch `claude/phase-2-in-person-enhancers` 2026-11-16: 47 automated tests pass. Not deployed, not tapped through on a phone. | Oliver sets up Cloudflare, Resend, and DNS per the repo README, then reviews and merges the Phase 2 branch |
| Athlete Hub (Supabase) | OJF | Paused | Claude Code | Approved via chat 2026-08-16 (plan: `Athlete-Hub/SETUP.md` + `Legs/OJF/decisions.md`) | MVP built 2026-08-16: coach roster/workouts/attendance, parent login with RLS-isolated per-family data. Build verified locally (typecheck + build + dev-server render); auth/attendance/workout flows not yet tested against a live Supabase project. | Paused 2026-11-16: Oliver confirmed this was a different product and is not current. Superseded by Athlete HQ. No action. |
| _System entity/leg split | Entity | Testing | Claude Code | Approved via chat 2026-08-24 | Split completed 2026-08-24: entity layer in `_System/`, leg layer in `_System/Legs/`. Arena leg scaffolded. Pre-split snapshot in `99_Archive/2026-08-24-system-split-snapshot/`. Not yet exercised by a real task in either leg. | Oliver reviews `_System/README.md`, then run one OJF task and one Arena task to confirm nothing broke |
| Arena leg activation | Arena | Briefing | — | Pending | Scaffold created 2026-08-24 with `[TBD]` markers | Oliver records compensation structure and engagement pricing in `Legs/Arena/decisions.md` — both block any client quoting |

## Status definitions

- **Backlog:** Worth considering but not approved for implementation.
- **Briefing:** Requirements and success measures are being defined.
- **Ready:** Brief approved and required capabilities verified.
- **Building:** Assigned builder is implementing it.
- **Testing:** Oliver and the builder are verifying the workflow.
- **Live:** Working in the business.
- **Paused:** Intentionally stopped with the reason recorded.

## Ownership rules

1. Oliver approves the assigned builder before a project moves to **Ready**.
2. The assigned builder verifies required connectors and access before building.
3. Only the assigned builder edits project implementation files.
4. A reviewer returns recommendations in a review document or chat; it does not directly edit the implementation.
5. Ownership changes must be recorded here before another builder continues the work.
6. Every completed build must include what changed, how it was tested, known limitations, and the next recommended action.
