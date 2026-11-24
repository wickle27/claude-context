---
name: ojf-landing-page-cro
metadata:
  version: 1.2
  last_updated: 2026-07-06
  status: active
  changes: Specificity table and CTA lists deduplicated (now reference ojf-brand-system — the copies here had already drifted). Address corrected to 223 E Broadway. Known OJF Pages inventory added (summer sales page + checkouts). Thank-you page and quiz triggers added.
  sources:
    - coreyhaines31/marketingskills page-cro (MIT licensed)
    - coreyhaines31/marketingskills form-cro (MIT licensed)
description: >
  Audit and optimize OJF landing pages, funnel pages, lead capture flows, and parent inquiry
  forms for conversion. Use when Oliver asks to review, improve, or build any OJF web page or
  form, including oliverjordanfootball.com pages, ojf-recruiting-toolkit.netlify.app,
  Systeme.io funnels, program landing pages, checkout pages, lead magnet pages, opt-in pages,
  thank-you pages, quiz pages, sales pages, JotForm parent inquiry forms, or any page or form
  with a CTA. Triggers on "audit this page", "improve conversion", "review my funnel",
  "why isn't this converting", "fix this landing page", "build a landing page", "review the
  recruiting toolkit", "optimize the opt-in", "thank you page",
  "audit my form", "form isn't converting", "too many form fields",
  "fix my JotForm", "optimize the parent inquiry form", "form abandonment", or any
  request to evaluate or build an OJF web page, funnel step, or parent-facing form. Always
  defers to ojf-brand-system for voice, identity, pricing, and program details.
---

# OJF Landing Page CRO (v1.2)

A workflow for auditing and optimizing OJF landing pages, funnels, and lead capture flows for conversion.

## When to Use

- Reviewing any OJF page (site pages, Recruiting Toolkit, Systeme.io funnels, checkouts, opt-ins, thank-you pages)
- Building a new landing page or funnel step
- Diagnosing low conversion or signup rates
- Optimizing form completion or CTA performance
- Comparing page variants before launch

## Always Defer To

- **`ojf-brand-system`** for voice, tone, colors, typography, identity, audience messaging, headline formulas, banned words, specificity replacements, CTA quality lists, AND all pricing and offer facts. Never invent pricing or quote from memory.
- **`ojf-content-creator`** if the page includes social media or content elements

This skill provides the CRO frameworks and audit workflows. Brand voice, identity, and pricing rules always win where conflict exists.

## Known OJF Pages (current inventory)

| Page | URL | Funnel Role |
|---|---|---|
| Summer Flex Clinic sales page | oliverjordanfootball.com/summer-program | Cold/warm → checkout |
| Playmaker summer checkout | /checkout-summer-playmaker-program | Conversion |
| Elite summer checkout | /checkout-summer-elite-program | Conversion |
| Private training checkout | /checkout-page-private-training | Conversion |
| Recruiting Toolkit web app | ojf-recruiting-toolkit.netlify.app | Engagement / segmentation |
| Systeme.io funnels (7 active) | Recruiting Funnel, HS Recruiting Roadmap, Speed/Agility, Skool training, others | Lead capture / tripwire |

When auditing, confirm the page's live state — copy in this inventory can go stale.

---

## Audit Framework

Work through six stages in order. Stop and flag if the page fails an earlier stage before moving to later ones. Run Stage 6 whenever the page contains a form — otherwise skip it.

### Stage 1 — Message-Market Match

The page must answer three questions in the first five seconds:

| Question | OJF Pass Criteria |
|---|---|
| Who is this for? | Names the audience explicitly (parent of youth athlete, high school athlete, recruiting prospect, etc.) |
| What outcome do they get? | Names a specific, athlete-relevant outcome. Speed, movement quality, game confidence, recruiting readiness. |
| Why this and not someone else? | Differentiates with method, credentials, or proof (pull the current list from ojf-brand-system Credentials & Proof Elements). The Summer Flex wedge — no monthly contract, football transfer — counts as differentiation. |

**Common failures to flag:** generic headline that could apply to any sports trainer; audience never named or buried below the fold; outcome stated as a feature instead of a parent or athlete result.

### Stage 2 — Hierarchy of Conversion

| Element | Job | Common OJF Failures |
|---|---|---|
| Headline | Earn the next scroll | Generic sports phrases, no audience, no outcome |
| Subhead | Clarify and expand | Repeats the headline, adds no specificity |
| Hero CTA | Action visible above the fold | Hidden, below the fold, or vague ("Submit", "Click Here") |
| Proof | Build credibility early | Missing credentials, no parent voices, no athlete outcomes |
| Method | Explain what makes OJF different | Buried, abstract, or absent |
| Offer | Clear program, clear next step | Multiple competing offers, unclear pricing, no comparison |
| Final CTA | Close with a confident next step | Weak verb, no repetition, no friction reduction |

