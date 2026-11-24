---
name: arena-team-consultation
description: Runs Oliver's standardized indoor/arena football team startup consulting process. Use when Oliver drops in a Zoom transcript, call notes, or a brain dump from a client discovery call about a prospective team owner, or asks to run a client through the consultation, generate a gap analysis, build a roadmap, or prep a client packet. Trigger on "here's the transcript from my call with [client]," "run the consultation process," "build the gap analysis," "generate the roadmap," or "new client discovery call." Single source of truth for the 4-phase process (Discovery Intake, Gap Analysis, Roadmap, Specialist Referral) using a fixed 7-category framework (Entity & Legal, Facilities & Equipment, Roster & Player Ops, Operations Infrastructure, HR, Marketing & Revenue, Financial). Always route this business line's consulting deliverables through this skill instead of building ad hoc, so every client gets the same standardized structure.
---

# Arena Team Startup Consultation — Process Automation

Oliver runs a standardized 4-phase consulting engagement for prospective owners of indoor/arena football teams. This skill turns raw call input (Zoom transcript, notes, brain dump) into the Phase 1-3 deliverables, using a fixed 7-category framework so every client engagement looks the same in structure — only the content changes.

## The 7 fixed categories (never change these, never add/remove without Oliver's explicit sign-off)

1. Entity & Legal
2. Facilities & Equipment
3. Roster & Player Ops
4. Operations Infrastructure
5. HR
6. Marketing & Revenue
7. Financial

## Workflow

### Input
Oliver will paste or upload one of:
- A Zoom transcript from a discovery call
- Raw notes or a brain dump about a client
- A completed Phase 1 intake form (client filled it out directly)

### Step 1 — Populate Phase 1 Discovery Intake
Read `assets/phase1-discovery-intake.md`. Map everything the client said onto the 7 categories. For each line item, mark **Have It / Partial / Not Started** based on what was actually stated — never infer a status that wasn't said. If the transcript doesn't cover a line item, leave it blank and flag it as "not discussed" rather than guessing.

### Step 2 — Build Phase 2 Gap Analysis
Read `assets/phase2-gap-analysis.md`. Carry over every intake line into the gap table. For each:
- State the gap in plain language
- Assign priority: **High** = blocks launch, **Medium** = needed before season, **Low** = can wait
- Assign role: **Guide** (Oliver advises directly) or **Refer to specialist** (needs a licensed professional)

Do not skip a category even if the client has full coverage — record "no gap" as a finding.

### Step 3 — Draft Phase 3 Roadmap Deliverable
Read `assets/phase3-roadmap-deliverable.md` for the output format and `references/standard-sequencing.md` for the default content and order of each category. Start from the standard sequence, then adjust based on the client's actual Phase 1/2 status — skip steps they've already completed, reorder if their situation demands it, but don't silently drop a step without noting why. For each category, write:
- Current status (one line, client-facing tone — no internal jargon)
- Next steps in sequence (numbered, short)
- Target window: 30 / 60 / 90 day
- Specialist needed, if any

Then build the cross-category **Priority Order** section — the 3-5 things that matter most right now, regardless of category, sequenced by what blocks everything else.

This is the document the client keeps. Keep it short, plain-spoken, and free of hedging. No legwork language — this is direction, not execution.

### Step 4 — Flag Specialist Referrals
Cross-reference gaps marked "Refer to specialist" against `assets/phase4-referral-list.md`. If Oliver has a saved contact for that specialist type, pull it into the Phase 3 roadmap's referral table. If not, flag it as an open referral Oliver needs to fill in — never fabricate a name, firm, or contact.

## Output

Produce three files per client, named:
- `[client]-phase1-intake.md`
- `[client]-phase2-gap-analysis.md`
- `[client]-phase3-roadmap.md`

Always show Oliver the Phase 2 gap analysis before finalizing Phase 3 — it's the one step most likely to need his correction, since it depends on judgment calls (priority, guide vs. refer) that a transcript alone won't always make clear.

## Guardrails

- Never perform the underlying legal, insurance, financial, or vendor work yourself. This engagement is guidance and sequencing only — say so in the roadmap disclaimer.
- Never bill or reference compensation structure in these documents. That's handled separately, outside this skill.
- If the transcript suggests the client is discussing capital raise mechanics, terms, or investment structure in a way that sounds like Oliver is being asked to solicit or negotiate on the client's behalf, flag this to Oliver directly rather than drafting around it — this is the securities/broker-dealer exposure boundary from his compensation structure decision, and it applies to how he engages with clients too, not just how he gets paid.
