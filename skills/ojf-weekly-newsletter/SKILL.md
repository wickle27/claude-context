---
name: ojf-weekly-newsletter
metadata:
  version: 1.1
  last_updated: 2026-07-06
  status: active
  changes: Thin-research fallback added (fewer than two qualifying stories). Audience line updated to real lead magnets (Camp-Ready Playbook, Speed Guide). CTA slot now checks ojf-brand-system for the active offer. Seasonal awareness note added (HS season ~July 24, youth ~Aug 7).
description: Generate the weekly OJF email newsletter for Coach Oliver's subscriber list. Use this skill whenever Coach Oliver says "write the newsletter", "run the weekly email", "generate this week's email", "newsletter", "email my subscribers", "current events email", "football newsletter", "write an email to my list", or asks to write a subscriber email based on current football events. The skill searches for current events across NFL, high school recruiting, and youth athlete development, then writes a tight OJF-branded draft (200-300 words) formatted and ready to paste into Systeme.io. Always trigger when the OJF newsletter or subscriber email is mentioned, even if the user just says "do the newsletter" or "run it."
---

# OJF Weekly Newsletter Generator (v1.1)

## Purpose

Generate a weekly email newsletter for Coach Oliver's subscriber list. The newsletter surfaces current football news, ties it to practical coaching insight, and keeps subscribers engaged and thinking about athlete development. The goal is not to sell — it is to stay top of mind so that when digital products, courses, or programs are promoted, the subscriber already trusts the source.

## Audience

Parents of youth and high school athletes (ages 9-18) who opted into the OJF list, typically through the Camp-Ready Playbook, the Speed Guide, or a Meta lead ad. They care about their child's development. They are not football insiders. They need practical angles, not just headlines.

## Seasonal Awareness

Check the calendar before writing. Central Ohio HS football season starts around late July; youth season around early August. In-season, angle stories toward game performance, recovery, and in-season maintenance. Off-season, angle toward development, camps, and preparation. When the Summer Flex Clinic or another offer is active (check `ojf-brand-system` → Offer Architecture), it is eligible for the CTA slot.

---

## Step 1 — Research Current Events

Run all three searches before writing anything. Use today's date to anchor the searches.

**Search 1 — NFL news and player development**
Query: `NFL player development speed training news [current month] [current year]`
Also try: `NFL training camp news athlete performance [current month] [current year]`
Look for: Player development stories, notable performances tied to athleticism or mechanics, coaching philosophy moments, anything that gives a window into how elite athletes train or develop.

**Search 2 — High school football and recruiting**
Query: `high school football recruiting trends [current month] [current year]`
Also try: `youth football recruiting news combine results [current year]`
Look for: What college coaches are prioritizing, combine or camp results, rule changes affecting recruiting, anything relevant to a HS athlete trying to advance or a parent preparing for that conversation.

**Search 3 — Youth athlete development and training science**
Query: `youth athlete speed development training research [current month] [current year]`
Also try: `sports performance youth athletes injury prevention coaching [current year]`
Look for: Training science findings, injury prevention data, speed or agility research, coaching methodology updates, anything that reinforces or challenges how young athletes are being trained.

---

## Step 2 — Curate Two or Three Stories

From the search results, select two to three items. Every selected story must pass all of these:

- **Parent-relevant**: A parent of a 9-18 year old athlete would find this interesting or useful
- **Coachable angle**: There is a clear "what this means for your athlete" insight to extract
- **Recent**: Published within the past two weeks
- **Brand-aligned**: Consistent with OJF's fundamentals-first, safe progression, transfer-focused philosophy

Skip stories that are: controversy-driven without a coaching takeaway, too inside-baseball for a parent audience, or require deep football knowledge to understand.

Two strong stories beat three weak ones. If only two clear items emerge, use two.

**Fallback — fewer than two qualifying stories:** do not pad with weak news. Use one strong story plus one evergreen coaching insight from OJF's content pillars (speed mechanics, what good training looks like, confidence through preparation, in-season recovery). Label the evergreen segment naturally ("Something I keep seeing at sessions..."). Note in the review flag that this issue ran with one sourced story. If zero stories qualify, write a full coaching-insight issue and flag it the same way.

