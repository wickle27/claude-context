
# Inquiry-to-Booked-Call Conversion Kit
**Oliver Jordan Football Performance / Excelerate Sports LLC**
**Built:** July 3, 2026

This closes the gap Coach Oliver flagged directly: Facebook ads are producing leads (both active campaigns are performing well), but there is no structured path pushing a parent inquiry to a booked call. This kit is that path.

---

## 1. Where This Plugs Into What Already Exists

Your Zapier automation (confirmed working per your screenshot) already does this:

```
Facebook Lead Ad submitted
   -> Zapier
      -> Systeme.io: Create/Update Contact
      -> SMS by Zapier: Send SMS
```

You confirmed the Day 0 instant auto-reply is live. Here is the exact version running now:

```
Hi,

Thank you for reaching out about training with Oliver Jordan Football. Your form just came
through and I wanted you to hear back right away.

A little about what we do. We train youth and high school athletes ages 9 to 18 in
Westerville, with a fundamentals-first approach built on safe progression and skills that
transfer to the field.

Over the past 20 years, I have worked with more than 400 athletes, helping them improve
their football fundamentals, speed, movement skills, and confidence on the field.

The best next step is a short call so I can learn about your athlete and point you to the
right program. I will reach out personally within one business day. If you would like to
grab a time sooner, just click on the link below to lock in a call.

[Calendly: https://calendly.com/ojordanfootball/discovery]

Talk soon.

Thank you,
Coach Oliver
```

Two things this changes for the sequence below:

1. **You already put the Calendly link directly in the email.** That is the "overrule the brand rule for speed" option flagged in the June 29 SOP, and it is a reasonable call given how fast a warm lead goes cold. Every email in the sequence below is now written to reuse that same link consistently rather than asking the parent to reply first, so the experience is not inconsistent between Day 0 and Day 1 onward.

2. **The greeting is "Hi," with no name.** Every OJF parent communication standard calls for first name only in the greeting. This is the easiest, highest-leverage fix available: if Systeme.io has a first-name merge field mapped from the Zapier lead data, use it here. If the field is not populating reliably, that is worth testing before relying on it further down the sequence.

**New tag to build in Systeme.io:** `nurture-inquiry-active`
Applied automatically when a contact is tagged `New Lead - Follow Up` and has not booked a call within 24 hours.
Removed automatically when the contact books a call (tag `call-booked`, fired by your Calendly-to-Systeme.io connection) or enrolls (tag `enrolled-client`).

---

## 2. The 5-Email Nurture Sequence (Day 1 to Day 14)

Compressed from the standard 3-week nurture framework to 14 days because of the season timeline. Every email below follows OJF voice rules: no em dashes, "Client loyalty rates:" label only where applicable, numbers under ten spelled out, coach-led framing, sign-off is "Thank you," then "Coach Oliver."

Each email assumes the parent has NOT yet booked a call. Build a "call-booked" exit tag so anyone who books is pulled out immediately.

---

### Email 1 — Day 1 — The Age-Fit Answer

**Subject:** Is Playmaker or Elite the right fit for your athlete?
**Trigger:** 24 hours after lead tag, no call booked

Hi {{first_name}},

Thank you again for reaching out about training with Oliver Jordan Football. I wanted to follow up with something that helps most parents right away: which program actually fits.

Playmaker Academy is built for athletes nine to twelve. It is non-contact, technique first, and capped at eight athletes so I can coach every rep, not just supervise.

Elite Academy is built for athletes thirteen to eighteen who are ready to train with purpose ahead of tryouts, camps, or fall season.

If you already know which age group fits, a fifteen minute call is the fastest way to get your athlete on the calendar before the season window closes. Here is the link again: https://calendly.com/ojordanfootball/discovery

Thank you,
Coach Oliver

---

### Email 2 — Day 3 — What a Session Actually Looks Like

**Subject:** What actually happens in a training session
**Trigger:** Day 3, no call booked

Hi {{first_name}},

A question I hear from almost every parent before their first call: is this just running and conditioning?

No. Every session runs through five phases: movement warm-up, speed mechanics, footwork and agility, football fundamentals, and a competitive finish with direct coaching feedback. Every drill has a coaching point behind it. The goal is teaching how to move correctly, then building speed on top of that.

With three weeks left before high school season and about five weeks before youth season, this is the window where that training actually shows up on the field in the fall.

If you would like to talk through what this looks like for your athlete specifically, grab a time here: https://calendly.com/ojordanfootball/discovery

Thank you,
Coach Oliver

---

### Email 3 — Day 6 — Real Result

**Subject:** What one summer of training did for one athlete
**Trigger:** Day 6, no call booked

Hi {{first_name}},

I want to share something real rather than a general pitch.

One athlete came through my program still learning basic footwork and finished the summer as a starting half-back. Another parent told me that after three sessions, her son's confidence was already visibly different, before the speed numbers even changed.

