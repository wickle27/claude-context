---
name: ojf-sales-enablement
metadata:
  version: 1.1
  last_updated: 2026-07-06
  status: active
  changes: Pricing now sourced from ojf-brand-system (drift found — $60 vs $70 private conflict resolved to $70). Summer Flex Clinic model added to script and objections. Group size corrected to 10 max per live checkout. Address corrected to 223 E Broadway. Stale "February through July" season language replaced.
  sources:
    - sales-enablement skill (coreyhaines31/marketingskills, MIT licensed) — adapted for B2C local youth football coaching
    - OJF Brand System (ojf-brand-system skill)
    - OJF Parent Communications (ojf-parent-communications skill)
description: "Use this skill whenever Coach Oliver needs to prepare for or follow up on a parent fit call, build objection handling language, create a program comparison card, write a call script, or produce any asset that helps convert a parent inquiry into an enrollment. Triggers on: 'parent call', 'fit call', 'call script', 'objection', 'parent says', 'how do I handle', 'comparison card', 'program one-pager', 'post-call', 'enrollment conversation', 'parent pushback', 'price objection', 'trial session', 'enrollment link', 'parent is comparing programs', 'they said they need to think about it', 'parent didn't enroll', 'how do I respond when'. Also use proactively when any conversation involves a parent considering enrollment — the call is the highest-leverage conversion point in the OJF funnel."
---

# OJF Sales Enablement (v1.1)

Conversion assets and call guidance for Coach Oliver's parent enrollment process. Every output must pass the voice rules in `ojf-parent-communications`. Never produce aggressive sales language — OJF enrolls through trust, not pressure.

**Pricing rule:** All pricing comes from `ojf-brand-system` → Offer Architecture. The tables below mirror it as of 2026-07-06. If this skill and brand-system ever disagree, brand-system wins — and flag the drift.

---

## OJF Enrollment Journey

| Stage | What Happens | OJF Asset Needed |
|---|---|---|
| Inquiry | Parent finds OJF via Meta lead ad, social, referral, or search | Landing page / lead form (handled upstream) |
| Automated touch | Zapier: FB Lead Ad → Systeme.io → SMS + Day 0 email; tag `nurture-inquiry-active` | Nurture sequence (ojf-parent-communications) |
| Call scheduled | Parent books via Schedule a Call CTA (Calendly); tag `call-booked` | Confirmation auto (Calendly) |
| **Fit call** | Coach Oliver speaks with parent 15–20 min | **Call script — primary asset this skill produces** |
| Fit confirmed | Coach Oliver sends enrollment/checkout link | Post-call follow-up (ojf-parent-communications) |
| Enrolled | Parent completes checkout; tag `enrolled-client` | Welcome sequence (ojf-parent-communications) |
| Not a fit | Coach Oliver recommends alternative | Honest redirect — no pressure |

---

## Parent Fit Call Script

### Before the Call

Review any intake form data. Know the athlete's name, age, and sport(s) before picking up the phone. Use the athlete's name, not "your child," throughout the call.

### Call Structure (15–20 minutes)

**Opening (2 min)**

> "Hi [Parent name], this is Coach Oliver. Thanks for taking the time — I appreciate it. I want to keep this short and focused. I'll ask you a few questions about [athlete name], walk you through how the program works, and we'll figure out together if this is the right fit. Sound good?"

Set the expectation: this is a conversation, not a sales pitch.

**Discovery (5–7 min)**

Ask these in a natural flow — not as a checklist:

1. What sport(s) does [athlete] play right now?
2. What's their training background — have they done anything structured before?
3. What are you hoping they get out of this?
4. Any concerns or questions coming into the call?

**Listen for:** the parent's actual language. Mirror it in your program explanation. If they say "my son is slow off the snap," address snap acceleration specifically. If they say "she just lacks confidence," make confidence-building the center of your explanation.

**Program Explanation (5–7 min)**

Match the explanation to what you learned in discovery. Do not recite all features. Confirm the current offer in `ojf-brand-system` before the call — during summer 2026 the active offer is the **Summer Flex Clinic** (flex packs, no monthly contract, Tue/Thu/Sat, use by August 16).

