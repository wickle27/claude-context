# AI Operating System — Excelerate Sports LLC

How Oliver's AI tools divide the work. This file is the source of truth for **which tool and which model gets which job**. It applies to every business leg. Last updated: 2026-08-24.

---

## Step zero: identify the leg

Excelerate Sports LLC runs two revenue legs. Before producing anything, determine which one the work belongs to, then read that leg's folder.

| Leg | Business | Customer | Truth files |
|---|---|---|---|
| **OJF** | Oliver Jordan Football Performance | Parents of youth and high-school athletes (B2C) | `Legs/OJF/` |
| **Arena** | Indoor/arena football team startup consulting | Prospective team owners (B2B) | `Legs/Arena/` |

Each leg carries its own `business-context.md`, `brand-voice.md`, `decisions.md`, and `data-rules.md`.

**Never carry pricing, voice, or proof points across legs.** OJF proof is training proof; it is not consulting proof. Arena pricing is not OJF pricing. Where an entity rule and a leg rule differ, the stricter one applies.

If a request does not clearly belong to one leg, ask before building. Do not guess.

---

## Simplified execution model

The entity operates with one shared source of truth, one intake path, and three execution roles. These roles may be performed by Claude, Codex, or a future specialized agent; the role is more important than the tool.

| Role | Owns | Must not do |
|---|---|---|
| **Operations** | Intake, prioritization, project briefs, routing, status, and handoffs | Build every deliverable itself or override approved business decisions |
| **Builder** | The one approved deliverable in the assigned brief | Expand scope, create competing work, or edit another builder's owned implementation |
| **Reviewer** | Brand, pricing, safety, source-of-truth, and readiness review | Publish, send, or change authoritative decisions without Oliver's approval |

### One project flow

`01-Inbox → 02-Briefs → 03-Active-Projects → 04-Reviews → 05-Handoffs → 06-Archive`

- Every material request enters through Operations.
- Only one builder owns an active project stage at a time.
- The Builder works in its assigned working lane; ChatGPT/Codex work belongs in `_AI-Collaboration/ChatGPT`, while Claude work belongs in `_AI-Collaboration/Claude`.
- A reviewed and approved asset may move to its designated shared business folder. No work-in-progress belongs in the shared final folders.
- The templates in `_AI-Collaboration/Templates` are required for projects that affect revenue, public communications, products, systems, or parent/athlete information.

### Strategic priority

`_System/Plans/2026-08-07-OJF-master-summary.md` is the operating plan for the August 2026–April 2027 period. Operations selects one current revenue priority from that plan before initiating new work. If a request does not protect local revenue, advance an active funnel, complete a sellable product, or create a repeatable operating system, it belongs in the backlog.

---

## The Division of Labor

| Role | Tool | Job |
|---|---|---|
| **Strategist / Definer** | Claude (Fable) in Claude Code desktop app | Turns Oliver's ideas into decisions and briefs. Owns "should we build this and what exactly is it?" |
| **Builder A — business systems** | Claude Code (this workspace) | Anything touching connected services: Gmail, Drive, JotForm, Calendly, Stripe, Netlify, Canva, Zapier, Meta Ads. Also all OJF-branded content (skills live here). |
| **Builder B — code-heavy builds** | Codex (GPT-5.6) | Standalone code projects: scripts, websites built from scratch, video-processing pipeline, anything that's mostly programming rather than business integration. |
| **Oliver** | — | Approves anything involving money, parents, minors, or publishing. Tests things in the real business. |

**Key rule:** one builder per project, never both. `projects.md` records which builder owns each active project, and which leg it belongs to.

**Capability check:** before assigning a builder, verify in the active session that it can access every required file, connector, deployment target, and account. A service mentioned in memory or listed as available is not proof that it is currently authorized.

**Non-owner rule:** the other AI may review the project and propose changes, but it must not edit the project files unless Oliver formally reassigns ownership in `projects.md`.

**Why Claude Code isn't just the strategist:** unlike a chat-only assistant, Claude Code in this workspace can read/write files and use Oliver's connected services directly. So the original "Fable defines, Codex builds" split becomes: *Claude defines everything; the builder is whichever tool has the right access.* Connector-driven work stays here; pure-code work goes to Codex.

---

## Model Routing (Claude side)