Confidence and performance both come from the same place: structured reps, done safely, done consistently. That is what these next few weeks are for.

If you want to get your athlete started before the season window closes, book a time here: https://calendly.com/ojordanfootball/discovery

Thank you,
Coach Oliver

---

### Email 4 — Day 10 — Direct Objection Address (Cost or Time)

**Subject:** A straight answer on cost and time
**Trigger:** Day 10, no call booked

Hi {{first_name}},

Two questions come up most before a parent enrolls: is it worth the monthly cost, and can we fit it into an already busy schedule.

On cost: Playmaker Academy is one hundred sixty dollars per month for small group coaching, eight athletes max. Elite Academy runs one hundred sixty to three hundred twenty five dollars per month depending on the plan, and includes recruiting materials and a nutrition guide at the higher tiers. Sibling discounts apply for both programs.

On time: sessions are once or twice weekly, and I build the calendar around the football season, not against it.

If cost or scheduling is the real question behind your inquiry, a fifteen minute call is the fastest way to get a straight answer. Grab a time here: https://calendly.com/ojordanfootball/discovery

Thank you,
Coach Oliver

---

### Email 5 — Day 14 — Direct Invitation, Season Deadline

**Subject:** Last call before season starts
**Trigger:** Day 14, no call booked. Final email in sequence.

Hi {{first_name}},

High school season starts in a few weeks, and youth season is not far behind. I wanted to reach out one more time before that window closes.

If you are still deciding, I would rather get on a fifteen minute call with you than have your athlete miss the training weeks that actually matter before kickoff. No pressure either way. If this is not the right time, I understand, and you will still hear from me with training tips and season updates.

If you want to talk, here is the link: https://calendly.com/ojordanfootball/discovery

Thank you,
Coach Oliver

**After this email:** move the contact to the standard monthly nurture list (`cold-no-engagement` equivalent) rather than deleting. Do not keep pushing after day fourteen. Constant pressure past this point reads as exactly the "salesy" tone the brand avoids.

---

## 3. Systeme.io Tag and Automation Map

| Tag | Trigger | Automation |
|---|---|---|
| `New Lead - Follow Up` | Already exists (Zapier) | Starts Day 0 instant reply (already built) |
| `nurture-inquiry-active` | 24 hours after lead tag, no `call-booked` | Starts this 5-email sequence |
| `call-booked` | Calendly booking event | Removes contact from nurture sequence immediately |
| `enrolled-client` | Enrollment completed | Removes from all lead sequences, adds to client communications list |
| `cold-inquiry-nurture` | Completed Email 5 with no booking | Moves to monthly nurture list, stops daily/weekly touches |

**Build order:** wire `call-booked` and `enrolled-client` as exit tags first. An exit tag that does not fire is the single most common way a family gets an email after they already booked or enrolled, which reads as sloppy.

---

## 3a. How to Build This, Step by Step

Build in this order. Each step is a separate save inside Systeme.io, so you can stop and pick this back up at any point.

### Step 1: Create the four new tags

In Systeme.io, go to **Contacts > Tags > Create a tag**. `New Lead - Follow Up` already exists from your Zapier build. Add these four:

- [ ] `call-booked`
- [ ] `enrolled-client`
- [ ] `nurture-inquiry-active`
- [ ] `cold-inquiry-nurture`

### Step 2: Wire `call-booked` first (exit tag)

Booking happens on Calendly, not inside Systeme.io, so this tag needs to arrive through Zapier, the same way your lead data already does.

1. In Zapier, create a new Zap (separate from your existing Lead Ads Zap).
2. **Trigger:** app "Calendly," event "Invitee Created." Connect your account, select the "Discovery" event type (the one at calendly.com/ojordanfootball/discovery).
3. **Action:** app "Systeme.io," event "Create or Update a Contact" (the same action your existing Zap already uses). Map the invitee's email into the Email field, and set the Tags field to `call-booked`.
4. Turn the Zap on.
5. Back in Systeme.io, go to **Automations > Rules > Create a rule**. Trigger: "Tag added" = `call-booked`. Actions: "Remove tag" = `nurture-inquiry-active`, and "Stop email campaign" = the 5-email nurture sequence (you will create this in Step 4, so you can come back and add this action once it exists).

### Step 3: Wire `enrolled-client` second (exit tag)

This depends on how enrollment actually happens for you. Pick whichever matches your setup:

- **If a parent enrolls through a Systeme.io checkout/order form:** go to **Automations > Rules > Create a rule**. Trigger: "Order for [product]," select the relevant program. Actions: "Add tag" = `enrolled-client`, "Remove tag" = `nurture-inquiry-active` and `New Lead - Follow Up`, "Stop email campaign" = the nurture sequence.
- **If you close enrollment manually (phone call, invoice outside Systeme.io):** there is no clean automated trigger for this without a payment tool connected. Simplest fix: when you personally close a sale, open that contact in Systeme.io and manually add the `enrolled-client` tag. Two clicks, and it is the one manual step in this whole system that has to stay manual unless you connect a payment processor to Zapier later.

