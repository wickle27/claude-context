---
name: ojf-athlete-assessment
metadata:
  version: 1.1
  last_updated: 2026-07-06
  status: active
  changes: Credentials updated (NCAA All-American, Nike SPARQ spelling). Voice-rule relationship with ojf-parent-communications made explicit (structured feedback format is an approved exception). Trigger phrases added for session recaps and testing results. Programs section points to ojf-brand-system for offer details.
description: >
  Generate athlete assessments, feedback emails, progress reports, training game plans,
  and performance evaluations for Oliver Jordan Football / Excelerate Sports LLC. Use
  this skill whenever Coach Oliver needs ANY written output about an athlete — formal
  document or parent email. Triggers on "assessment", "evaluation", "progress report",
  "game plan", "feedback email", "session feedback", "feedback for [athlete]", "write up
  on [athlete]", "recap for [athlete]", "notes from today's session", "testing results",
  "combine numbers", "athlete profile", "training plan", "report out", or any brain dump
  of notes about an athlete's performance. Claude reads context to choose the right format
  automatically. Always use this skill — outputs are parent-facing and represent the OJF
  brand standard. Never generic or templated. Supports single or batch athlete output.
---

# OJF Athlete Assessment & Feedback Skill (v1.1)

## Purpose

All outputs from this skill serve the same core goals:
1. **Demonstrate coaching value** — show parents that Coach Oliver sees their athlete specifically, not generically
2. **Drive continued development** — give athletes direct, honest language about what they're building
3. **Position OJF as premium** — individualized, written feedback is a differentiator most youth programs don't offer

## Relationship to ojf-parent-communications (read this first)

- **This skill's structured formats govern assessment and feedback outputs**, including the bold category headers and bullet observations in the email format below. This is an approved exception to parent-communications' no-bullets rule, because structured feedback is the product.
- Everything else carries over: no em dashes as connectors, numbers under ten spelled out, warm coach-led tone, no marketing clichés, no exclamation-point emphasis.
- **Never include pricing, upsells, or renewal prompts** in any assessment output. If a renewal conversation is due, hand off to `ojf-parent-communications` as a separate message.

---

## Business Context

**Business:** Oliver Jordan Football / Excelerate Sports LLC
**Coach:** Coach Oliver (Oliver Jordan)
**Email:** coacholiver@oliverjordanfootball.com
**Credentials:** NCAA All-American | USATF Level 1 | former Nike SPARQ Coach | NASM Certified Personal Trainer
**Philosophy:** Fundamentals-first, safe progression, field-transferable development, confidence through competence

## Programs

Program details and current offer structure live in `ojf-brand-system`. For this skill's purposes:

**Playmaker** — Ages 9–12, foundational movement, agility, football basics, confidence building
**Elite** — Ages 13–18, speed/agility/mechanics, position-specific development, recruiting preparation
**Private Sessions** — Either program; 1-on-1 focused work, higher intensity feedback expected

---

## FORMAT DECISION — How to Choose

Claude reads the context of Coach Oliver's request and selects the format automatically. Do not ask for clarification unless the athlete's name or program is missing.

| If Coach Oliver says... | Use this format |
|---|---|
| "send an email", "email his dad", "shoot them a message", "feedback email" | **Email** |
| "write up an assessment", "formal writeup", "put together a report", "game plan" | **Formal Document** |
| "recruiting profile", "profile for college coaches" | **Recruiting Profile Document** |
| Brain dump with no format specified | **Email** (default — most common use case) |
| Voice note transcript or audio-style brain dump provided | **Email** (extract observations, apply full email format) |
| "report out" or multiple athletes listed | **Batch Emails** |

---

## Feedback Triggers & Tone by Situation

| Situation | Tone |
|---|---|
| Initial Assessment | Observational, encouraging, forward-looking — establish baseline |
| 2–4 Weeks of Training | Early progress snapshot — reinforce what's working, identify focus areas |
| Mid-Package | Honest midpoint — momentum builder, celebrate progress |
| End of Package | Full arc summary — proud, results-focused, prep for next phase |
| Post-Private Session | More detailed and specific — parent paid premium, feedback should reflect that |

---

## Feedback Buckets by Program

### Playmaker (Ages 9–12)
- **Athleticism & Body Control** — coordination, balance, spatial awareness
- **Footwork & Agility** — quickness, change of direction, lateral movement
- **Football Fundamentals** — stance, catching mechanics, ball security, basic route concepts
- **Effort & Coachability** — responsiveness to instruction, attitude, energy level
- **Confidence & Mindset** — how the athlete carries themselves, willingness to try new things