**For Playmaker (ages 9–12):**
> "Playmaker is built for this age group specifically. Every session is non-contact, 60 minutes, and capped at ten athletes so I can actually coach — not just supervise. We work through five phases each session: movement warm-up, speed basics, footwork and agility, football fundamentals, and then a confidence finish with competition and feedback. The goal is to build the athletic habits they will carry into every sport they play, not just football."

Add for Summer Flex: "This summer runs as a flex clinic — you buy a pack of sessions and use them on any open Tuesday, Thursday, or Saturday that fits your family's schedule. No monthly contract."

**For Elite (ages 13–18):**
> "Elite is for athletes who are ready to train with purpose. We focus on speed mechanics, explosive movement, and football-specific development. Most athletes use this to prepare for tryouts, camps, combine season, or to get ahead before fall practice starts."

**For Private Training:**
> "Private is one-on-one with me. It's the most focused option — I design every session around [athlete's] specific needs. Most athletes doing private are working on something very specific: recruitment preparation, position skills, or recovering from a gap in development. Privates run on Sundays."

**Pricing (1–2 min)**

State pricing confidently. Do not apologize for it. Quote from the current tables (mirrored from `ojf-brand-system`, confirmed 2026-07-06):

**Regular rates:**

| Program | Rate |
|---|---|
| Playmaker Academy | $160 per month (1x per week) |
| Elite Football Academy | $200 per month (1x per week) |
| Private Training | $70 per session |

**Summer Flex Clinic packs (active summer 2026):**

| Pack | Playmaker | Elite | Private |
|---|---|---|---|
| Drop-in | $50 | $65 | $70 |
| 4-Pack | $180 | $230 | $260 |
| 8-Pack (most families) | $340 | $440 | $500 |
| 12-Pack (best value) | $480 | $600 | $720 |

Sibling rates, 2x-per-week rates, and client loyalty rates: confirm with Coach Oliver before quoting. If the parent is returning or was referred, mention client loyalty rates are available and you will confirm the specific rate when you send the enrollment link.

**Close (1–2 min)**

**If it's a fit:**
> "Based on what you've told me, I think [athlete] would do well in [program]. My recommendation is to get you set up. I will send you the enrollment link and a confirmation with the schedule details. Any last questions before I do that?"

**If it's not a fit:**
> "Honestly, based on [athlete's] age and what you're describing, I think [alternative] would serve them better. I would rather point you in the right direction than put them in the wrong program."

Never push enrollment if the fit is unclear. One bad fit damages referrals more than the tuition is worth.

---

## Objection Handling — Quick Reference

| Objection | What's Behind It | Response | Proof Point |
|---|---|---|---|
| "Is this age-appropriate?" | Safety concern | "Playmaker is built specifically for 9 to 12. Non-contact, technique-first, capped at ten athletes. I teach control before I teach speed." | Small group format, non-contact design, 5-phase session structure |
| "Is this just running and conditioning?" | Wants real coaching | "Every drill has a coaching point. We are working on movement mechanics, footwork, acceleration technique, and football fundamentals — not just getting them tired. The difference is in the instruction." | 5-phase session structure, fundamentals-first philosophy, football-transfer wedge |
| "Will my kid enjoy it?" | Worried about a bad experience | "Every session ends with a fun competitive finish and coaching feedback — it is designed so athletes feel the improvement. Confidence builds through repetition, not speeches." | Session structure Step 5, small group environment, CoachUp parent reviews |
| "Is it worth the money?" | Price sensitivity | "The 8-pack breaks down to roughly $42 to $55 per session depending on age group. Most private training in Central Ohio runs $60 to $70 per session. You are getting small-group coaching, capped at ten, at well below the private rate." | Per-session breakdown from the Flex table, credentials |
| "My kid plays other sports." | Program conflict worry | "That is actually ideal. Speed, coordination, and movement quality transfer into every sport. Most of my athletes are multi-sport — that is who this is built for." | Multi-sport athlete design |
| "We travel during the summer." / "We're really busy." | Schedule concern | "That is exactly why the Flex Pack exists. Your athlete trains on the open Tuesday, Thursday, or Saturday dates that fit your schedule. You are buying sessions, not a fixed weekly commitment. All sessions must be used by August 16." | Flex model, no monthly contract |
| "Do we have to commit to every session?" | Fear of overcommitting | "No. The Flex Pack lets your athlete train on any open group day that works for your family." | Flex model |
| "What if my child is more advanced?" | Worried about being held back | "I evaluate readiness, not just age. If Elite is a better fit based on what they can do, I will tell you that before we enroll." | Program comparison, honest placement process |
| "I need to think about it." | Information gap or unstated concern | "Of course. Is there a specific question I did not answer well? I want to make sure you have everything you need." — Then: "If it makes sense, I can send the enrollment info so you have it while you decide." | Re-open discovery, remove the unstated blocker |

