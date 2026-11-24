# Backlog — Excelerate Sports LLC

Ranked ideas and tasks not yet approved as projects. Reviewed Fridays by Operations.

Created 2026-08-24. This file was referenced by `AGENTS.md` and `ai-operating-system.md` but did not exist, so every instruction to "update the backlog" pointed at nothing.

**Rule:** an item sitting here is not approved and not owned. It becomes a project only when Oliver approves it and it gets a builder in `projects.md`.

---

## Ranked

| # | Item | Leg | Why it matters | Effort | Status |
|---|---|---|---|---|---|
| 1 | Record the Arena compensation structure decision | Arena | The `arena-team-consultation` skill enforces a securities/broker-dealer guardrail sourced from a decision that was never written down | Low | Needs Oliver only |
| 2 | Set Arena engagement pricing | Arena | Nothing can be quoted to a client until this exists | Low | Needs Oliver only |
| 3 | ~~Write workspace `CLAUDE.md`~~ | Entity | Root instruction file for Claude Code, mirroring `AGENTS.md`. Also the prerequisite for the voice agent. | Low | **DONE 2026-08-25** |
| 4 | Voice agent (backtalk) install | Entity | Voice control over the existing system. See `_AI-Collaboration` for the brief when written. | Medium | Not briefed |
| 5 | Local newsletter | OJF | Listed in `projects.md` as Backlog, builder Claude Code, platform undecided | Medium | Blocked on platform choice |
| 6 | Video pipeline (raw to clips) | OJF | Listed in `projects.md` as Backlog, builder Codex | High | Not briefed |
| 7 | Athlete spotlight / proof engine | OJF | Consent check reads from JotForm per `Legs/OJF/data-rules.md` | Medium | Not briefed |
| 8 | Arena positioning and proof points | Arena | `Legs/Arena/business-context.md` carries `[TBD]` markers that block any marketing for this leg | Medium | Needs client experience |
| 9 | Back up the business workspace | Entity | Drive folder created 2026-08-25 ("Excelerate Sports LLC - Workspace Backup" on `ojordan27@gmail.com`, decided). OJF decisions log uploaded via API. Google Drive for Desktop 129.0.1.0 installed and launched 2026-08-25. **Note: Drive for Desktop has no folder exclusion — back up the workspace whole.** See the folder's `READ-ME-FIRST-backup-setup.md`. | Low | **Needs Oliver: sign in, add the folder as a backup, turn on 2FA.** |
| 10 | Shoot coaching and facility photos | OJF | `Brand-Assets/` has 11 images of Oliver but none of him coaching an athlete, and no Fitness Factory facility shots. Both would materially improve ad creative. Athlete images require JotForm consent per `Legs/OJF/data-rules.md`. | Low | Needs a session with a camera |
| 11 | Wire `Brand-Assets/` into the OJF content skills | OJF | The 11 OJF skills reference no image source. Adding the path would let them propose specific visuals instead of copy alone. | Low | Ready to build |

---

## Deferred with a reason

| Item | Reason | Revisit when |
|---|---|---|
| Rename workspace root to the entity name | Breaks the Claude Code memory path, `Athlete-Hub` paths, and scheduled tasks | Arena has real client volume |
| Move OJF content into a `Legs`-style physical folder tree | Same breakage, no benefit while OJF is the only leg with files | Arena has real client volume |
| Obsidian vault as agent memory | Vault is effectively empty, and it sits in OneDrive where continuous writes cause sync conflicts. The working second brain is this workspace. | Only if a genuine note-taking need appears |
| `ai-memory-vault` install | Would install a competing source of truth against `_System`, and its `MEMORY.md` pointer collides with the existing Claude Code memory | Not planned |
| Visualizer and barehands | Demo value only, no business use identified | If a camera-facing content use appears |
