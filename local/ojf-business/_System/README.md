# _System — Excelerate Sports LLC

Source of truth for how the business runs and how AI tools work inside it.
Last restructured: 2026-08-24 (operating system split from leg-specific brand records).

---

## How this folder is organized

`_System` has two layers. Read both. The leg layer is the one that changes per business line.

### Layer 1 — Entity (this folder)

Portable operating system. Applies to every leg, every builder, every project.

| File | Contains |
|---|---|
| `ai-operating-system.md` | Roles, tool routing, model routing, project flow, brief template |
| `projects.md` | Project registry and builder ownership, across all legs |
| `approval-matrix.md` | What AI may prepare vs. what Oliver must approve |
| `automations.md` | What runs automatically and its approval gate |
| `data-rules.md` | Entity-wide data baseline, and a router to each leg's binding rules |
| `decisions.md` | Entity-level decisions, and a router to each leg's decisions |
| `backlog.md` | Ranked ideas not yet approved as projects |
| `operating-dashboard.md` | Weekly Operations review and scorecard |
| `Plans/` | Strategic plans |

### Layer 2 — Legs (`Legs/<leg>/`)

Brand and business records specific to one revenue line.

| Leg | Folder | What it is | Customer |
|---|---|---|---|
| **OJF** | `Legs/OJF/` | Oliver Jordan Football Performance. Youth and high-school football performance training. | Parents of athletes (B2C) |
| **Arena** | `Legs/Arena/` | Indoor/arena football team startup consulting. | Prospective team owners (B2B) |

Each leg carries the same four files: `business-context.md`, `brand-voice.md`, `decisions.md`, `data-rules.md`.

### Shared resources (workspace root, not `_System`)

| Folder | What it is |
|---|---|
| `Brand-Assets/` | Images and clips of Oliver, available to every leg and to personal-brand content. See its `README.md` for usage rules. |
| `_AI-Collaboration/` | Intake, briefs, active projects, reviews, handoffs |

---

## Reading order for any task

1. `ai-operating-system.md` — how work is routed and who owns it
2. `projects.md` — is this already owned by a builder
3. **The relevant leg's folder** — brand, voice, pricing, and data rules for that line
4. `approval-matrix.md` and `automations.md` — what needs Oliver before it goes out

**Identify the leg before producing anything.** OJF and Arena have different customers, different voice, and different pricing. Do not carry facts, tone, or prices across legs.

---

## Precedence

1. A leg's `data-rules.md` is binding and never relaxed by an entity-level file.
2. Where entity and leg rules conflict, **the stricter rule applies**.
3. A leg's `decisions.md` is authoritative for that leg's pricing, offers, and products.
4. `decisions.md` at entity level governs structure, ownership, and cross-leg matters only.

---

## Change rules

- Oliver approves any change to a `data-rules.md` file at either level.
- One writer per file. Claude Code applies edits; Codex proposes them. This prevents drift.
- Superseded files are archived, never deleted. Snapshot convention: `99_Archive/YYYY-MM-DD-<reason>/`.
- The pre-split state is preserved at `99_Archive/2026-08-24-system-split-snapshot/`.
