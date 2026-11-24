# Data Rules — Excelerate Sports LLC

Entity-wide baseline for handling people's information. **This file is a floor, not a ceiling.**
Oliver approves any change to this file or to any leg's data rules.

---

## READ THIS FIRST

This file does not contain the full rules for any leg. Each leg's binding rules are separate and **always apply on top of this baseline**:

| Leg | Binding rules | Highest-risk content |
|---|---|---|
| **OJF** | `Legs/OJF/data-rules.md` | Minors. Almost every OJF athlete is a minor. |
| **Arena** | `Legs/Arena/data-rules.md` | Client business confidential information. |

**If you are doing OJF work, `Legs/OJF/data-rules.md` governs and nothing here relaxes it.**
Where this file and a leg file differ, the stricter rule applies.

---

## Entity-wide baseline

These apply to every leg without exception.

### Publishing

- No AI-generated facts in anything public. Local events, dates, locations, third-party programs, and competitor claims are verified before publishing.
- No performance guarantees, income claims, or outcome promises in any leg.
- Credential claims are exact. The entity uses **USATF Level 1**, not "Level 1 and 2." See `Legs/OJF/decisions.md` (2026-08-07).

### Approval

- Nothing sends to a customer, parent, prospect, or client without Oliver's approval, unless an automation has been explicitly promoted to auto-send and recorded in `automations.md`.
- Nothing publishes without Oliver's approval. See `approval-matrix.md`.

### Storage

- Business records stay in this workspace and in Drive. Not in AI chat histories. Not in third-party tools without Oliver's sign-off.
- Every AI builder reads from this workspace. No builder maintains its own separate database of people.
- Any exception to the storage rule must be written into the relevant leg's `data-rules.md` with its scope, its enforcement mechanism, and the date Oliver approved it.

### Out of scope for this workspace

- **Healthcare employment work is excluded from this workspace entirely.** No patient information, no protected health information, no employer-confidential material, in any folder, at any time, regardless of how it is labelled or de-identified.
- **Personal trading activity is excluded.** No account credentials and no order execution anywhere in this workspace.

---

## Why the split exists

OJF handles minors. Arena handles other people's business confidences. Both are serious, and they are serious in different ways. A single blended rule set would either under-protect the athletes or impose consent machinery on consulting work where it does not apply. Keeping them separate keeps each one sharp.
