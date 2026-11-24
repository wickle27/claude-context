# Project Brief — Coaches Hub (working name: Program Standard)

Status: DRAFT. Not approved. Drafted 2026-11-11 by Claude (Fable). Not yet in `_System/projects.md`.
Working files: `_AI-Collaboration/Claude/drafts/2026-11-11-coaches-hub/`

## Decision needed first: which leg

This is not OJF (parents, B2C) and not Arena (team owners, B2B). The customer is football coaches. Oliver said on 2026-11-11: football only, standalone coach-facing brand, free tier plus paid membership, built on systeme.io with Stripe.

Recommendation: record it as a third leg, `Legs/Coaches/`, with its own `decisions.md` for pricing. Until that file exists, no price can be quoted under the workspace rules. Phase 1 is a waitlist and needs no price.

## Current strategic priority

- Active window: November 2026 to mid-December 2026 (phase 1), inside the August 2026 to April 2027 operating plan.
- Objective supported: a sellable digital product with recurring revenue that does not use Oliver's session hours.
- Conflict to weigh: `ai-operating-system.md` says new work that does not advance an active funnel belongs in the backlog. This competes with OJF build time. Oliver decides the priority.

## Business problem

Volunteer and small-staff football coaches have no simple weekly planning tool. Video, playbook drawing, and high school clinics are taken by Hudl, FirstDown PlayBook, and Glazier.

## Customer and desired result

Youth, middle school, and small high school coaches. A coach plans a safe, organized practice in minutes and communicates with parents without writing from scratch.

## Audience, offer, and channel

- Audience: youth, middle school, small high school staffs. Segment not yet approved.
- Offer: phase 1 is a free waitlist with the Youth 60-Minute Fundamentals Day plan.
- Channel: systeme.io funnel. Traffic from coach Facebook groups, search pages, short video, and league board outreach.
- Primary call to action: join the founding list.

## Revenue or time-saving opportunity

Planning target from the research file, not a forecast: 300 coaches, 60 staffs, 5 leagues is about $58K a year. Proposed prices are in the research file and are not approved.

## User and owner workflows

- Coach: opts in, gets the plan by email, gets one email every Monday.
- Oliver: approves the page, the lead magnet, and each Monday email batch. Connects Stripe himself in phase 3.

## Inputs and existing assets

- Research and build plan: `research/2026-11-11-market-review-and-build-plan.md`
- Design reference: `prototype/index.html`
- Owned content that can seed the library: `Programs/Coaching Resources/Drills/Databases/ojf_drill_db_updated.xlsx` (drill library, progressions, session templates) and the position modules in `Programs/Player Development Modules/`
- Do not reuse: third-party PDFs in `Programs/Coaching Resources/Workouts` and `Reference` (STACK, Ohio State manual, pdfcoffee downloads). Not ours to distribute.
- Paid OJF products stay out of the free coach library.

## Outputs

Phase 1: one waitlist funnel in systeme.io (opt-in page, thank-you page, tag, delivery email), one lead magnet PDF, a five-email welcome sequence.

## Required capabilities

- Files: this workspace.
- Connectors and accounts: systeme.io through the browser, signed in by Oliver. Zapier, Canva, Gmail drafts as needed.
- Deployment: systeme.io only. No Netlify, no artifact.
- Human approvals: Oliver approves before publish, before any send, and before any payment setup.

## Privacy and data requirements

Coach emails only. No athlete or minor data. Coach contacts stay out of OJF parent campaigns: separate tag at minimum, separate account if Oliver prefers.

## Minimum viable version

The waitlist funnel, live, delivering one PDF and tagging the contact.

## Explicitly deferred

Checkout and paid tiers. Saved plans and call sheets. Scouting. Staff seat management. Courses.

## Success measurements

200 coach emails by mid-December 2026. 500 by end of January 2027 with a 30 percent open rate.

## Assigned builder

Fable/Claude Code, proposed. Oliver confirms.

## Required review

- Review checklist: brand voice | decisions and pricing | privacy and consent | factual claims | readiness
- Oliver approval required before: publishing | sending | payment collection

## Builder verification

Test opt-in creates a tagged contact and delivers the PDF. Page checked at phone width. Practice plan builder works on the published preview.

## Open items for Oliver

| Item | Why it blocks |
|---|---|
| Leg decision | Sets which rules and pricing file apply |
| Brand name and domain | "Program Standard" is a placeholder |
| Target segment | Drives all copy |
| Use of OJF proof points on this brand | Workspace rule: proof points do not cross legs without approval |
| Systeme.io plan name | Not recorded anywhere in this workspace |
| Same systeme.io account or a new one | Keeps coaches out of parent emails |