### Stage 3 — Friction Audit

| Friction Source | Acceptable | Flag If |
|---|---|---|
| Form fields | Name and email for cold leads | Asking for phone, athlete age, position, school all at once |
| Pricing transparency | Pricing visible or clearly explained | Pricing hidden behind multiple clicks or "contact us" |
| Decision points | One primary CTA per page | Multiple competing CTAs, unclear which to pick first |
| Mobile experience | Clean, single-column, fast | Desktop-first design, tiny tap targets, slow load |
| Trust signals | Real testimonials (CoachUp verified), real credentials, real results | Stock photos, fabricated quotes, vague claims |
| Pricing rendered as images | Text pricing (accessible, indexable) | Pricing tables shipped only as PNG screenshots (current checkout pages do this — flag it) |

### Stage 4 — Specificity Check

Every claim on the page must be either specific or backed by proof. Apply the **Specificity Replacements table in `ojf-brand-system` → Copywriting Frameworks** — that table is canonical; do not maintain a copy here. Flag any generic phrase that survives.

### Stage 5 — CTA Quality

Audit every CTA individually against the **weak/strong CTA lists in `ojf-brand-system` → Copywriting Frameworks → CTA Copy Quality**.

**CTA placement rules (this skill's addition):**
- One primary CTA per page or funnel step (no decision paralysis)
- Repeated two to three times on long pages, including final CTA at the bottom
- Friction-matched: low-commitment ask for cold traffic, higher commitment for warm traffic
- Action verb plus outcome. Never just an action.

### Stage 6 — Form Audit (Run when a form is present)

OJF uses these form types: JotForm parent inquiry/waivers, Systeme.io lead magnet capture and checkout, and Calendly booking.

#### OJF Form Hierarchy

| Form Type | Tool | Fields Allowed | Purpose |
|---|---|---|---|
| Lead magnet capture | Systeme.io / JotForm | Email + first name only | Cold traffic email capture |
| Parent inquiry / application | JotForm | Name, email, athlete age, sport, goal | Pre-call qualification |
| Checkout | Systeme.io | Contact + payment + package selection | Purchase |
| Contact form | Website | Name, email, message | General inbound |
| Call booking | Calendly | None (handled by Calendly) | Fit call scheduling |

**Hard rule:** Never ask for phone number on a cold traffic form. Never ask for more than two fields on a lead magnet form. Each additional field beyond the minimum costs 10–25% completion rate.

#### Field-by-Field Audit

For each field: (1) Is it used in the follow-up process? (2) Can it be collected after submission? (3) Does removing it hurt lead quality? If no to all three — remove the field.

| Field | OJF Rule |
|---|---|
| Email | Always required. Single field, no confirmation. |
| First name | Required on inquiry forms. Optional on cold lead magnet forms — test email-only. |
| Phone number | Never on cold forms. Optional only on warm inquiry forms — mark it optional and explain why. |
| Athlete age or grade | Acceptable on parent inquiry and checkout. Unnecessary on lead magnet. |
| Sport played | Acceptable on inquiry. Unnecessary on lead magnet. |
| "Tell us about your athlete" (free text) | Move to the fit call. Adds friction, rarely read before the call. |
| "How did you hear about us?" | Low priority. If included, make it optional and use a dropdown. |

#### Form Copy Audit

| Element | Weak (Replace) | Strong (Use) |
|---|---|---|
| Submit button | Submit, Send, Click Here | "Schedule My Call" / "Send Me the Drills" / "Reserve My Athlete's Spot" |
| Field labels | Placeholders as labels (disappear on focus) | Visible labels above the field, placeholder as example |
| Trust line | None | "No spam. Coaching content worth reading." or "Calls are brief. No pressure to enroll." |
| Privacy | None | "Your information is never shared." — one line, near the button |

#### Form Layout Rules

- Single column always. No two-column field layouts.
- Label above the field, not inside it.
- CTA button immediately below the last field, full width on mobile.
- Error messages are specific: "Please enter a valid email (e.g., name@gmail.com)" — never "Invalid input."
- On mobile: tap targets minimum 44px height. Appropriate keyboard types.

#### Form Audit Output

| Issue | Impact | Fix | Priority |
|---|---|---|---|
| [What's wrong] | [Estimated effect on completions] | [Specific change] | High / Med / Low |

---

## Page-Type Playbook

### Homepage
**Job:** Serve multiple audiences without being generic.
**Structure:** Hero with broadest value proposition → segmentation block ("Ages 9–12 / 13–18 / Private Training") → three pillars or method overview → proof block → program preview with clear paths → final CTA.
**Common failure:** Trying to convert on the homepage. Its job is routing visitors to the right next page.

### Program / Offer Landing Page (Playmaker, Elite, Private, Summer Flex)
**Job:** Convert traffic that already knows it's interested.
**Structure:** Hero (program, audience, outcome) → who this is for → what's included → the method (fundamentals-first, progression-safe, transfer-focused) → pricing and offer (from ojf-brand-system, never invented) → Coach Oliver block (credentials, philosophy, photo) → proof (CoachUp reviews, athlete results) → FAQ (top three to five objections) → final CTA.
**Single CTA rule:** One primary action. No competing offers.

### Lead Magnet / Opt-In Page
**Job:** Capture an email in exchange for a specific deliverable.
**Structure:** Hero (what they get, who it's for, outcome) → three-bullet preview of outcomes → form with minimum fields → CTA above and below → trust micro-copy.
**Form rule:** Two fields maximum for cold traffic.

### Sales / Funnel Page (After Opt-In)
**Job:** Convert a warm lead into a booked call, purchase, or enrollment.
**Structure:** Hero recap (problem + desired outcome) → the shift → the method in three to four steps → offer with full pricing transparency → proof block → risk reversal → stacked final CTA.
**Pricing rule:** Show the full price, then frame value through what's included and outcomes delivered.

### Thank-You Page
**Job:** Confirm delivery and advance exactly one next step.
**Structure:** Delivery confirmation ("Check your inbox") → ONE next action (Calendly link or tripwire offer such as the $27 Recruiting Camp Toolkit) → nothing else. No social share requests, no second offer beyond the single step.

### Checkout Page
**Job:** Remove doubt at the moment of payment.
**Checklist:** package options readable as text (not image-only) · the program name matches the checkout copy throughout (flag copy-paste errors from other programs) · dates and windows match the sales page · what-happens-after-checkout section present · contact info visible.

### Recruiting Toolkit Page (ojf-recruiting-toolkit.netlify.app)
**Audience:** Parents of high school athletes pursuing college recruitment.
**Maintain:** Recruiting Readiness Quiz as primary engagement · Grade-by-Grade Checklists · Division Fit Assessment · local vs. non-local routing · Giants color scheme as visual anchor.
**CRO focus:** Quiz completion rate, checklist downloads, conversion to consultation request.

---

## Output Format

**Page being audited:** [URL or page name]
**Audience:** [Who this page is for]
**Stage in funnel:** [Cold / Warm / Hot]
**Primary conversion goal:** [What action the page should drive]

**Stage 1, Message-Market Match:** [Pass / Fail with note]
**Stage 2, Hierarchy of Conversion:** [Pass / Fail with note]
**Stage 3, Friction Audit:** [Pass / Fail with note]
**Stage 4, Specificity Check:** [Pass / Fail with note]
**Stage 5, CTA Quality:** [Pass / Fail with note]
**Stage 6, Form Audit:** [Pass / Fail / N/A — with issue table if applicable]

### Section-by-Section Recommendations

| Section | Current State | Recommended Change | Priority |
|---|---|---|---|

### Top 3 Changes Ranked by Conversion Impact

1. [Highest-impact change with rationale]
2. [Second change with rationale]
3. [Third change with rationale]

### Suggested A/B Test (if applicable)
[Single highest-leverage test to run first, with control and variant]

---

## What This Skill Does Not Do

- Write client-facing emails (use `ojf-parent-communications`)
- Write social media content (use `ojf-content-creator`)
- Define brand voice, identity, or pricing (use `ojf-brand-system`)
- Build assessments or athlete reports (use `ojf-athlete-assessment`)
- Set or recommend pricing (always confirm with Coach Oliver)
- Write SaaS-style funnel copy. OJF is local B2C youth sports, not B2B SaaS.

---

## Quality Standards

Every recommendation from this skill must:
- Pass the brand voice rules in `ojf-brand-system` (no hype, no fluff, no banned words)
- Use OJF-specific proof and language, never generic sports marketing
- Match Coach Oliver's tone: direct, warm, professional, coach-led
- Be implementable — concrete copy, not abstract suggestions
- Include rationale, not just opinions

---

## Source Attribution

CRO frameworks and audit methodology adapted from coreyhaines31/marketingskills page-cro and form-cro (MIT licensed). All OJF brand voice, identity, audience messaging, and pricing rules from `ojf-brand-system` take precedence.

## Related Skills

- **ojf-brand-system** — Voice, identity, pricing, specificity table, CTA lists, current offer
- **ojf-parent-communications** — Written follow-up after form submission or fit call
- **ojf-sales-enablement** — Parent fit call script and objection handling (post-form conversion)
- **ojf-lead-magnets** — Lead magnet strategy and capture infrastructure
- **ojf-content-creator** — Social content that drives traffic to pages and forms
                                                         