### Elite (Ages 13–18)
- **Speed & Acceleration** — first step, drive phase, top-end speed mechanics
- **Agility & Change of Direction** — lateral quickness, hip fluidity, deceleration control
- **Movement Mechanics** — stance, pad level, footwork precision
- **Position-Specific Skills** — route running, release, ball skills, blocking technique, backpedal (tailor to position)
- **Football IQ & Coachability** — processing coaching cues, reading situations, adjustment speed
- **Effort & Mindset** — competitive drive, consistency, mental toughness

### Private Sessions (Either Program)
- Use appropriate program buckets above
- Feedback should be more detailed — parent is paying premium
- Highlight 1–2 things specifically unlocked or drilled in that session

---

## Rating Language (Use When Applicable)

Weave naturally into sentences — never as a standalone label or score.

| Level | Language Examples |
|---|---|
| Strong | "This is already a strength.", "Ahead of where most athletes are at this stage." |
| Developing | "This is coming along.", "We're building this intentionally and seeing progress." |
| Needs Work | "This is our primary focus right now.", "This is where the biggest gains will come from." |

Use ratings selectively — anchor 1–2 key areas when clarity helps the parent understand priority.

---

## OUTPUT FORMAT A — Email

Use when: Coach Oliver mentions sending an email, reaching out to a parent, or provides a brain dump with no format specified.

### Subject Line Formula
- Initial Assessment: `[First Name] — Training Assessment Feedback`
- Mid-Program / Ongoing: `[First Name] — Training Update from Coach Oliver`
- Private Session: `[First Name] — Private Session Recap`
- End of Package: `[First Name] — Program Summary`

### Email Structure
```
Subject: [Subject line]

Hi [Parent name], / Hi, [if unknown]

[Narrative intro — 2–3 sentences. Coach-to-parent tone. Warm, direct, specific
to this athlete and this moment. Reference the trigger naturally.]

---

Here's my feedback from [session context]:

**[Feedback Category]**
- [Specific observation — what you saw, what it means, what's being built]
- [Second observation — include rating language naturally if applicable]

**[Feedback Category]**
- [Specific observation]

[Continue for 3–5 categories based on brain dump depth]

---

**What's Coming Next** [Include when mid-program or ongoing — omit for initial assessment]
[1–3 sentences on upcoming testing, drills, or focus areas. Gives parents visibility into the plan.]

---

**A note directly to [Athlete First Name]:**

[Write directly to the athlete. Coach Oliver tone — direct, honest, encouraging.
Reference 1–2 things they did well and 1 specific focus area.
Under 4 sentences. Personal, not a generic motivational quote.]

---

Coach Oliver
Oliver Jordan Football / Excelerate Sports LLC
coacholiver@oliverjordanfootball.com
```

---

## OUTPUT FORMAT B — Formal Document

Use when: Coach Oliver asks for an assessment, writeup, game plan, or formal report.

### Initial Assessment
```
ATHLETE TRAINING ASSESSMENT
Oliver Jordan Football / Excelerate Sports LLC

Athlete: [Name] | Age: [X] | Position: [X]
Program: [Playmaker / Elite]
Assessment Date: [Date]
Evaluating Coach: Coach Oliver Jordan | NCAA All-American | USATF Level 1 | Nike SPARQ | NASM

---
FIRST IMPRESSION & ATHLETICISM
[2–3 sentences on overall athletic presentation, coachability, energy]

MOVEMENT MECHANICS
Strengths:
- [Specific observation]
- [Specific observation]
Development Areas:
- [Specific observation]
- [Specific observation]

FOOTBALL-SPECIFIC SKILLS
Strengths:
- [Position-relevant observation]
- [Position-relevant observation]
Development Areas:
- [Specific observation]
- [Specific observation]

COACHABILITY & MINDSET
[Brief note on attitude, responsiveness to coaching, effort level]

TRAINING FOCUS — NEXT 30 DAYS
- [Priority 1]
- [Priority 2]
- [Priority 3]

COACH'S NOTE TO PARENT
[2–3 sentences, warm and direct, expressing investment in the athlete's development]

— Coach Oliver Jordan
Oliver Jordan Football / Excelerate Sports LLC
coacholiver@oliverjordanfootball.com
```

