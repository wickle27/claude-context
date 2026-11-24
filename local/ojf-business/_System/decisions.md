# Decisions Log — Excelerate Sports LLC (entity level)

Entity-level decisions only: structure, ownership, legs, and cross-leg matters.
Newest first. Anything here overrides older files that say otherwise.

**Pricing, offers, and product decisions are per leg and live here:**

| Leg | Decisions file |
|---|---|
| OJF | `Legs/OJF/decisions.md` |
| Arena | `Legs/Arena/decisions.md` |

---

## 2026-08-25 — Workspace backup goes to the personal Google account (AUTHORITATIVE)

Confirmed by Oliver. The workspace backup lives on **`ojordan27@gmail.com`**, not the business account `coacholiver@oliverjordanfootball.com`.

**Reasoning (Oliver's):** the personal account is already the hub. It holds the documents for the business, trading, and personal life, and business account files route there. Splitting the backup onto a second account fragments the thing it is meant to consolidate.

**Considered and set aside:** business records containing minor data sitting on a personal Gmail rather than the business Workspace account. Raised before the decision; Oliver decided the consolidation benefit outweighs it for a solo operator.

**Consequent safeguards, now load-bearing:**
1. Two-factor authentication must stay on for `ojordan27@gmail.com`. That account is now a single point of failure for the business.
2. Link sharing stays off for the backup folder and everything under it.
3. Revisit if the business adds staff, takes a partner, or needs a formal data-handling posture. A personal account is right for a solo operator and wrong for a team.

**Note on ownership:** athlete waivers remain owned by the business account and shared to personal. The backup holds copies. Two accounts holding the data is redundancy, not a second source of authority.

**Drive location:** "Excelerate Sports LLC - Workspace Backup", containing `_System-Snapshots/` and `READ-ME-FIRST-backup-setup.md`. The 2.3 GB bulk still requires Google Drive for Desktop, excluding `Athlete-Hub\node_modules`.

---

## 2026-08-25 — Workspace `CLAUDE.md` created (AUTHORITATIVE)

Claude Code had no root instruction file; `AGENTS.md` governed Codex only. `CLAUDE.md` now carries the same governance plus the agent identity used by the voice agent. Default agent name is **ATLAS**, changeable in one line at the top of the file.

---

## 2026-08-24 — "Content Systems (AIF)" resolved as a shared asset library, not a business line (AUTHORITATIVE)

Confirmed by Oliver in chat. AIF was a working name with no specific meaning, created to hold photos of Oliver for making ads. It is **not** a third leg, not an entity, and not a separate brand.

**Resolution:** it is the missing visual asset layer for the content skills that already exist. None of the 11 OJF skills referenced an image source, so the skills wrote copy with no assets to draw on.

**Where it lives:** `Brand-Assets/` at workspace root, entity level rather than inside a leg, because images of Oliver serve OJF marketing, Arena materials, and personal-brand content alike. The leg determines the rules for the output, not the storage location.

**Built 2026-08-24:** 11 stills and 4 Live Photo clips, normalized to `oliver-<descriptor>.jpg`. Three source files were unextracted iCloud archives with the `.zip` extension stripped; they were extracted. One duplicate (`IMG_2455`) was removed. Source folder on the OneDrive Desktop is untouched and serves as the current backup.

**Personal brand:** no separate workspace or entity created. Oliver stated it falls under personal brand and/or football, and there is no distinct personal-brand business to separate. Revisit only if it develops its own economics.

**Out of scope:** `Desktop\Deal Scan` is a personal project unrelated to the business. It is not tracked in `_System` and needs no registry entry.

---

## 2026-08-24 — Arena consulting confirmed as a second leg under Excelerate Sports LLC (AUTHORITATIVE)

Confirmed by Oliver in chat.

Indoor/arena football team startup consulting is a distinct revenue leg operating under the same legal entity as OJF, not a side project and not part of OJF. It has its own customer (prospective team owners, B2B), its own voice, its own pricing, and its own data rules.

**Consequence:** `_System` is split into an entity layer (portable operating system) and a leg layer (`Legs/OJF/`, `Legs/Arena/`). Brand, voice, pricing, and data rules are per leg. Roles, routing, project ownership, and approval gates stay shared.

**Delivery process:** all Arena client deliverables route through the `arena-team-consultation` skill, which is the single source of truth for the 4-phase process and the fixed 7-category framework. Do not build Arena client documents ad hoc.

---

## 2026-08-24 — _System restructured into entity and leg layers (AUTHORITATIVE)

The operating system and the OJF brand book were previously fused in one flat folder, which meant OJF governance loaded for every task regardless of business line.

**Moved to `Legs/OJF/`:** `business-context.md`, `brand-voice.md`, `decisions.md`, `data-rules.md`, `routine-library.md` (was `ojf-routine-library.md`).
**Stayed at entity level:** `ai-operating-system.md`, `projects.md`, `approval-matrix.md`, `automations.md`, `operating-dashboard.md`, plus new entity-level `business-context.md`, `data-rules.md`, `decisions.md`, `backlog.md`, `README.md`.

Pre-split state preserved at `99_Archive/2026-08-24-system-split-snapshot/`. No OJF content was rewritten in the move; leg files carry an added scope header only.

**Physical workspace folders were not moved.** The folder is still `C:\Users\olive\OJF business folder` and all football content stays where it is. Renaming the workspace root would break the Claude Code memory path, `Athlete-Hub` paths, and scheduled tasks. Revisit when Arena has real client volume.

---

## 2026-07-11 — AI operating system adopted

Claude (Fable) defines projects and writes briefs; builds are assigned per project to Claude Code (connector/business work) or Codex GPT-5.6 (pure code work). One builder per project. Details in `ai-operating-system.md`.

---

## Open decisions (entity level)

| Decision | Needed from Oliver | Status |
|---|---|---|
| Arena compensation structure | Record the decision and its securities/broker-dealer boundary in `Legs/Arena/decisions.md` | Referenced by the `arena-team-consultation` skill but never written down. This is the gap most worth closing. |
| Arena pricing | Set engagement pricing or confirm it is quoted per client | Not started |
| Does Arena carry its own insurance / E&O | Confirm | Not started |
| Workspace root rename to entity name | Defer until Arena has client volume | Deferred 2026-08-24 |
