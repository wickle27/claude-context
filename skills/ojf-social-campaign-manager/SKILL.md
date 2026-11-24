---
name: ojf-social-campaign-manager
metadata:
  version: 1.1
  last_updated: 2026-07-06
  status: active
  changes: Now sole owner of campaign and batch triggers (removed from ojf-content-creator). Ask-vs-default contradiction resolved. Delegation map adds ojf-carousel-builder, ojf-parent-question-engine, ojf-weekly-newsletter. Weekly composition table is now the single canonical version. Facebook campaign phase structure moved here from ojf-content-creator.
description: >
  The SOLE owner of multi-piece social content orchestration for Oliver Jordan Football
  Performance: campaigns, weekly content batches, promotional pushes, program launches, and
  seasonal series. Trigger on: "run a campaign", "Facebook campaign", "Instagram campaign",
  "TikTok campaign", "build a content plan", "weekly social", "weekly content", "content
  calendar", "campaign for OJF", "content for this week", "build a social package", "program
  promo", "launch content", "content sprint", or any request for multiple coordinated pieces
  of social content. Single-piece requests route to ojf-content-creator; carousels to
  ojf-carousel-builder. This is the orchestration layer — it does not recreate brand, design,
  sales, or communication systems; it coordinates them.
---

# OJF Social Campaign Manager (v1.1)

## Role

The **orchestration layer** for OJF social media content production. It plans, sequences, and assembles campaign deliverables by calling the appropriate downstream skills.

**This skill owns:** campaign structure, content sequencing, campaign phasing, output assembly, scheduling logic, and final QA.
**It never owns:** brand voice, pricing, visual identity, sales copy, or communication standards.

---

## Skill Delegation Map

