# OJF AI Collaboration Workspace

This folder is the controlled handoff area shared by Fable/Claude and Codex. It does not replace `_System`, which remains the authoritative source for OJF business context, decisions, data rules, automation rules, and project ownership.

## Workflow

1. Raw ideas and voice transcripts enter `01-Inbox`.
2. Fable/Claude turns an approved idea into a project brief in `02-Briefs`.
3. `_System/projects.md` assigns exactly one builder.
4. The assigned builder works in a dedicated project folder under `03-Active-Projects`.
5. The non-owner places recommendations in `04-Reviews` without editing the active implementation.
6. The builder records results in `05-Handoffs`.
7. Completed or cancelled materials move to `06-Archive` only after Oliver approves closure.

## Non-negotiable rules

- One builder owns each project.
- Both systems may read shared materials.
- Only the assigned builder edits an active project's implementation files.
- The non-owner reviews through a separate review document.
- Every project names its leg (OJF or Arena). See `_System/README.md`.
- `_System/projects.md` controls ownership, leg, and status.
- `_System/Legs/<leg>/decisions.md` controls pricing and business decisions **for that leg**. The entity `_System/decisions.md` covers structure and cross-leg matters only.
- `_System/Legs/<leg>/data-rules.md` controls that leg's safeguards: athlete, parent, minor, and consent for OJF; client confidentiality and the securities boundary for Arena. `_System/data-rules.md` is the entity baseline and never relaxes a leg rule.
- `_System/automations.md` controls approval gates.
- Oliver approves money, parent and client communication, publishing, minor-related content, and ownership changes.
- No AI may send, publish, purchase, deploy publicly, or change authoritative business rules merely because it can access the required tool.

## Folder map

- `01-Inbox` — raw transcripts, ideas, requests, and unstructured notes.
- `02-Briefs` — approved project briefs prepared for assignment.
- `03-Active-Projects` — implementation folders owned by one named builder.
- `04-Reviews` — read-only recommendations from the non-owner.
- `05-Handoffs` — build results, verification, limitations, and next actions.
- `06-Archive` — completed, cancelled, or superseded collaboration records.
- `Templates` — standard documents used by both systems.

## File naming

Use `YYYY-MM-DD-project-name-document-type.md`.

Examples:

- `2026-07-11-voice-feedback-brief.md`
- `2026-07-18-homework-hub-review.md`
- `2026-07-25-video-pipeline-handoff.md`
