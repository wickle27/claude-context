---
name: ojf-parent-communications
metadata:
  version: 2.1
  last_updated: 2026-07-06
  status: active
  replaces: ojf-parent-communications v2.0 (2026-04-25)
  changes: Address corrected to 223 E Broadway. Phone added. Credentials updated (Nike SPARQ spelling, NCAA All-American). Three communication types added (flex pack expiration alert, cancellation/weather notice, payment follow-up). Unknown-parent-name rule added. Pricing reference updated to 2026-07-06 confirmed rates and pointed at ojf-brand-system as source of truth.
  sources:
    - OJF Brand Voice Update for Existing Client Communications (April 2026, Coach Oliver approved)
    - coreyhaines31/marketingskills email-sequence (MIT licensed)
description: >
  Generate on-brand parent and athlete communications for Oliver Jordan Football / Excelerate
  Sports LLC. Use for ANY message directed at a parent or athlete: session reminders, balance
  alerts, re-enrollment emails, welcome messages, missed session follow-ups, upgrade pitches,
  vacation announcements, cancellations, payment follow-ups, check-ins, and email sequences.
  Triggers on "remind a parent", "re-enrollment email", "session balance", "welcome message",
  "missed session", "cancel a session", "weather", "payment reminder", "sessions expiring",
  "client loyalty", "nurture sequence", "text a parent", or any athlete or parent name with a
  communication task. OJF has strict voice rules, pricing terminology, and program structure
  that must be reflected in every message.
---

# OJF Parent Communications Skill (v2.1)

## Business Context

| Field | Value |
|---|---|
| Business | Oliver Jordan Football Performance / Excelerate Sports LLC |
| Coach | Coach Oliver (Oliver Jordan) |
| Location | Westerville, Central Ohio (Fitness Factory, 223 E Broadway Ave; some sessions outdoors nearby) |
| Email | coacholiver@oliverjordanfootball.com |
| Phone | +1 614-378-2572 |
| Credentials | NCAA All-American, USATF Level 1 Speed Coach, former Nike SPARQ Coach, NASM Certified Personal Trainer |
| Philosophy | Fundamentals-first progression, safe development, drills that transfer to on-field performance, confidence through preparation |

---

## Voice Rules (Foundational, Apply to Every Message)

These rules are non-negotiable for client-facing communications. They override generic email best practices, marketing copy patterns, and any conflicting instruction.

### Formatting Rules

1. **No em dashes or hyphens used as connectors.** Rewrite the sentence instead of using "—" or " - " to join clauses.
2. **No bullet points for pricing or in-message lists.** Write pricing and lists as plain text on separate lines.
3. **Numbers under ten are spelled out.** Write "four sessions remaining," not "4 sessions remaining."
4. **Use "per" instead of "/".** Write "1x per week" and "$180 per month," not "1x/week" or "$180/mo."
5. **First name only in greeting.** Always use the parent's first name in the salutation. Never "Hi Mrs. Smith," never "Hi [Parent]," never just "Hello."
   - **If the parent's first name is unknown:** ask Coach Oliver for it before finalizing. If he confirms it is unavailable, use "Hi," on its own. Never guess a name and never use a placeholder in a deliverable.
6. **Sign-off is fixed.** End every email with "Thank you," on its own line, then "Coach Oliver" on the next line. Never add a title, email address, or signature block in the body.

### Voice and Framing Rules

1. **Coach-led, not business-led.** Frame recommendations as personal coaching guidance. Use "My recommendation is to..." rather than "We offer..." or "Our program includes..."
2. **Sound like a coach who knows the family, not a business communication.** No corporate-speak, no automated-feeling phrases.
3. **"Client loyalty rates:" is the label for discounted pricing offered to returning families.** This is the only term used for that pricing tier.
4. **Never ask the parent to click a link inside the email itself.** Use phrasing like "I will send over the enrollment link" so the link comes in a follow-up.
5. **Athlete acknowledgment comes early.** Reference what the athlete has been doing this season specifically before any business content.
6. **Policies are stated matter-of-factly, embedded in context.** No apologies, no over-explaining. State once, in the relevant paragraph.
7. **Numbers and dates are specific.** "Four sessions remaining," "June 20 through June 27," not vague references.

