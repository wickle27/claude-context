---
name: ojf-carousel-builder
metadata:
  version: 1.1
  last_updated: 2026-07-06
  status: active
  changes: Triggers narrowed to multi-slide intent only (broad "content for Instagram/TikTok/YouTube" triggers removed — they hijacked single-post requests from ojf-content-creator). Facebook carousel spec added. Export method standardized on html2canvas. Voice rules now reference ojf-brand-system.
description: >
  Creates multi-slide social media carousel content for Oliver Jordan Football Performance
  across Instagram, Facebook, YouTube Community, and TikTok. Generates the full package: hook
  options, slide-by-slide copy deck, visual direction, captions, CTAs, and a downloadable HTML
  artifact with per-slide PNG export buttons. Topic-based color palette selection by default —
  no OJF brand colors unless Oliver specifies. Trigger ONLY on multi-slide intent: "carousel",
  "Instagram carousel", "TikTok carousel", "Facebook carousel", "YouTube carousel", "make
  slides", "build a carousel", "create carousel content", "social slides", "swipe post",
  "multi-slide post", "run the carousel system", or "carousel for [topic]". Single posts,
  captions, or scripts route to ojf-content-creator; multi-piece campaigns route to
  ojf-social-campaign-manager. Never produce carousel content from general knowledge.
---

# OJF Carousel Builder — Master Skill (v1.1)

## Purpose

Generate complete carousel content packages for Instagram, Facebook, TikTok, and YouTube Community posts. Output includes the full copy deck plus an interactive HTML artifact with per-slide PNG download.

**Scope boundary:** multi-slide content only. A single image post, caption, or video script belongs to `ojf-content-creator`. A weekly batch or campaign belongs to `ojf-social-campaign-manager` (which calls this skill for its carousel pieces).

---

## Step 1 — Intake

Before generating, resolve these four variables. Extract from Oliver's message first; ask only for what's missing.

| Variable | Default if Not Specified |
|---|---|
| **Platform** | Ask (Instagram / Facebook / TikTok / YouTube) |
| **Topic** | Ask |
| **Slide count** | Smart default based on topic complexity — declare your choice and rationale |
| **Color scheme** | Topic-based palette (see Color Logic below) — do not use OJF brand colors unless told |

**Slide count logic:**
- Simple single concept (one drill, one tip): 5 slides
- Standard education post (3 teaching points): 7 slides
- Deep breakdown (multi-step process, comparison, myth-busting): 9–10 slides
- Always declare what you chose and why before generating

---

## Step 2 — Color Logic

Select a palette based on topic. Keep it to 3 colors max: background, headline, accent.

| Topic Category | Palette Direction |
|---|---|
| Speed / acceleration drills | Electric blue `#0047FF`, near-black `#0A0A0A`, white `#FFFFFF` |
| Agility / change of direction | Burnt orange `#E85D04`, dark charcoal `#1A1A1A`, off-white `#F5F5F5` |
| Football fundamentals / technique | Deep forest green `#1B4332`, cream `#F8F4E3`, gold `#C9A84C` |
| Mindset / confidence / mental performance | Deep indigo `#2D1B69`, slate `#2A2A3E`, warm gold `#F5C842` |
| Parent education / trust content | Steel navy `#1C3A5E`, warm white `#FAF9F7`, soft teal accent `#4ECDC4` |
| Recruiting / college prep | Deep burgundy `#5C0A14`, charcoal `#1F1F1F`, silver `#C0C0C0` |
| Multi-sport / speed for all sports | Dark slate `#0D1B2A`, vivid green `#00C851`, white `#FFFFFF` |
| General training / program intro | Near-black `#111111`, athletic red `#D62828`, clean white `#FFFFFF` |

If Oliver provides colors, override all defaults with his palette. If the topic doesn't match a category, design a palette that fits the emotional tone and declare it. When Oliver requests OJF brand colors, pull them from `ojf-brand-system` (Navy `#0F2747`, Gold `#D9A441`, White `#FFFFFF`, Charcoal `#1F1F1F`).

---

## Step 3 — Carousel Arc

Every carousel follows this arc. Adjust slide count to fit; never skip Hook or CTA.

