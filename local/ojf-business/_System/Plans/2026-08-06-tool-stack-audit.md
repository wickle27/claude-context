# OJF Tool Stack Audit and Simplification Plan
**Built:** August 6, 2026
**Scope:** Every tool in the OJF operation, what it does, what it duplicates, and what to cut
**Pain points named by Oliver:** content production · parent comms and admin · lead capture to enrollment

---

## Executive Finding

You do not have a tool problem. You have a **fragmentation problem**. Nine or more platforms hold pieces of one workflow, and the handoffs between them are manual. Industry benchmarks for solo operators put the recoverable time from consolidated booking, payment, and reminder automation at 10 to 15 hours per week. You will not recover that much because you are already lean, but 3 to 4 hours a week is realistic and that is most of your available build time back.

The three specific leaks:

1. **A parent inquiry touches five tools** between first click and first session. Every seam is a drop-off point.
2. **Nothing is automated past Day 0.** Your registry confirms it: zero active automations, and the Day 0 instant reply is the only thing that fires.
3. **Content is produced weekly, which does not survive a busy season.** It needs to be monthly.

---

## Current Stack Inventory

| Tool | Role today | Verified this session | Verdict |
|---|---|---|---|
| **Systeme.io** | 7 funnels, email sequences, checkout | Not connected here | **Keep. Make it the hub.** |
| **JotForm** | Parent intake and waivers, media consent | 2 forms live: Summer 2026 Onboarding & Waiver, plus the older Excelerate onboarding form | **Keep, consolidate to one form** |
| **Calendly** | Fit call booking | Connected | **Keep** |
| **Zapier** | FB Lead Ads to Systeme.io to SMS | Connected | **Keep, expand past Day 0** |
| **Meta Ads** | Lead gen, healthy CTR 3.2 to 4.4%, CPC $0.24 to $0.38 | Prior audit | **Keep, redirect spend** |
| **Netlify** | 6 sites deployed | Verified: ojf-recruiting-toolkit, ojfootballquiz, summerfootballsession, plus 3 unnamed or unrelated | **Prune. See below.** |
| **Stripe** | Payments | Not connected here | Keep, verify it reconciles to Systeme.io |
| **Canva** | Design | Connected | Keep |
| **Google Drive / Gmail** | Storage, parent email | Connected | Keep |
| **Glide** | Athlete portal (referenced in backlog) | Not verified | **Decide: use it or cut it** |
| **Skool** | Training community (1 Systeme funnel points at it) | Not verified | **Likely cut** |
| **TikTok / IG / YouTube** | Content distribution | Not verified | Keep, but see Recommendation 1 |

### Netlify cleanup, verified
Six deployed sites. Three have real names and purposes. Three are auto-generated placeholders (`voluble-semolina-47addc`, `warm-pika-c27c35`, and one non-OJF board exercise site). Delete or archive the placeholders. Forms are not enabled on any site, which means **no Netlify site is currently capturing a lead**. The recruiting toolkit web app is live and collecting nothing.

### JotForm cleanup, verified
Two onboarding forms exist. Two forms means two data destinations, two consent records, and ambiguity about which one is current. Retire the older Excelerate form, keep Summer 2026 as the single intake, rename it to something season-neutral.

---

## The Leak Map: Inquiry to Enrolled

| Step | Tool | Automated? | Failure mode |
|---|---|---|---|
| 1. Sees ad | Meta | Yes | None. This part works. |
| 2. Submits lead form | Meta Lead Ads | Yes | None |
| 3. Lands in email list | Zapier to Systeme.io | Yes | None |
| 4. Gets Day 0 reply plus SMS | Systeme.io | Yes | **Then nothing. Sequence ends.** |
| 5. Books a fit call | Calendly | Manual, they must self-serve | **Biggest leak. No nurture pushes them here.** |
| 6. Call happens | Oliver | Manual | Fine |
| 7. Pays | Stripe or checkout page | Manual | Fine |
| 8. Fills waiver | JotForm | Manual, separate ask | **Second leak. Extra step after payment.** |
| 9. Gets session details | Oliver, by hand | Manual | **Third leak. Eats your admin time weekly.** |

Steps 4, 5, 8, and 9 are where the money and the hours go. All four are fixable without a new platform.

---

## Recommendations, Ranked by Return per Hour of Setup

### 1. Move content from weekly to monthly batch
**Setup: 2 hours. Saves: 1.5 to 2 hrs/week.**

A weekly content batch does not survive a season plus a full-time role. One monthly session on the first Sunday produces the whole month. You already have `ojf-social-campaign-manager` built for exactly this. Use one batch to fill a scheduler, then do not touch it for four weeks.

Pair with a single repurposing rule: one drill video becomes one YouTube post, two short-form clips, one carousel, and one parent email. Five assets, one filming session.