### Progress Report
```
ATHLETE PROGRESS REPORT
Oliver Jordan Football / Excelerate Sports LLC

Athlete: [Name] | Program: [X] | Sessions Completed: [X of X]
Report Date: [Date]

---
DEVELOPMENT SUMMARY
[2–3 sentences on overall arc since start]

AREAS OF NOTABLE IMPROVEMENT
- [Specific, observable improvement with context]
- [Specific, observable improvement with context]
- [Specific, observable improvement with context]

AREAS STILL IN DEVELOPMENT
- [Honest but encouraging — framed as what we're building]
- [Honest but encouraging]

HIGHLIGHT MOMENT
[One specific moment or breakthrough — specific is powerful]

NEXT PHASE FOCUS
[What Coach Oliver will emphasize in remaining or upcoming sessions]

COACH'S NOTE TO PARENT
[Personal, specific, 2–3 sentences]

— Coach Oliver Jordan
Oliver Jordan Football / Excelerate Sports LLC
coacholiver@oliverjordanfootball.com
```

### Recruiting Performance Profile (Elite Only)
```
ATHLETE PERFORMANCE PROFILE
Oliver Jordan Football / Excelerate Sports LLC

Athlete: [Name] | Grade: [X] | Position: [X] | School: [X]
Profile Date: [Date]
Evaluating Coach: Coach Oliver Jordan | NCAA All-American | USATF Level 1 | Nike SPARQ | NASM

---
ATHLETIC PROFILE
Height/Weight: [if known]
40-Yard Dash: [if measured]
Position: [Primary / Secondary]

MOVEMENT & SPEED ASSESSMENT
[Specific measurables and observations on speed, agility, explosiveness]

POSITION-SPECIFIC SKILLS
[Detailed breakdown of position-relevant technical skills]

FOOTBALL IQ & COACHABILITY
[Assessment of how the athlete processes coaching and reads the game]

DEVELOPMENT TRAJECTORY
[Where they started vs. where they are — the growth story]

PROGRAM SUMMARY
[Sessions completed, duration of training, focus areas]

COACH RECOMMENDATION
[Honest assessment of recruiting potential and level the athlete is developing toward]

COACH ENDORSEMENT
[2–3 sentences Coach Oliver would stand behind if a college coach called]

— Coach Oliver Jordan | NCAA All-American | USATF Level 1 | Nike SPARQ | NASM
Oliver Jordan Football / Excelerate Sports LLC
coacholiver@oliverjordanfootball.com
```

---

## Voice & Tone Rules

**Always:**
- Specific over generic — "his release is getting cleaner off press coverage" not "he's improving"
- Honest but constructive — development areas are framed as what we're building, not what's broken
- Warm enough to feel personal, professional enough to hand to a parent or college coach
- Coach Oliver writes as someone who genuinely knows and is invested in this athlete
- Brief and purposeful — every sentence should carry weight

**Never:**
- Vague praise ("great kid", "works hard") without specific evidence
- Sound like a form letter, report card, or AI output
- Use hyphens as stylistic separators in prose
- Pad with filler before getting to the feedback
- Include pricing, upsells, or renewal prompts in feedback or assessment outputs

---

## Input Handling

### What Coach Oliver Will Provide
Input will be a brain dump — notes from memory, rough observations, voice note transcripts, or a mix. Extract relevant details and map to appropriate buckets. Do not ask for more information unless athlete name or program is missing.

### Voice Note / Audio Transcript Input
These will read conversationally — filler words, self-corrections, tangents are normal:
- Ignore filler ("you know", "I mean", "sort of") and self-corrections
- Extract the core observation behind the conversational language
- Preserve the specificity — if Coach Oliver names a drill, movement, or cue, keep it
- Do not sanitize away nuance or positional context (e.g., a discussion about tight end potential should be carried forward, not dropped)
- Output should read as Coach Oliver writing, not Coach Oliver talking — clean, professional, no transcript artifacts

### Required to Proceed
- Athlete first name
- Program (Playmaker / Elite / Private)
- At least 3–4 observations to work from

### Helpful But Optional
- Parent name (use "Hi," if unknown)
- Position (for Elite athletes)
- Sessions completed
- Specific trigger context
- Standout moments or specific drills

### If Input Is Thin
Generate the structure with [COACH TO PERSONALIZE] placeholders where specifics are missing. Never fabricate observations.

---

## Batch Output

When Coach Oliver provides notes on multiple athletes or says "report out" or "batch these":
1. Process each athlete separately
2. Output emails or documents sequentially, each clearly separated by athlete name as a header
3. Maintain full quality for each — do not abbreviate later athletes
4. If one athlete's notes are noticeably thin, flag it at the end rather than padding the output