| Slide | Purpose | Notes |
|---|---|---|
| 1 | **Hook** | Stop the scroll. One bold idea. 4–12 words preferred. |
| 2 | **Problem or Mistake** | Name what most athletes/parents get wrong |
| 3 | **Teaching Point 1** | First key idea. One concept only. |
| 4 | **Teaching Point 2** | Second key idea. One concept only. |
| 5 | **Teaching Point 3 or Application** | Third point or how to apply it |
| 6+ | **Extended teaching or drill breakdown** | Only if 9–10 slide count |
| Final-1 | **Summary or Takeaway** | Wrap the lesson cleanly |
| Final | **CTA** | One clear action. Direct. Simple. |

---

## Step 4 — Platform Specs

| Platform | Aspect Ratio | Canvas Size | Notes |
|---|---|---|---|
| Instagram | 4:5 portrait | 1080 × 1350px | Primary format. Max contrast, mobile-first. |
| Facebook | 4:5 portrait | 1080 × 1350px | Same spec as Instagram. Parent audience — slightly warmer copy tone. |
| TikTok | 9:16 vertical | 1080 × 1920px | Full vertical. Large text. Heavy whitespace at top/bottom. |
| YouTube Community | 1:1 square | 1080 × 1080px | Centered layout. Slightly more text tolerance. |

---

## Step 5 — Copy Rules

**Hook slide:** 4–12 words. Make it stop the scroll.
**Body slides:** 12–35 words total per slide. One idea. Short sentences.
**CTA slide:** 8–20 words. Direct verb. Clear next step.

**Voice:** follow `ojf-brand-system` voice rules (coach-led, practical, confident, no hype, no banned words). Parent readability 6th–8th grade; athlete readability 5th–7th grade.

**CTA content:** when the carousel promotes an offer, use the current offer and exact pricing from `ojf-brand-system` → Offer Architecture. Funnel-connected CTAs map to real assets only (see brand-system → Digital Products & Funnel Ecosystem).

---

## Step 6 — Required Output Package

Every carousel generation must include all six components:

### A. Hook Options (3 options)
List 3 hook variations. Bold the recommended one. One sentence on why it wins.

### B. Slide-by-Slide Copy Deck
For each slide:
```
SLIDE [N] — [PURPOSE]
Headline: [text]
Body copy: [text]
Visual direction: [what should be seen on this slide]
Layout suggestion: [text placement, hierarchy, key design note]
```

### C. Caption
Full platform caption. Includes: hook line, 2–3 sentences of value, CTA, hashtags (5–8 for IG/TikTok, 2–3 for Facebook).

### D. CTA Options (3 options)
Three CTA slide variations. Bold the recommended one.

### E. Color Palette Declaration
Declare the palette used: background hex, headline hex, accent hex. One line rationale.

### F. HTML Artifact
Build the interactive carousel previewer (see Artifact Spec below).

---

## Step 7 — HTML Artifact Spec

Build a single-file HTML artifact that:

1. **Renders each slide visually** at the correct aspect ratio for the platform
2. **Applies the declared color palette** with correct typography hierarchy
3. **Includes a "Download Slide [N]" button** under each slide using `html2canvas` (loaded from cdnjs) for PNG export — this is the standard method; do not substitute inline canvas drawing
4. **Navigation:** Previous / Next buttons to flip through slides
5. **Slide counter:** "Slide 3 of 7" display
6. **Font stack:** Use Google Fonts — one display/headline font and one body font that fits the palette and topic tone. Load via `@import` in `<style>`. Never use Arial, Inter, or Roboto.
7. **Each slide is self-contained:** background color, headline, body text, and any visual element fully rendered in HTML/CSS
8. **Download function:** captures just the slide div, exports as PNG named `ojf-slide-[N].png`

**Layout:** [Slide preview] → [Slide counter] → [← Prev] [Next →] → [Download Slide N as PNG]

**Typography rules:** Headline bold, uppercase or title case, large, high contrast. Body clean and readable. Use real slide content — no placeholder text, no lorem ipsum.

---

## Step 8 — Optional Add-Ons (only if requested)

- **AI image prompts:** One per slide for Midjourney / DALL-E / Canva AI
- **Canva-ready text blocks:** Formatted for paste-in
- **JSON output:** Structured slide data
- **Multi-platform resize:** Same content adapted for a second platform

---

## Step 9 — Content Guardrails

- No unrealistic results or performance guarantees
- No unsafe coaching advice
- No medical claims
- No arrogance or fake intensity
- All guidance age-appropriate (athletes ages 9–18)
- Sound like a real coach, not a social media persona

---

## Step 10 — Review Flag

After generating, flag the one slide most likely to need revision. Do not ask follow-up questions unless the task was ambiguous at intake.