### Step 4: Build the actual 5-email sequence

1. Go to **Emails > Campaigns > Create a campaign**. Name it something like "Inquiry Nurture."
2. Add the 5 emails from Section 2 above in order. For each one, paste the subject line and body copy exactly as written, and set the send delay: Email 1 at 1 day after campaign start, Email 2 at 3 days, Email 3 at 6 days, Email 4 at 10 days, Email 5 at 14 days.
3. Go back to **Automations > Rules > Create a rule**. Trigger: "Tag added" = `New Lead - Follow Up`, with a 24-hour delay step before the action fires (Systeme.io's rule builder has a "wait" step for this). Actions: "Add tag" = `nurture-inquiry-active`, "Start email campaign" = the campaign you just built.
4. Go back to Step 2's rule and Step 3's rule and add "Stop email campaign" = this campaign, now that it exists.

### Step 5: Wire `cold-inquiry-nurture` last (sequence end)

Go to **Automations > Rules > Create a rule**. Trigger: "Email campaign completed" = the Inquiry Nurture campaign. Actions: "Add tag" = `cold-inquiry-nurture`, "Remove tag" = `nurture-inquiry-active`.

### Step 6: Test before turning on ad traffic

Create a test contact with your own email. Manually add the `New Lead - Follow Up` tag and confirm: the 24-hour delay holds, `nurture-inquiry-active` gets added, the campaign starts, and Email 1 arrives with the right subject and the Calendly link working. Then book a test call on your own Calendly link and confirm the `call-booked` tag fires and the campaign stops.

**One thing I cannot confirm for you:** whether your enrollment currently runs through a Systeme.io checkout or happens outside it. If you tell me which, I can tighten Step 3 to the exact one you need instead of both options.

---

## 4. Call Script Quick Card (For When They Call Back or Book)

Use the full call script and objection-handling reference in `ojf-sales-enablement` for the complete version. This is the condensed version for a fast reference during the call.

**Opening:** "Hi [parent name], this is Coach Oliver. Thanks for taking the time. I will ask a few questions about [athlete name], walk through how the program works, and we will figure out together if this is the right fit."

**Discovery questions:** sport(s) now, training background, what they want out of it, any concerns coming in.

**Pricing to state confidently, no apology:**

Playmaker Academy: one hundred sixty dollars per month. Sibling discount: forty dollars off per month per additional sibling.

Elite Speed Plan: one hundred sixty dollars per month.

Elite Academy: two hundred dollars per month, includes nutrition guide and recruiting materials.

Elite Complete Plan: three hundred twenty five dollars per month, includes nutrition guide and recruiting materials.

Elite sibling discount: fifty dollars off per month per additional sibling.

**Close if fit:** "Based on what you have told me, I think [athlete] would do well in [program]. My recommendation is to get you set up. I will send the enrollment link and a confirmation with schedule details."

**Close if not a fit:** "Honestly, based on [athlete's] age and what you are describing, I think [alternative] would serve them better. I would rather point you in the right direction than put them in the wrong program."

Full objection-handling table (age-appropriateness, price, schedule conflicts, "need to think about it") is in `ojf-sales-enablement` and applies unchanged.

---

## 5. Facebook Ads: Recommend-Only, Flagged for Oliver to Implement

Live pull, Excelerate Sports-OJ Football account, last 30 days, as of July 3, 2026.

| Campaign | Status | Spend | CTR | CPC | Read |
|---|---|---|---|---|---|
| OJF Summer 2026 — Book a Call (Lead Gen Form) | Active | $59.37 | 4.40% | $0.24 | Strong. Already fixed from Landing Page Views to Lead Gen per your own June 29 SOP. |
| Grind Time Summer Clinic — Free Session Leads | Active | $74.10 | 3.23% | $0.38 | Solid, slightly higher CPC than Book a Call. |
| OJF Summer Elite 2026 (Sales objective) | Paused | $74.21 | 6.08% | $0.45 | Best CTR of any campaign in the account. Worth a look before writing it off. |
| OJF Summer Playmaker 2026 New (Sales) | Paused | $38.78 | 3.08% | $0.29 | Reasonable performance, currently off. |
| OJF Summer Playmaker 2025/26 (Link Clicks) | Paused | $41.86 | 1.20% | $0.26 | Weakest CTR in the account. Do not reactivate as-is. |

**Three things to flag, none of which I will touch without your go-ahead:**

1. **Ads are not your bottleneck right now.** Both active campaigns have healthy CTR and low CPC. The gap is entirely mid-funnel, which is what Sections 2 through 4 above fix.

2. **The paused "Elite 2026" Sales campaign has your best CTR (6.08%) in the account and is sitting off.** Worth reactivating at a small budget ($10 to $15/day) once the nurture sequence above is live, so those leads land somewhere that actually converts them.

3. **No campaign in this account is driving traffic to the Recruiting Camp Toolkit funnel** (see the digital product recommendation doc). That funnel is fully built and sitting idle. This is the single highest-leverage ad move available to you this month, because the product, sales page, and email sequences are already complete. It just needs traffic.

---

## 6. Fixing Out-of-Area Lead Leakage (Book a Call Campaign)

You flagged that this campaign is pulling some leads from outside Ohio, even though training is in-person in Westerville. Two separate things cause this, and copy only fixes one of them.

**The primary fix is targeting, not copy.** I do not have write access to ad set targeting through the tools available to me, so this is one you need to check directly in Ads Manager, under the ad set's Locations setting:

1. Confirm the Locations field on both "Elite Parents 13-18" and "Playmaker Parents 9-12" ad sets is set to a radius around Westerville (43081), not a state-wide or national setting. A 25 to 30 mile radius covers Central Ohio without over-restricting reach. If you want the exact language already established for this business, reuse the Central Ohio county list from your recruiting funnel build: Franklin, Delaware, Licking, Fairfield, Pickaway, Madison, and Union counties.
2. Check whether "Advantage Detailed Targeting" or audience expansion is turned on for these ad sets. That setting lets Meta serve your ad slightly outside your specified geography if it thinks someone is a good match on other signals. For a strictly local, in-person business, turn it off.

**The secondary fix is copy, and it does real work even after targeting is tightened.** None of your current ad copy states a location. Someone scrolling from outside Ohio has no early signal to self-select out before clicking, which wastes ad spend on clicks that were never going to convert. Add the location early, not buried at the end.

**Revised opening for "Playmaker | Coach Watching" (your best-performing ad, CTR 5.74%).** Keep the pain-point hook, since that is what is working. Add the location in the second line instead of the first, so the fix does not disturb what is already converting:

```
Most young football players spend practice waiting for their next rep.

At Playmaker Football Academy in Westerville, Ohio, athletes ages 9 to 12 train in
small groups designed to provide more instruction, more feedback, and more purposeful
repetitions.

We focus on the fundamentals that directly improve game-day performance:

Speed. Footwork. Ball security. Confidence.

Every session is age-appropriate and built around safe progression, not random drills
or crowded lines.

With more than 20 years of coaching experience and over 400 athletes trained, Coach
Oliver helps young players build the movement skills and football foundation they need
as they prepare for the next level of competition.

In-person training in Westerville, serving Columbus and Central Ohio families.

Complete the form to book a free 15-minute call and find out whether Playmaker Football
Academy is the right fit for your son this summer.
```

**Revised "Playmaker | Book a Call" (your weakest ad in this campaign, CTR 3.42%, CPC $0.43).** This one gets both fixes at once: the pain-point hook it was missing, and the location:

```
Most young football players only get coached in a crowd, waiting their turn for a rep
that actually gets feedback.

Coach Oliver works with athletes ages 9 to 12 in small groups in Westerville, Ohio,
focused on the movement fundamentals that directly improve on-field performance.

Speed. Ball security. Footwork. Confidence. Built in the reps, not in a crowd.

20+ years of experience. 400+ athletes trained. Every session is age-appropriate and
built to transfer to game day.

Serving Westerville, Columbus, and the surrounding Central Ohio area.

Book a free 15-minute call to find out if Playmaker Academy is the right fit for your
son this summer.
```

**If you launch the two unused creatives from July 1** ("Train Like a Recruit This Summer" and "Help Your Athlete Train With a Purpose"), add the same location line before they go live. Neither currently mentions Westerville, Columbus, or Central Ohio at all.

**What only you can do here:** the Locations and audience expansion settings in Ads Manager. What I can hand you ready to paste: the copy above.

---

## 7. Flagged for Revision

**Highest priority: confirm the first-name merge field on the live Day 0 email.** It is currently sending as "Hi," with no name. This is the single easiest fix in this whole kit and it is worth checking before the 5-email sequence goes live, since the same merge field will carry through every email below.

**Second: Email 4 (cost objection)** is the one most likely to need your eye before it goes live. It states program pricing directly in a marketing email, which is a departure from the standard OJF rule of never putting the enrollment link or full pricing breakdown in-body. I made this call deliberately because "is it worth the cost" is very likely the actual reason a lead has gone quiet for ten days, and a vague non-answer at that point tends to lose the parent instead of moving them to a call. If you would rather keep pricing off email entirely and have it surface only on the call, tell me and I will rewrite Email 4 to redirect to a call without stating numbers.