### 2. Build the inquiry nurture sequence past Day 0
**Setup: 3 hours, one time. Return: highest of anything on this list.**

You have healthy traffic and a sequence that stops after one email. Five emails, Days 0, 1, 3, 5, 8, every one ending in the Calendly link. Exit tags on `call-booked` and `enrolled-client` so people stop receiving it the moment they convert. The tags already exist in your Systeme.io setup. This was drafted in the July conversion kit and never built.

### 3. Collapse payment and waiver into one step
**Setup: 1 hour. Saves: 20 to 30 min/week plus removes a drop-off point.**

Right now a parent pays, then gets asked to fill a waiver separately. Put the JotForm link on the post-checkout confirmation page and in the receipt email so it is one continuous flow. Nobody should get a second ask two days later.

### 4. Automate the session reminder
**Setup: 1 hour in Zapier. Saves: 30 min/week. Cuts no-shows 30 to 50% per industry benchmarks.**

Confirmation and reminder texts are the single highest-ROI automation in the fitness services category. You already have Zapier wired to SMS for lead ads. Point the same pattern at session reminders.

**Approval gate applies:** per `_System/automations.md`, nothing sends to a parent without your approval until an automation has run clean for 30 days. Run it in draft-for-approval mode first.

### 5. Turn on Netlify forms or stop pointing traffic at Netlify
**Setup: 30 min.**

The recruiting toolkit web app is live with no form capture enabled. Either capture emails there or route that traffic to a Systeme.io page that does. A live page that captures nothing is worse than no page, because it consumes ad budget.

### 6. Prune
**Setup: 1 hour. Saves: monthly cost plus mental load.**

| Cut or decide | Action |
|---|---|
| 3 placeholder Netlify sites | Delete |
| Older Excelerate JotForm | Retire, archive submissions |
| Skool | Confirm whether anyone is in it. If under 10 active, cut it and redirect the funnel. |
| Glide | Decide: athlete portal or not. If the Homework Hub is the portal, Glide is redundant. |
| 7 Systeme.io funnels | Audit which have traffic. Archive dead ones. Seven funnels for one business is at least three too many. |

---

## What Not To Do

| Tempting | Why not |
|---|---|
| Move to an all-in-one gym platform (Trainerize, Virtuagym, FitBudd) | Real category benefit, but migration costs 15 to 25 hours you do not have this season. Revisit April 2027 if group volume justifies it. |
| Add a CRM | You have fewer than 50 active families. Systeme.io tags are your CRM. |
| Add an AI content tool | You already have the OJF skill system. Adding a second content engine splits your brand voice. |
| Rebuild the website | It was audited as strong: clear offer, real proof, on-brand, no hype. Leave it. |

---

## 30-Day Sequence

| Week | Do | Hours |
|---|---|---|
| Week 1 (Aug 6 to 12) | Pricing decision. Continuity offer out. Nothing else. | 2 |
| Week 2 (Aug 13 to 19) | Build the 5-email nurture sequence. Wire exit tags. | 3 |
| Week 3 (Aug 20 to 26) | Collapse payment plus waiver. Turn on session reminders in draft mode. | 2 |
| Week 4 (Aug 27 to Sep 2) | Prune Netlify, JotForm, Systeme funnels. First monthly content batch. | 3 |

Ten hours total across four weeks. After that the stack runs on roughly 30 minutes of maintenance per week.

---

## Item Most Likely to Need Revision

**Recommendation 4, the automated session reminder.** Your own automations registry sets a hard rule that nothing reaches a parent without your approval until it has run clean for 30 days, and reminders are the highest-volume parent-facing message you have. If the draft-for-approval step turns out to cost more time than sending reminders by hand, this automation is net negative until the group roster grows past roughly 15 families. Test it for two weeks before committing.

---

## Sources
- [Investment and Operating Realities in Youth Sports for 2026, Stout](https://www.stout.com/en/insights/article/investment-operating-realities-youth-sports-2026)
- [The Most Investable Segments in Youth Sports Going Into 2026, L.E.K. Consulting](https://www.lek.com/insights/media-entertainment/most-investable-segments-youth-sports-going-2026)
- [Solo Fitness Studio Management: Automate Bookings and Payments Without Staff, fitDEGREE](https://www.fitdegree.com/post/one-person-fitness-studio-manage-bookings-solo)
- [Why Automating Your Fitness Business in 2026 is Key, Trainerize](https://www.trainerize.com/blog/automate-your-fitness-business/)
- [The $5K to $10K Low-Ticket Launch Blueprint](https://solopreneurcode.substack.com/p/low-ticket-launch-blueprint)
- [Effects of speed, agility, quickness training on change-of-direction speed in adolescent and young adult team sport athletes, Scientific Reports](https://www.nature.com/articles/s41598-026-46144-2)
