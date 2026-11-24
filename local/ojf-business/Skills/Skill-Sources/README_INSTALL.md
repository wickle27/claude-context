# OJF Skill Merge — Installation Guide

This package contains three deliverables built from your existing OJF skill stack, the Voice Update for Existing Client Communications (April 2026), and the coreyhaines31/marketingskills frameworks (MIT licensed).

---

## What's In This Package

| File | What It Is | Action |
|---|---|---|
| `INSERT_INTO_ojf-brand-system.md` | A new section to add to your existing `ojf-brand-system` skill | Paste into existing file |
| `ojf-parent-communications/SKILL.md` | New skill, built from scratch on the Voice Update foundation | Replace or create new |
| `ojf-landing-page-cro/SKILL.md` | New standalone skill for landing page audits and optimization | Add as new skill |

---

## Installation Steps

### Step 1 — Add Copywriting Frameworks to Brand System

1. Open your current `ojf-brand-system/SKILL.md`
2. Open `INSERT_INTO_ojf-brand-system.md` from this package
3. Copy everything between `--- BEGIN INSERT ---` and `--- END INSERT ---`
4. Paste it at the very bottom of `ojf-brand-system/SKILL.md`, after the AI Prompt Instruction Block
5. Save
6. Re-upload to Claude (Settings → Capabilities → Skills, or your usual install path)

This adds a "Copywriting Frameworks" section that complements your existing brand voice rules with structural frameworks for landing pages, headlines, CTAs, and section architecture.

### Step 2 — Install New Parent Communications Skill

This is a brand new build, not a merge. The Voice Update you uploaded establishes stricter rules than the older parent-communications content.

1. Take the `ojf-parent-communications/` folder from this package
2. Zip the folder (the folder itself, with `SKILL.md` inside)
3. Upload to Claude as a new user skill
4. If you have an old version of `ojf-parent-communications` installed, replace it

This new skill includes:
- All Voice Update rules as foundational requirements
- The 11-step Approved Email Framework with the Dom Femia reference template
- Eight communication types (re-enrollment, balance alert, welcome, reminder, missed session, upgrade pitch, vacation, check-in)
- Email sequence architecture (welcome, nurture, re-engagement)
- Subject line rules and length targets
- Pre-send quality check

### Step 3 — Install New Landing Page CRO Skill

1. Take the `ojf-landing-page-cro/` folder from this package
2. Zip the folder
3. Upload to Claude as a new user skill

This skill activates whenever you ask Claude to audit, review, or build any OJF landing page or funnel step. It defers to `ojf-brand-system` for voice and identity, and provides the CRO frameworks on top.

---

## Important Notes

### Pricing Discrepancy Flagged

Three different pricing structures exist across your skill stack and memory:

1. **Brand system file:** Playmaker $160 / $280 monthly, Elite $200 / $350 monthly
2. **Old parent-comms file:** Playmaker $175 month-to-month / $160 commitment, Elite $50 drop-in / $570 12-pack / $1,080 24-pack
3. **Voice Update (April 2026):** Elite Academy summer membership client loyalty rates $180 / $315 monthly

Before sending any pricing-based email, confirm which tier and program applies. The new parent-communications skill explicitly does not invent pricing. It asks Coach Oliver to confirm or pulls from a confirmed table.

**Recommended next step:** Reconcile pricing across all three sources into a single authoritative table inside `ojf-brand-system`. Until then, treat Coach Oliver's verbal confirmation as the only valid source.

### Voice Update Scope

The Voice Update applies to **existing client communications**. Re-enrollment, retention, renewal, relationship-building emails. It does not apply to:

- Cold landing page copy (uses brand-system marketing voice)
- Social media content (uses content-creator voice)
- Lead magnets and prospect-facing material (uses brand-system marketing voice)

The new `ojf-parent-communications` skill enforces Voice Update rules. The new `ojf-landing-page-cro` skill follows brand-system rules instead.

### Skill Layering

After installation, your active OJF skill stack will be:

1. `ojf-brand-system` (master reference, with new Copywriting Frameworks section)
2. `ojf-athlete-assessment` (existing, unchanged)
3. `ojf-parent-communications` (rebuilt from Voice Update plus email sequence frameworks)
4. `ojf-content-creator` (existing, unchanged)
5. `ojf-landing-page-cro` (new)

Where conflicts exist between skills, the priority order is:

1. Voice Update rules (binding for client comms)
2. `ojf-brand-system` (binding for all OJF content)
3. Domain-specific skill (athlete-assessment, parent-comms, content-creator, landing-page-cro)
4. External framework guidance (Corey Haines marketing frameworks)

### Source Attribution

All three deliverables include source attribution footers crediting:
- The Voice Update for Existing Client Communications (April 2026, your approved framework)
- coreyhaines31/marketingskills (MIT licensed)

This satisfies MIT license attribution requirements and gives you a paper trail for future updates.

---

## Test Plan After Installation

Run these three test prompts after installing to verify everything works:

1. **Brand system test:**
   *"Write a headline for the Playmaker Academy landing page."*
   Expect: A specific, audience-named, outcome-focused headline that follows the new framework rules and the existing brand voice.

2. **Parent communications test:**
   *"Write a re-enrollment email for an Elite Academy athlete named Tyler whose mom is named Sarah and who has three sessions remaining."*
   Expect: Output that follows the 11-step Approved Email Framework exactly, with no em dashes, no bullets in pricing, "three" spelled out, "Client loyalty rates:" label, and the fixed "Thank you, / Coach Oliver" sign-off.

3. **Landing page CRO test:**
   *"Audit the Playmaker Academy program page on my Systeme.io funnel."*
   Expect: Output structured by the five-stage audit framework, with a section-by-section table and top three ranked changes.

If any of these tests produce output that drifts from the expected format, the skills need adjustment. Send the test output back and I will tighten the skill instructions.