**Rule:** Acknowledge first, then respond. Never argue with a parent concern. The goal is to give them the information they need to make a confident decision — not to overcome their resistance.

---

## Program Comparison Card

Use when a parent is comparing Playmaker, Elite, and Private, or when a post-call follow-up needs a reference sheet. Verify the current offer in `ojf-brand-system` before sending.

| | Playmaker | Elite | Private Training |
|---|---|---|---|
| **Ages** | 9–12 | 13–18 | Any |
| **Format** | Small group, max 10 | Small group, max 10 | 1-on-1 with Coach Oliver |
| **Summer 2026 schedule** | Tue/Thu 6:30 PM, Sat 1:00 PM | Tue/Thu 7:45 PM, Sat 2:30 PM | Sundays, by appointment |
| **Summer model** | Flex packs, use by Aug 16 | Flex packs, use by Aug 16 | Flex packs or single sessions |
| **Focus** | Movement basics, speed fundamentals, football fundamentals, confidence | Speed mechanics, explosive movement, football-specific development, fall prep | Position skills, recruiting prep, targeted development |
| **Price** | $50 drop-in; packs $180/$340/$480 (regular: $160 per month) | $65 drop-in; packs $230/$440/$600 (regular: $200 per month) | $70 per session; packs $260/$500/$720 |
| **Best For** | Young athletes building their foundation | Athletes preparing for tryouts, camps, and fall season | Athletes with specific goals or recruiting timelines |
| **Location** | Fitness Factory, 223 E Broadway Ave, Westerville (indoor turf) | Same | Same |

---

## Post-Call Follow-Up

All written follow-up uses `ojf-parent-communications` skill and voice rules. Do not write post-call emails from this skill directly.

**If enrolled:** Trigger welcome sequence from `ojf-parent-communications`.

**If not enrolled — sent for information:**
> "Hi [name], great speaking with you today. I have sent [athlete's] program details to your email. Let me know if any questions come up — happy to jump on a quick call if it helps. Coach Oliver"

**If genuinely undecided:** Send program comparison card. Follow up in 3–5 days with a single check-in (one-line, no pressure).

---

## Output Formats

| Request | What Claude Produces |
|---|---|
| "Write a call script" | Full 5-section call guide with discovery questions, program explanation, pricing, and close language |
| "How do I handle [objection]" | Objection response with rationale, language, and proof point |
| "Make a program comparison" | Formatted comparison card (table format, ready to copy or share) |
| "Write a post-call follow-up" | Short email using ojf-parent-communications voice rules |
| "Build an objection doc" | Full quick-reference table for all common objections |

---

## Voice Rules (Non-Negotiable)

All language from this skill must follow `ojf-parent-communications` voice rules:

- No em dashes used as connectors
- No bullet pricing in parent-facing messages — pricing listed in plain text with "per"
- No pressure language, no urgency manipulation ("spots are limited" only when actually true)
- Coach-led framing: "My recommendation is..." not "Our program offers..."
- Athlete named specifically throughout — not "your child"
- If it is not a fit, say so. The referral value of an honest redirect exceeds the value of a mismatched enrollment.

---

## Related Skills

- **ojf-brand-system** — Pricing and offer source of truth, credentials, program language
- **ojf-parent-communications** — All written parent follow-up, welcome sequences, re-enrollment emails
- **ojf-landing-page-cro** — Page audits and CTA optimization for the pages that drive call bookings
- **ojf-lead-magnets** — Lead generation assets that feed the inquiry pipeline
