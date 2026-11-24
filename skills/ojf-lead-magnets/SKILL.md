---
name: ojf-lead-magnets
metadata:
  version: 1.1
  last_updated: 2026-07-06
  status: active
  changes: Added Current Asset Inventory (built vs planned) reconciled with ojf-brand-system — prior version's catalog was entirely aspirational while a built free playbook and $27 toolkit sat unlisted. Priority reordered to launch-what-exists-first per the July 3 masterplan. Form rules and landing page structure deduplicated to references. "Checklist" trigger qualified.
description: "Use this skill whenever Coach Oliver needs to plan, create, or optimize a lead magnet for OJF — PDF guides, checklists, quizzes, drills sheets, and downloadable resources used to capture parent emails and generate program inquiries. Triggers on: 'lead magnet', 'free resource', 'PDF download', 'opt-in', 'what should I give away', 'freebie', 'email capture', 'drills PDF', 'parent quiz', 'free guide', 'gated content', 'what do I offer in exchange for email', 'content upgrade', 'grow my email list', or 'checklist' when the intent is lead generation (a checklist for internal or coaching use is not this skill). Also use when Oliver is planning a funnel, a social lead gen campaign, or a seasonal push that needs a top-of-funnel offer to capture parent contact information."
---

# OJF Lead Magnets (v1.1)

Lead magnet strategy and creation for Oliver Jordan Football Performance. All lead magnet copy follows `ojf-brand-system` voice rules. Lead magnets solve one specific problem for one specific parent audience — never generic sports content.

**First rule of lead magnet work (per the 2026-07-03 masterplan): promote what is already built before building anything new.**

---

## Current Asset Inventory (reconciled with ojf-brand-system, 2026-07-06)

### Built — promote these first

| Asset | Type | Status | Role |
|---|---|---|---|
| **Camp-Ready Playbook** | Free 10-page PDF | Built | Primary free lead magnet for Elite/HS segment |
| **Recruiting Camp Toolkit** | $27 product (+$17 Resume Pro Pack bump) | Built, launch pending — no ad traffic yet | Tripwire behind the Playbook opt-in |
| **Recruiting Toolkit web app** | Interactive (ojf-recruiting-toolkit.netlify.app) | Live | Engagement + self-segmentation for HS parents |
| **Speed Guide** | Free PDF with nurture sequence | Live | Legacy capture, still functional |
| **5 Star Football ebook** + legacy library | Various | Raw | Source material for future magnets |

### Planned — build only after the above are launched and measured

| Asset | Audience | Effort | Notes |
|---|---|---|---|
| "5 Movement Drills Every Young Athlete Needs" (PDF checklist) | Playmaker parents (9–12) | Low (2–4 hrs) | Fills the Playmaker-segment gap — no youth-parent magnet exists yet |
| "Is Your Athlete Ready for Structured Training?" quiz | Both segments | Medium | Best for segmentation and program routing |
| "What Good Youth Football Training Looks Like" guide | Playmaker parents | Medium | Trust builder; build after drills PDF has conversion data |
| "Pre-Camp Speed Prep Checklist" | Elite/HS | Low | Seasonal — build 4–6 weeks before camp season (April–May) |

---

## Segment Map

| Segment | Athlete Age | Primary Concern | Current Asset | Gap |
|---|---|---|---|---|
| **Playmaker Parents** | 9–12 | Safety, age-appropriateness, will it help in games | None | **Full gap — "5 Movement Drills" is the first build here** |
| **Elite / HS Parents** | 13–18 | Speed, playing time, camps, recruiting | Camp-Ready Playbook + Toolkit + web app + Speed Guide | Covered — focus on traffic, not new assets |

---

## Planned Asset Specs

### "5 Movement Drills Every Young Athlete Needs" (PDF Checklist)

| Field | Detail |
|---|---|
| Format | PDF checklist, 1–2 pages |
| Audience | Parents of athletes ages 9–12 |
| Captures | Parent concern: "Will this actually help my child move better?" |
| Delivery | Instant download via Systeme.io after capture |
| Gate | Email + first name only |
| CTA after download | Playmaker page / Schedule a Call (or Summer Flex checkout while active) |

**Content outline:**
1. Brief intro: why movement quality matters at this age (2–3 sentences, Coach Oliver voice)
2. Drill 1: Athletic stance and balance hold — what to teach, what to look for
3. Drill 2: Lateral shuffle with stick — footwork control, not speed
4. Drill 3: Start and stop (5-yard sprint with controlled stop) — acceleration + deceleration
5. Drill 4: Cone change of direction — body control, hip angle
6. Drill 5: Backpedal and turn — hip mobility, reactive movement
7. Closing line: "These drills are what we coach at Playmaker. If you want to see them coached in person, schedule a parent call below."

**Design direction (Canva):** OJF navy and gold system, Coach Oliver or athlete-in-motion image, bold drill headers, short coaching note per drill, logo + coacholiver@oliverjordanfootball.com footer.

### "Is Your Athlete Ready for Structured Training?" (Quiz)

| Field | Detail |
|---|---|
| Format | 5–6 question quiz, results page |
| Audience | Parents of athletes ages 9–15 (captures both segments) |
| Gate | Email + athlete age before results reveal |
| CTA after results | Route to Playmaker, Elite, or Private Training based on score |

**Quiz questions:**
1. How old is your athlete? (9–10 / 11–12 / 13–15 / 16–18)
2. How would you describe their current movement confidence? (Beginner / Developing / Solid / Strong)
3. What sport(s) do they play? (Football / Multi-sport / Football only / Other)
4. What is your primary goal for them? (Build confidence / Move better / Get faster / Recruiting preparation)
5. Have they done structured training before? (No / Yes, some / Yes, regularly)

