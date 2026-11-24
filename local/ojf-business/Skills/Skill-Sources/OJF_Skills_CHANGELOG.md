# OJF Skills Changelog

All notable changes to the OJF skill stack. Newest entries at top.
Format: Added (new skills), Changed (updated skills), Flagged (items requiring action), Archived (retired skills).

---

## 2026-09-28

### Changed

- **ojf-brand-system** (v3.0 → v4.1) — Pricing reset. Monthly membership is the primary offer (Playmaker $170, Elite $225). Flex Packs: Playmaker $50/$200/$360/$500, Elite $60/$240/$440/$600. Private $80 flat. Semi-Private Partner $140/session per pair, $560 4-pack. 15% sibling discount on monthly and Flex only. AthleteHD Basic included; Plus not launched. Membership and cancellation policy added. Semi-private vs group presentation rules added. Summer Flex Clinic and "no monthly contract" wedge retired. Nike SPARQ confirmed. Source copy: `Skills/Skill-Sources/ojf-brand-system/SKILL.md`.

### Flagged

- **ojf-sales-enablement** and **ojf-parent-communications** carry their own pricing references from 2026-07-06 ($70 private, Summer Flex model, flex pack expiration alerts). Must be realigned to brand-system v4.1 before use in sales or parent messaging.
- **Group size** conflicts: brand-system says 10 max, Project description says 8, `Legs/OJF/business-context.md` says 4 to 6. Needs Oliver's confirmation.
- Claude Project instructions replaced; text saved at `_System/Legs/OJF/2026-09-28-ojf-project-instructions.md`.

## 2026-07-06

### Changed (full stack alignment pass — files in Skills/2026-07-06-skill-updates/)

- **ojf-brand-system** (v2.0 → v3.0) — Now the single source of truth for pricing and business facts. Regular rates confirmed by Coach Oliver ($160 Playmaker, $200 Elite, $70 private). Summer Flex Clinic offer and full pack pricing added. Address corrected to 223 E Broadway. Credentials updated (NCAA All-American, Nike SPARQ, 56+ CoachUp reviews, 30+ college advancements). Digital product + funnel ecosystem inventory added (Camp-Ready Playbook, $27 Recruiting Camp Toolkit, Systeme.io/Zapier/Calendly/JotForm stack, tags). Triggers de-conflicted from execution skills.
- **ojf-content-creator** (v1.x → v2.0, rewrite) — Campaign orchestration removed (campaign-manager owns it), carousels delegated to ojf-carousel-builder, delegation map corrected, drill database referenced as drill source of truth, duplicated brand blocks removed.
- **ojf-social-campaign-manager** (v1.0 → v1.1) — Sole owner of campaign/batch triggers. Default-first rule replaces ask-before-proceeding. Facebook 3-phase structure moved here. Canonical weekly composition table.
- **ojf-sales-enablement** (v1.0 → v1.1) — Pricing sourced from brand-system ($60/$70 private conflict resolved to $70). Summer Flex model in script and objections. Group size corrected to 10 per live checkout. Stale Feb–July season language replaced.
- **ojf-parent-question-engine** (v1.0 → v1.1) — Funnel destinations replaced with real, built assets. Activation commands renamed to avoid campaign-manager collisions.
- **ojf-lead-magnets** (v1.0 → v1.1) — Current Asset Inventory added (built vs planned). Launch-what-exists-first priority per the July 3 masterplan. Form rules deduplicated to landing-page-cro references.
- **ojf-parent-communications** (v2.0 → v2.1) — Added flex pack expiration alert, cancellation/weather notice, and payment follow-up types. Unknown-parent-name rule. Current pricing reference. Address and phone updated.
- **ojf-landing-page-cro** (v1.1 → v1.2) — Specificity/CTA tables deduplicated to brand-system references (copies had drifted). Known Pages inventory. Thank-you and checkout page playbooks added.
- **ojf-athlete-assessment** (v1.x → v1.1) — Voice-rule bridge to parent-communications made explicit (structured feedback format is an approved exception). Credentials updated in all templates.
- **ojf-carousel-builder** (v1.0 → v1.1) — Triggers narrowed to multi-slide intent. Facebook spec added. html2canvas standardized.
- **ojf-weekly-newsletter** (v1.0 → v1.1) — Thin-research fallback added. Real lead magnet names. Seasonal awareness and offer-aware CTA slot.
- **gw-movement-forecaster** (v1.0 → v1.1) — Clock 1 aggregation corrected (convert bars to days per TF before taking the minimum). All-lower-TFs-counter case added.

### Flagged