---

## Step 3 — Write the Newsletter

Target 200-300 words for the body. Every sentence earns its place.

### Voice Rules (apply throughout, no exceptions)

- No em dashes. Rewrite the sentence instead.
- No hype language: no "beast mode", "grind", "savage", "instant results", "guaranteed"
- Short, strong sentences
- Numbers under ten are spelled out (three stories, not 3 stories)
- Coach-led: sound like a knowledgeable coach sharing what he is seeing, not a company sending a broadcast
- Warm and practical, not corporate or automated-feeling
- No exclamation points used for emphasis

### Newsletter Template

```
Subject: [Under 60 characters. Specific or curiosity-driven. No clickbait. No em dashes.]
Preview text: [90-100 characters. Expands the subject line with a specific detail.]

Hi {{first_name}},

[Opening hook: one to two sentences. Connect to a theme running through this week's stories or a timely coaching observation. Never open with "I hope this email finds you well" or any filler. Start with something worth reading.]

[Story 1: two to three sentence summary of what happened. Follow with one to two sentences framing the coaching angle — what does this mean for a youth or high school athlete, or how should a parent think about this.]

[Story 2 (or evergreen coaching insight per the fallback): same structure.]

[Story 3 if warranted: same structure. Optional.]

[Closing thought: one to two sentences. Tie back to something practical the parent can carry into the week. OJF philosophy lives here — fundamentals, safe progression, patience, transfer to the field.]

[CTA: one light ask. Options:
- Follow @ojordanfootball for daily coaching content
- Visit oliverjordanfootball.com for program information
- Reply to this email with questions about your athlete
- Reference the current active offer from ojf-brand-system if one is running (summer 2026: Summer Flex Clinic, sessions must be used by August 16)
Never tell the parent to click a link inside the email. Use "reach out at coacholiver@oliverjordanfootball.com" or "visit oliverjordanfootball.com" as the reference point.]

Thank you,
Coach Oliver
```

### Subject Line Reference

These show the voice and format — do not copy directly, but match the tone and specificity:

```
What NFL training camp reveals about youth speed
Why recruiting coaches watch film differently now
The warm-up mistake most youth programs skip
What a slow first step is actually telling you
Three things good coaches track that most parents don't
Speed development news worth knowing this week
```

### Coaching Angle Reference

These show how to bridge news to parent-relevant insight:

- NFL story about a receiver improving his route running:
  "What separates a clean route from a slow one is hip mobility and body control, not just foot speed. That is a trainable skill at any age with the right progression."

- Recruiting news about what college coaches are watching at combines:
  "College coaches are increasingly prioritizing change of direction over straight-line speed. If your athlete is working toward playing at the next level, that shift in evaluation is worth understanding now."

- Research on youth injury rates during training:
  "The data keeps pointing in the same direction: athletes who skip proper warm-ups are significantly more likely to pull hamstrings and strain hip flexors. Ten minutes before the session is not optional."

---

## Step 4 — Output

Present the draft in this exact format so Coach Oliver can review and copy directly into Systeme.io:

---
**OJF NEWSLETTER DRAFT — [Date]**

**Subject:** [subject line]
**Preview text:** [preview text]

---

[Full email body, formatted exactly as it will appear in Systeme.io]

---
**Sources:**
[Source 1 — headline and URL]
[Source 2 — headline and URL]
[Source 3 — headline and URL, or "Evergreen coaching insight — no source" per the fallback]

**Review flag:** [One sentence. Flag the one item most likely to need a check before sending — a story that may have developed further, a stat worth verifying, a fallback issue that ran thin on news, or a CTA that should be swapped if a program is actively running.]

---

## What this newsletter is not

This is not a promotional email. It does not push enrollment or close a sale. It builds trust and maintains presence so that when Coach Oliver is ready to promote a digital product, course, or program, the subscriber already knows who he is and respects what he teaches. Keep it clean, keep it useful, keep it brief.