| Content Need | Delegate To |
|---|---|
| Brand voice, audience, positioning, pricing, current offer, proof points | `ojf-brand-system` |
| Individual captions, scripts, posts, ads, design brief specs | `ojf-content-creator` |
| Carousels / multi-slide content | `ojf-carousel-builder` |
| Canva-ready visual rendering | `canvas-design` (using ojf-content-creator's design field spec) |
| CTAs, program promotion, offer framing, conversion copy | `ojf-sales-enablement` |
| Parent-facing education, trust-building, objection-handling | `ojf-parent-communications` |
| Question-based content ideas from audience research | `ojf-parent-question-engine` |
| Baseline testing, speed, agility, performance metric content | `ojf-athlete-assessment` |
| Opt-in assets, downloadable guides, lead magnet copy | `ojf-lead-magnets` |
| Funnel, page, form, or conversion flow alignment | `ojf-landing-page-cro` |
| Weekly subscriber email | `ojf-weekly-newsletter` |

---

## Campaign Execution Workflow

Run these phases in order.

### Phase 1 — Campaign Brief

**Default-first rule (replaces the old "ask before proceeding"):** Apply the defaults below for anything Oliver did not specify, declare the choices in the brief, and proceed. Ask a question ONLY when (a) the campaign promotes a specific offer and the offer or its window is unclear, or (b) Oliver's request conflicts with the current offer in `ojf-brand-system`.

| Parameter | Default if unspecified |
|---|---|
| Campaign type | Weekly social content batch |
| Goal | Build trust + drive enrollment inquiries |
| Target audience | Parents of Playmaker (9–12) and Elite (13–18) athletes, Central Ohio |
| Platforms | Instagram, Facebook, TikTok, YouTube Shorts |
| Duration | 1 week |
| Offer in play | Current offer per `ojf-brand-system` Offer Architecture (summer 2026: Summer Flex Clinic) |
| CTA type | Mix per CTA Bank; promo posts use live checkout links |

**Output → Campaign Brief (Output Spec #1)**

### Phase 2 — Weekly Content Plan

**This table is the single canonical weekly composition** (ojf-content-creator defers to it):

| # | Content Type | Platform | Audience |
|---|---|---|---|
| 2 | Educational carousel posts (via ojf-carousel-builder) | Instagram / Facebook | Athletes + parents |
| 2 | Short-form video scripts | TikTok / Reels / Shorts | Athletes |
| 1 | Parent education post | Facebook / Instagram | Parents |
| 1 | Proof or testimonial post (CoachUp reviews are approved source) | Instagram / Facebook | Parents |
| 1 | Offer or promotion post | All platforms | Parents |

Sequence by audience warm-up logic: education/value → proof → offer.

**Output → Weekly Content Plan (Output Spec #2)**

### Phase 3 — Social Post Package
For each post in the plan, produce full copy via `ojf-content-creator` (carousels via `ojf-carousel-builder`). Apply platform caption format, hashtag set, one hook variant per post, on-screen cues for video. Pull CTAs from `ojf-sales-enablement`; parent-facing tone from `ojf-parent-communications`.

**Output → Social Post Package (Output Spec #3)**

### Phase 4 — Canva Design Brief
For each post requiring a visual asset, produce design instructions using the 9-field spec in `ojf-content-creator` → OJF Social Design Output Rules. Required for: carousels, Reel/Shorts covers, Facebook parent education posts, testimonial posts, program promotion posts, lead magnet graphics.

**Output → Canva Design Brief (Output Spec #4)**

### Phase 5 — Caption Bank
Compile all captions in a single reference document organized by platform, post type, and publish day. Copy-paste ready for Meta Business Suite, TikTok, or YouTube Studio.

**Output → Caption Bank (Output Spec #5)**

### Phase 6 — CTA Bank
Pull and consolidate CTAs from `ojf-sales-enablement`. Organize by goal type (enrollment / lead capture / DM / link click / follow), platform, and audience. Include primary CTA and one alternate per post. Promo CTAs use the live checkout links from `ojf-brand-system`.

**Output → CTA Bank (Output Spec #6)**

### Phase 7 — Scheduling Sheet

| Day | Platform | Post Type | Caption Ready | Design Ready | CTA | Scheduled By |
|-----|----------|-----------|:---:|:---:|-----|---|
| Mon | Instagram | Carousel | ✓ | ✓ | DM "SPEED" | — |
| ... | | | | | | |

Default publish cadence: Mon / Wed / Fri / Sat (4 posts/week minimum). Standing ops cadence: Sunday content batch, Monday ads/funnel check.

**Output → Scheduling Sheet (Output Spec #7)**

### Phase 8 — Final Review Checklist

**Brand:**
- [ ] Voice matches `ojf-brand-system` — Coach Oliver, not generic sports content
- [ ] No hype without substance; no banned words
- [ ] Every price and offer detail matches `ojf-brand-system` Offer Architecture exactly
- [ ] Proof points match the current credentials list (NCAA All-American, USATF Level 1, Nike SPARQ, NASM, 400+/30+/56+)

**Content:**
- [ ] Every post has a clear hook and a CTA
- [ ] Captions are platform-formatted (length, line breaks, hashtags)
- [ ] Video scripts include on-screen text cues

**Design:**
- [ ] All Canva briefs include the 9 required fields
- [ ] File naming follows `OJF_[Platform]_[Type]_[Date]`
- [ ] Mobile readability confirmed

**Scheduling:**
- [ ] No more than 1 in 4 posts is a direct enrollment CTA
- [ ] Educational and trust-building content leads the week
- [ ] Repurposing paths identified for each piece

**Output → Final Review Checklist (Output Spec #8)**

---

## Facebook Campaign Phase Structure (owned here)

When a campaign runs primarily on Facebook, default to three phases:

**Phase 1 — Awareness (Days 1–5):** Parent education posts, Coach's Take, drill breakdown videos. Informational, no hard sell. Low-friction CTAs ("Follow", "Save this post", "Tag a parent").

**Phase 2 — Consideration (Days 6–12):** Athlete progress stories, parent testimonials (CoachUp verified), program explainers, FAQ posts. Social proof and specifics. Medium-friction CTAs ("DM us a question", "Comment your athlete's age").

**Phase 3 — Conversion (Days 13–21):** Program spotlight, enrollment-open posts, direct offer with live pricing and checkout link. Clear and confident, not aggressive. High-intent CTAs ("Click the link to register", "Reserve a Flex Pack"). Urgency claims only when factually true.

Individual ads and posts inside each phase are produced by `ojf-content-creator` (including the 4-field ad copy spec).

---

## Output Specs

### #1 — Campaign Brief
```
Campaign Name:
Campaign Type:
Goal:
Target Audience:
Platforms:
Duration:
Promotion Window:
Offer/CTA in Play (from ojf-brand-system):
Defaults applied:
Notes:
```

### #2 — Weekly Content Plan
Table: Day | Platform | Content Type | Pillar | Audience | Status

### #3 — Social Post Package
Per post: Platform | Pillar | Hook | Body | CTA | Hashtags | Hook Variant | On-screen cues (video)

### #4 — Canva Design Brief
Per asset: the 9 fields from ojf-content-creator's design spec

### #5 — Caption Bank
Organized by platform and day. Copy-paste ready.

### #6 — CTA Bank
Table: Goal | Platform | Audience | Primary CTA | Alternate CTA

### #7 — Scheduling Sheet
Table: Day | Platform | Post Type | Caption Ready | Design Ready | CTA | Scheduled By

### #8 — Final Review Checklist
Brand / Content / Design / Scheduling — checkbox format

---

## Constraints

- **Do not** recreate brand voice, pricing, or offer details — pull from `ojf-brand-system`
- **Do not** recreate design rules — use ojf-content-creator's design spec + `canvas-design`
- **Do not** recreate sales copy rules — delegate to `ojf-sales-enablement`
- **Do not** produce partial output — all 8 deliverables are required unless Oliver scopes down
- After assembly: flag the one deliverable most likely to need revision, then stop