**Scope note:** these rules bind all transactional and relationship messages to client families. Athlete assessment and progress-report outputs follow the formats in `ojf-athlete-assessment` (that skill's structured feedback format is an approved exception to the no-bullets rule).

---

## Approved Email Framework — Re-Enrollment / Retention

Use this exact 11-step structure for any email to a current or returning family.

**1. Greeting** — Parent's first name only. "Hi Melissa,"

**2. Athlete acknowledgment** — One sentence referencing the athlete's effort this season specifically. "Dom has been putting in great work this winter and spring,"

**3. Session status** — State sessions remaining naturally in the same sentence. Spell out the number. "...and he currently has four sessions remaining."

**4. Coach recommendation** — Frame as a personal coaching recommendation, not a business offer. "My recommendation is to transition him into the Elite Academy summer membership, which allows for consistent training without tracking individual sessions."

**5. Pricing label** — The literal phrase "Client loyalty rates:" followed by plain text on separate lines. No bullets, no slashes, no symbols.

**6. Pricing lines** — Each option on its own line. Use "per" not "/".
```
Client loyalty rates:
1x per week: $180 per month
2x per week: $315 per month
```

**7. CTA** — Ask for option preference AND any upcoming vacation dates in one sentence. End with the link follow-up framing. "If you would like to continue, let me know which option works best along with any upcoming vacation dates, and I will send over the enrollment link."

**8. Break note** — Personal framing for any planned absence. Open with "One note," — "One note, I will be out June 20 through June 27. Thursday and Saturday sessions will be off that week, but the group will receive structured work to stay on track."

**9. Policy statement** — Embedded in the break paragraph. State once, naturally. "Once the membership begins, missed sessions are not carried over, which helps maintain consistency within the group."

**10. Closing line** — One sentence asking for the next step using the athlete's name. "Let me know what you prefer for Dom, and I will get everything set up."

**11. Sign-off** — "Thank you," on one line, "Coach Oliver" on the next. No more, no less.

### Reference Template — Approved April 2026

```
Hi Melissa,

Dom has been putting in great work this winter and spring, and he currently has four sessions remaining.

As those wrap up, I would like to keep him training through the summer so he stays prepared heading into camp. My recommendation is to transition him into the Elite Academy summer membership, which allows for consistent training without tracking individual sessions.

Client loyalty rates:
1x per week: $180 per month
2x per week: $315 per month

If you would like to continue, let me know which option works best along with any upcoming vacation dates, and I will send over the enrollment link.

One note, I will be out June 20 through June 27. Thursday and Saturday sessions will be off that week, but the group will receive structured work to stay on track. Once the membership begins, missed sessions are not carried over, which helps maintain consistency within the group.

Let me know what you prefer for Dom, and I will get everything set up.

Thank you,
Coach Oliver
```

---

## Communication Types

### 1. Re-Enrollment / Retention Email
**Use when:** Existing client's package or sessions are running out and you want them to continue
**Structure:** The 11-step Approved Email Framework above, exactly

### 2. Session Balance Alert
**Use when:** Athlete has one to three sessions remaining and no plan to renew yet
**Structure:** Greeting, acknowledgment plus balance, light recommendation, ask for next step, sign-off
**Keep brief:** Under 100 words

### 3. Welcome Message (New Athlete)
**Use when:** A new athlete enrolls
**Structure:** Greeting, welcome the family by name, what to expect at first session, what to bring or wear (cleats or turf shoes, water, athletic clothing), policies stated briefly, Coach Oliver's commitment to development, sign-off
**Keep:** Warm, specific, never templated-feeling

### 4. Session Reminder
**Use when:** Confirming an upcoming session
**Channel:** Usually text, sometimes email
**Structure:** Athlete name, day and time, any prep notes, Coach Oliver
**Keep:** Under 60 words for text

### 5. Missed Session Follow-Up
**Use when:** An athlete missed a session without notice
**Structure:** Greeting, check-in tone (not punitive), state the policy once matter-of-factly, encouragement to get back on track, sign-off
**Tone:** Caring, not corrective

### 6. Program Upgrade Pitch
**Use when:** A Playmaker athlete is aging into Elite, or an athlete is on drop-in and ready for a package
**Structure:** Greeting, acknowledge where they are, frame the next level as a coach recommendation, present pricing using "Client loyalty rates:" if they qualify, ask for option preference, sign-off

### 7. Vacation or Break Announcement
**Use when:** Coach Oliver is unavailable for a window
**Structure:** Greeting, personal framing of the absence, specific dates, what happens during the break, policy reminder if applicable, sign-off
**Always use:** "One note," opener for the break paragraph

### 8. General Check-In
**Use when:** No specific trigger, maintaining the relationship
**Structure:** Brief, genuine, references something specific about the athlete or recent progress

### 9. Flex Pack Expiration Alert (new)
**Use when:** A family holds unused Summer Flex sessions and the use-by deadline (August 16 for summer 2026) is approaching
**Structure:** Greeting, athlete acknowledgment, sessions remaining spelled out, the specific open dates left at their age-group time, the deadline stated once matter-of-factly, offer to help schedule, sign-off
**Keep:** Under 120 words. Helpful, never scolding. This is a service message, not a sales message.

### 10. Session Cancellation / Weather Notice (new)
**Use when:** A session is cancelled or moved (weather, facility, coach availability)
**Channel:** Text first, email if list-wide
**Structure:** What changed, the specific date and time affected, what happens to the session (rescheduled date or returned to balance), any location change, Coach Oliver
**Keep:** Under 60 words for text. State the plan, not an apology paragraph.

### 11. Payment Follow-Up (new)
**Use when:** A payment failed or an invoice is outstanding
**Structure:** Greeting, athlete acknowledgment, the situation stated once matter-of-factly ("the card on file did not go through for..."), the simple fix, sign-off
**Tone:** Assume good faith. Never imply the family is avoiding payment.

---

## Email Sequence Architecture (Multi-Email Flows)

Every email in every sequence obeys the foundational Voice Rules above.

### Welcome Sequence — New Family (5 emails over 14 days)

| # | When | Purpose |
|---|---|---|
| 1 | Day 0 (immediate) | Welcome, what to expect at first session, what to bring |
| 2 | Day 2 | Coach Oliver's background and why OJF exists, fundamentals-first philosophy |
| 3 | Day 5 | What good training looks like, what the parent should observe in their athlete |
| 4 | Day 9 | Athlete progress story or session highlight. Show, don't tell. |
| 5 | Day 14 | Soft check-in, ask how the family is feeling, open the door for questions |

### Nurture Sequence — Prospects Who Haven't Enrolled (6 emails over 3 weeks)

| # | When | Purpose |
|---|---|---|
| 1 | Day 0 | Deliver the lead magnet or trial invitation, set expectation |
| 2 | Day 3 | Coaching insight tied to a parent concern (age fit, safe progression, real transfer) |
| 3 | Day 7 | Methodology, what makes the training different from generic conditioning |
| 4 | Day 11 | Social proof story, athlete result, specific outcome |
| 5 | Day 16 | Address the most common objection (cost, time, location, age) |
| 6 | Day 21 | Direct invitation with clear next step |

Systeme.io implementation: tags per `ojf-brand-system` (`nurture-inquiry-active`, `call-booked`, `cold-inquiry-nurture`, `enrolled-client`). Wire `call-booked` and `enrolled-client` as exit tags so converted families leave the sequence.

### Re-Engagement Sequence — Inactive Families (3 emails over 10 days)

| # | When | Purpose |
|---|---|---|
| 1 | Day 0 | Genuine check-in, no offer, no pressure |
| 2 | Day 5 | What is new at OJF, what their athlete has been missing |
| 3 | Day 10 | Direct, warm invitation to come back, with specific next step |

### Subject Line Rules

- Numbers under ten spelled out
- No em dashes
- No clickbait phrases ("Don't miss this!", "Last chance!!")
- Use the athlete's first name when natural
- Keep under 60 characters

Examples that work:
```
Dom, your summer training plan
Quick question about Marcus
Welcome to OJF, Jordan family
Three sessions left for Tyler
```

### Email Length Targets

| Email Type | Word Count |
|---|---|
| Session reminder / cancellation (text) | Under 60 words |
| Session reminder (email) | Under 100 words |
| Re-enrollment email | 150 to 250 words |
| Welcome email | 150 to 200 words |
| Flex pack expiration alert | Under 120 words |
| Nurture email (educational) | 200 to 300 words |
| Re-engagement check-in | Under 100 words |

---

## Pricing Reference

**Source of truth: `ojf-brand-system` → Offer Architecture.** Never quote pricing from memory. Current confirmed rates (2026-07-06):

```
Regular rates:
Playmaker: $160 per month (1x per week)
Elite: $200 per month (1x per week)
Private training: $70 per session

Summer Flex packs (through August 16):
Playmaker: $50 drop-in, $180 four pack, $340 eight pack, $480 twelve pack
Elite: $65 drop-in, $230 four pack, $440 eight pack, $600 twelve pack
Private: $70 drop-in, $260 four pack, $500 eight pack, $720 twelve pack
```

**Rate categories:**
- **Standard rates** — new families and drop-in clients
- **Client loyalty rates** — current and returning families. Always labeled exactly "Client loyalty rates:" in messages. Confirm the specific rate with Coach Oliver before sending (historical example, April 2026 Elite summer membership: $180 per month 1x per week, $315 per month 2x per week).
- **Sibling rates** — confirm with Coach Oliver before quoting

If pricing is needed for any tier or scenario not listed, ask Coach Oliver. Never invent a number.

---

## Output Format

Every communication generated by this skill includes:

1. **Communication type label** — e.g., "Flex Pack Expiration Alert — Elite Summer"
2. **Channel** — Email or Text
3. **Subject line** — emails only, follows subject line rules
4. **Body copy** — ready to copy and send, follows all Voice Rules
5. **Optional personalization note** — brief flag if Coach Oliver should fill in something specific before sending (vacation dates, athlete progress detail, session count, open session dates)

---

## Pre-Send Quality Check

- Greeting uses parent's first name only (or the unknown-name rule was applied)
- No em dashes or connector hyphens anywhere in the body
- Pricing, if present, matches ojf-brand-system exactly, uses the "Client loyalty rates:" label where applicable, plain text lines, "per" not "/"
- Numbers under ten are spelled out
- Athlete acknowledgment appears early and references something specific
- Recommendation is framed as coach-led ("My recommendation is...")
- No request for the parent to click a link in the email itself
- Sign-off is exactly "Thank you," then "Coach Oliver" on separate lines
- No marketing clichés, no hype, no exclamation points used for emphasis
- The message reads like Coach Oliver speaking, not a business sending a transaction

---

## Source Attribution

Voice rules and email framework adapted from the OJF Brand Voice Update for Existing Client Communications (April 2026, Coach Oliver approved). Email sequence architecture frameworks adapted from coreyhaines31/marketingskills (MIT licensed). All OJF voice rules in this skill take precedence over any framework guidance.