| Model | Use for | Examples |
|---|---|---|
| **Fable 5** | Judgment-heavy, high-stakes, or multi-step strategic work | Project briefs, pricing/offer decisions, weekly review, anything ambiguous, complex multi-service builds |
| **Opus** | Substantial build sessions where the plan is already clear | Building an approved workflow, long automation setup, big content systems |
| **Sonnet** | Fast, routine, template-driven output | Single captions, parent emails from existing templates, batch social content, quick edits |

Rule of thumb: **deciding → Fable, building → Opus, producing → Sonnet.** When in doubt, one tier up costs little; a wrong pricing email costs trust.

## Model Routing (Codex side)

GPT-5.6 in Codex handles all Codex work — no routing decision needed there. Give it briefs, not open-ended brainstorms (it will re-plan instead of building).

---

## The Handoff: Project Brief

Every idea that becomes a project gets a brief before any building starts. Claude (Fable) writes it; the assigned builder executes it. Use `_AI-Collaboration` for inbox items, briefs, active project work, reviews, and handoffs. `_System` remains authoritative for ownership, decisions, safeguards, and automation status.

```
# Project name
## Leg (OJF | Arena | Entity)
## Business problem
## Customer (who uses or pays)
## Desired result
## Revenue or time-saving opportunity
## User experience (customer's view)
## Owner workflow (what Oliver does)
## Inputs (files, forms, recordings available)
## Outputs (what the system produces)
## Required integrations
## Human approval points (what Oliver reviews before send/publish)
## Privacy requirements (per the leg's data-rules.md)
## Minimum viable version
## Future enhancements (explicitly deferred)
## Success measurement
## Assigned builder: Claude Code | Codex
## Required capabilities (files, connectors, deployment, approvals)
## Builder verification (how the builder proves the result works)
## Non-owner rule (review only; no edits)
```

---

## Interfaces — where Oliver works

- **Claude Code desktop app** (this) — primary. Chat here for strategy AND builds. No need for VS Code; Oliver never needs to touch code directly.
- **Claude mobile app** — voice capture on the go: session notes, ideas. Ideas get pasted or restated here to become briefs.
- **Codex app/CLI** — point it at this same folder (`C:\Users\olive\OJF business folder`) so it reads `_System\` for context. Paste the brief, let it build.
- **VS Code** — not needed. Only relevant if Oliver ever wants to inspect code himself.

---

## Weekly Rhythm

- **During the week:** capture ideas by voice (mobile), run session feedback workflow, produce content (Sonnet).
- **Friday (Fable):** "Review this week's ideas and results. Rank top items by revenue, retention, time saved, effort." Update `backlog.md`.
- **Monday:** hand the top approved item to its assigned builder with a brief.
- **Month end (Fable):** review offers, feedback, revenue vs the $3–5k/month goal; pick next month's priority; update `decisions.md`.

---

## Source-of-Truth Files

Two layers. Read both. See `_System/README.md` for the full map.

### Entity level (`_System/`) — applies to every leg

| File | Contains | Maintained by |
|---|---|---|
| `ai-operating-system.md` | This file. Roles, routing, project flow, brief template | Claude Code |
| `projects.md` | Project registry and builder ownership across all legs | Claude Code |
| `approval-matrix.md` | What AI may prepare vs. what Oliver must approve | Claude Code |
| `automations.md` | What runs automatically, approval gates | Claude Code |
| `data-rules.md` | Entity data baseline, and a router to each leg's binding rules | Claude Code — Oliver approves changes |
| `decisions.md` | Entity-level decisions (structure, legs, ownership) | Claude Code |
| `business-context.md` | The entity and its legs | Claude Code |
| `backlog.md` | Ranked ideas and tasks | Claude Code, reviewed Fridays |
| `operating-dashboard.md` | Weekly Operations review and scorecard | Claude Code |
| `Skills/Skill-Sources/OJF_Skills_INDEX.md` | Claude skill directory (versions, status) | Claude Code |

### Leg level (`_System/Legs/<leg>/`) — applies to one business line

| File | Contains |
|---|---|
| `business-context.md` | Who this leg is, who it serves, positioning |
| `brand-voice.md` | How this leg sounds |
| `decisions.md` | **Authoritative pricing, offers, and product decisions for this leg** |
| `data-rules.md` | **Binding data rules for this leg. Never relaxed by an entity file.** |

Codex reads these; it proposes edits but Claude Code applies them (one writer per file prevents drift).