**Result routes:** Beginner → Playmaker · Developing/multi-sport → Playmaker or Elite by age · Performance-focused HS → Elite · Specific goal/recruitment → Private Training

---

## Build & Launch Sequence (updated 2026-07-06)

| Phase | Action | Effort | When |
|---|---|---|---|
| **1** | Launch the Recruiting Camp Toolkit funnel (built, idle) — PDF conversion + traffic | Low, mechanical | Now (masterplan Week 1 item) |
| **2** | Point content CTAs at Camp-Ready Playbook opt-in | None — content routing | Now |
| **3** | Build "5 Movement Drills" PDF for Playmaker segment | Low | After 1–2 are live |
| **4** | "Is Your Athlete Ready?" quiz | Medium | After Phase 3 conversion data |
| **5** | Seasonal: Pre-Camp Speed Prep checklist | Low | April–May annually |

---

## Capture Infrastructure

| Step | Tool | Setup Notes |
|---|---|---|
| Form | JotForm / Systeme.io | 2 fields only for cold traffic: Email + First Name. Athlete age only for quiz routing. |
| Delivery | Systeme.io | Automation: form submission → send PDF or redirect to download page |
| Landing page | Systeme.io funnel page | Structure and form rules per `ojf-landing-page-cro` (Lead Magnet page type + Stage 6 form audit) |
| Nurture | ojf-parent-communications | 6-email prospect nurture sequence; tags per ojf-brand-system (`nurture-inquiry-active`, etc.) |
| Booking | Calendly | Final CTA in nurture sequence and on thank-you page |

**Field rule:** Never ask for phone on a cold lead magnet form. Email + first name is the maximum for top-funnel capture. (Full field-by-field rules: `ojf-landing-page-cro` Stage 6.)

---

## Landing Page & Thank-You Page

Structure lives in `ojf-landing-page-cro` (Lead Magnet / Opt-In page type). Non-negotiables restated:

- Headline names what they get, who it's for, and the outcome — specific, not clever
- 3-bullet preview of outcomes (not topics)
- 2-field form, CTA above and below
- Trust line: "Coach Oliver — NCAA All-American, USATF Level 1, former Nike SPARQ coach, NASM certified, 20+ years coaching."
- No-spam line: "No spam. I send coaching content that's worth reading."
- CTA language: "Send Me the Drills" / "Get the Free Checklist" / "Get the Playbook" — never "Submit" or "Download"
- Thank-you page: confirm delivery + ONE next step (Calendly link or the $27 Toolkit tripwire). No second offer beyond that single step.

---

## Promotion Playbook

Coordinate with `ojf-content-creator` (single pieces) or `ojf-social-campaign-manager` (batches).

| Channel | Approach |
|---|---|
| Instagram | Carousel teaser (via ojf-carousel-builder) → "DM me DRILLS" or "Link in bio" |
| TikTok | 30-second drill demo → "Full checklist free — link in bio" |
| YouTube | Full drill breakdown video → "Download in the description" |
| Facebook | Parent education post → Playbook opt-in link (primary parent platform) |
| Email list | Announce to existing subscribers via ojf-weekly-newsletter CTA slot |
| Meta ads | Lead gen campaign per the active ads playbook (Book-a-Call form format is the current top performer) |

---

## Measurement

| Metric | Target | Tool |
|---|---|---|
| Form conversion rate | 20–40% (warm/organic), 5–15% (cold paid) | Systeme.io / JotForm analytics |
| Email open rate (delivery email) | 50%+ | Systeme.io |
| Nurture open rate (emails 2–6) | 30–40% | Systeme.io |
| Tripwire take rate (Playbook → $27 Toolkit) | Track from day one | Systeme.io |
| Calls booked from nurture | Track source | Calendly UTM or intake form field |
| Enrollments from lead magnet source | Track in enrollment intake | JotForm source field |

---

## Output Formats

| Request | What Claude Produces |
|---|---|
| "Plan a lead magnet for [segment]" | Check inventory first; recommend launch vs build; format, audience, outline, delivery plan |
| "Write the 5 drills PDF" | Full copy for each drill with coaching notes and parent-friendly framing |
| "Write the landing page for my lead magnet" | Headline, subhead, bullets, form CTA, trust line — ready for Systeme.io |
| "Write the thank you page" | Confirmation copy + one next step |
| "Build the nurture sequence" | Trigger ojf-parent-communications — 6-email prospect nurture flow |
| "Write the social promotion" | Trigger ojf-content-creator / ojf-carousel-builder |
| "Audit my lead magnet page" | Trigger ojf-landing-page-cro — 6-stage audit |

---

## Voice Rules

All lead magnet copy follows `ojf-brand-system`:

- **Solve one problem** for one audience per magnet
- **Coach-led, not hype-led.** "Here is what I coach every session" — not "Unlock your athlete's ELITE potential"
- **Specific over general.** "Ages 9 to 12," "5 drills" — not "young athletes," "a guide"
- **Outcomes first.** Lead with what the parent or athlete gains
- **No banned words** (list in ojf-brand-system)

---

## Related Skills

- **ojf-brand-system** — Asset inventory source of truth, voice, pricing, proof points
- **ojf-parent-communications** — Nurture sequences and email follow-up after capture
- **ojf-content-creator / ojf-carousel-builder** — Social promotion
- **ojf-landing-page-cro** — Landing page structure, form rules, page audits
- **ojf-sales-enablement** — Converting inquiries into fit calls and enrollments