- **gw-directional-validator** — 5 targeted edits required (missing Step 5 header, missing Trigger Conditions header, 12/13/14 count mismatches, missing references/ files). Edit list: Skills/2026-07-06-skill-updates/gw-directional-validator-EDIT-LIST.md. Owner: Coach Oliver. No logic changes.
- **gw-daily-hitlist-monitor** — `hitlist_triage.py` missing from installed skill folder. Restore from source or rebuild to documented spec in a Trading session. Owner: Coach Oliver.
- **Rates retired until reconfirmed** — 2x-per-week monthly, sibling, and client loyalty rates are marked "confirm with Coach Oliver before quoting" across the stack.
- **Website bugs (Systeme.io)** — Elite checkout says "Playmaker" in Step 2; date window conflicts (June 2 vs June 14, Aug 15 vs Aug 16); sales page is noindex with meta title "Sales Page"; pricing shipped as images on checkouts.

### Resolved

- **2026-04-25 pricing discrepancy flag** — closed. ojf-brand-system v3.0 is the single pricing source of truth, reconciled to the live site and Coach Oliver's 2026-07-06 confirmation.

---

## 2026-04-25

### Added

- **ojf-landing-page-cro** (new, v1.0)
  - Five-stage audit framework (message-market match, hierarchy of conversion, friction audit, specificity check, CTA quality)
  - Page-type playbook: homepage, program landing page, lead magnet opt-in, sales/funnel page, Recruiting Toolkit (ojf-recruiting-toolkit.netlify.app)
  - Section-by-section audit output template with ranked change recommendations
  - A/B test suggestion output included
  - Source: frameworks adapted from coreyhaines31/marketingskills (MIT licensed)
  - Defers to: ojf-brand-system for all voice, identity, and pricing decisions

### Changed

- **ojf-brand-system** (v2.0)
  - Added: "Copywriting Frameworks" section at bottom of skill
  - New content: headline formulas, page section architecture, section logic rule, CTA quality standards, specificity replacement table, voice-of-customer source priority, pre-send quality checklist
  - Source: frameworks adapted from coreyhaines31/marketingskills (MIT licensed)
  - No existing brand voice or identity rules were modified

- **ojf-parent-communications** (v2.0, full rebuild)
  - Rebuilt from scratch. Prior version archived (see below).
  - Foundation: OJF Brand Voice Update for Existing Client Communications (April 2026, Coach Oliver approved)
  - New foundational rules: no em dashes, no bullet points for pricing, numbers under ten spelled out, "per" not "/", first name only in greeting, fixed sign-off format
  - New: 11-step Approved Email Framework with approved reference template (Dom Femia, April 2026)
  - New: eight communication types (re-enrollment, session balance alert, welcome, session reminder, missed session follow-up, program upgrade pitch, vacation/break announcement, general check-in)
  - New: email sequence architecture (welcome sequence 5 emails over 14 days, nurture sequence 6 emails over 3 weeks, re-engagement sequence 3 emails over 10 days)
  - New: subject line rules and email length targets by type
  - New: pre-send quality check (10-point audit)
  - Source: email sequence architecture adapted from coreyhaines31/marketingskills (MIT licensed)

### Archived

- **ojf-parent-communications v1.x** — retired 2026-04-25
  - Reason: Voice Update (April 2026) established stricter formatting and framing rules that required a full rebuild rather than a patch
  - Location: _Archive/Skills/ojf-parent-communications_v1_archived-2026-04-25.md

### Flagged for Reconciliation

- **Pricing discrepancy** — three conflicting pricing structures exist across the skill stack:
  1. ojf-brand-system: Playmaker $160/$280 monthly, Elite $200/$350 monthly
  2. ojf-parent-communications v1 (archived): Playmaker $175 month-to-month / $160 commitment, Elite $50 drop-in / $570 12-pack / $1,080 24-pack
  3. Voice Update (April 2026): Elite Academy summer membership client loyalty rates $180/$315 monthly
  - **Required action:** Confirm authoritative pricing for each program and tier. Update ojf-brand-system pricing table as single source of truth. Target: before next pricing-driven parent email.

---

## [Prior entries — add as you build history]

<!--
Template for future entries:

## YYYY-MM-DD

### Added
- **[skill-name]** (new, v1.0)
  - [What it does]
  - Source: [origin]

### Changed
- **[skill-name]** (v[old] → v[new])
  - Changed: [what changed]
  - Reason: [why]

### Archived
- **[skill-name] v[x]** — retired YYYY-MM-DD
  - Reason: [why]
  - Location: _Archive/Skills/[filename]

### Flagged
- [Item requiring action, who owns it, target resolution date]
-->
