# Workspace Instructions for Codex — Excelerate Sports LLC

## Step zero: identify the leg

This workspace serves two revenue legs under one entity. Determine which one the work belongs to before reading anything else. If it is not clear, ask. Do not guess.

| Leg | Business | Customer | Truth files |
|---|---|---|---|
| **OJF** | Oliver Jordan Football Performance | Parents of youth and high-school athletes (B2C) | `_System/Legs/OJF/` |
| **Arena** | Indoor/arena football team startup consulting | Prospective team owners (B2B) | `_System/Legs/Arena/` |

Never carry pricing, brand voice, or proof points from one leg to the other.

## Required context

Start with `_System/README.md`, which maps the whole folder.

**Entity level — applies to every leg (`_System/`):**

- `ai-operating-system.md` for roles, routing, and the project brief template.
- `projects.md` for project status, leg, and builder ownership.
- `approval-matrix.md` for what may be prepared vs. what Oliver must approve.
- `automations.md` for approval gates and automation status.
- `data-rules.md` for the entity data baseline and the router to each leg's binding rules.
- `decisions.md` for entity-level decisions (structure, legs, ownership).
- `backlog.md` when prioritizing or proposing new work.

**Leg level — read the folder for the leg you are working in (`_System/Legs/<leg>/`):**

- `business-context.md` for that leg's business, customers, and positioning.
- `brand-voice.md` for that leg's customer-facing language.
- `decisions.md` for that leg's **authoritative pricing and business decisions**.
- `data-rules.md` for that leg's **binding data rules**. For OJF this covers athletes, parents, minors, and consent. For Arena it covers client confidentiality and the securities boundary.

**Precedence:** a leg's `data-rules.md` is never relaxed by an entity file. Where entity and leg rules conflict, the stricter rule applies.

**Arena deliverables:** all Arena client documents route through the `arena-team-consultation` skill. Do not build them ad hoc.

## Project ownership

- Use `_AI-Collaboration` as the shared handoff area for inbox items, briefs, active projects, reviews, and build handoffs.
- For all Codex-created working materials, use `_AI-Collaboration/ChatGPT` as the default working lane.
- Save in-progress work only in the corresponding `drafts`, `research`, or `handoffs` subfolder; promote work to a shared business folder only after Oliver approves it.
- Treat `_AI-Collaboration/Claude` as read-only. Do not create, edit, move, rename, or delete files there.
- Do not move, rename, delete, or reorganize shared OJF business files unless Oliver explicitly asks.
- Treat `_System` as authoritative; the collaboration folder does not override its decisions or safeguards.
- Work only on projects assigned to **Codex** in `_System/projects.md`, unless Oliver explicitly assigns a new project in the current conversation.
- Do not edit implementation files owned by Claude Code.
- You may review another builder's work when asked, but return recommendations without modifying its files.
- Before building, verify that the active Codex session can access all required files, connectors, accounts, and deployment targets.
- If required authority or access is missing, stop before creating a competing workaround and explain the exact blocker.

## Business safeguards

- Do not change pricing, offers, brand policy, consent rules, or other authoritative business decisions without Oliver's approval.
- Do not send parent, athlete, or client communications, publish content, spend money, or expose information about minors or client business confidences without the approval required by `_System/automations.md`, `_System/approval-matrix.md`, and the relevant leg's `_System/Legs/<leg>/data-rules.md`.
- Keep private coach notes separate from parent-facing output.
- Verify local events, dates, schedules, and third-party claims before publishing them.

## Implementation standard

- Reuse existing OJF assets before creating duplicates.
- Build the smallest useful version defined by the approved project brief.
- Preserve unrelated files and user changes.
- Test the result in proportion to risk before declaring completion.
- At handoff, report what changed, how it was verified, known limitations, and the next recommended action.
- Propose updates to `_System` records when appropriate; do not silently change authoritative business decisions.
