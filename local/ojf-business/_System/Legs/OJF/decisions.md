> **Scope: OJF leg only.** Authoritative OJF pricing, offers, and product decisions.
> Entity-wide rules live in `_System/`. Where they conflict, the stricter rule applies.

# OJF Decisions Log

Decisions made, when, and why. Newest first. Anything here overrides older files that say otherwise.

---

## 2026-11-16 — Checkout guarantee is 30 days; one checkout per program with a day selector (AUTHORITATIVE)
Confirmed by Oliver in chat 2026-11-16. Pre-change copy: `99_Archive/2026-11-16-guarantee-30-days/`.

**1. The checkout satisfaction guarantee is 30 days, not 60.** Live checkout pages (`/checkout-page-playmaker-football-academy`, `/checkout-page-elite-oneweek`, `/checkout-page-private-training`) said 60 days and must read 30.

**2. One or two training days is chosen on the checkout as a price plan, not by coupon code.** One checkout per program, two price plans (one day per week, two days per week). The discount-code idea for two days is dropped.

**3. Families may pay without a call for Playmaker, Flex, and Private.** Elite stays call first. Capacity is protected by the Systeme.io sales limit on each checkout and by session caps in Athlete HQ.

**Open:** Playmaker two days per week at $295/month still needs Oliver's confirmation before a price plan is added. Seat cap per checkout not yet set.

---

## 2026-11-16 — Elite two-day rate, app name Athlete HQ, nurture email links (AUTHORITATIVE)
Confirmed by Oliver in chat 2026-11-16. Pre-change copy of this file: `99_Archive/2026-11-16-decisions-elite-2x-athlete-hq/`.

**1. Elite Football Academy, two days per week: $375/month.** Confirmed as current pricing. This reverses the 2026-09-28 retirement of "all 2x/week monthly rates" for Elite only. Elite one day per week stays $225/month.

**2. The app name is Athlete HQ.** Re-confirmed by Oliver 2026-11-16 after a slip in chat. "AthleteHD" is retired as a name. **No Basic or Advanced tiers for now.** Membership includes "Athlete HQ", one regular service. Do not write "Athlete HQ Basic". The Plus tier is not launched and is not quoted or promoted.

**2a. The current app is the GitHub build** (`athletehq` repository, Cloudflare stack). The Supabase "Athlete Hub" approved 2026-08-16 was a different product and is not current. Registry updated in `_System/projects.md`.

**3. Links are approved inside the automated prospect nurture emails** (7-Day At-Home Speed Starter sequence). This is a scoped exception to the "never ask a parent to click a link in the email" voice rule. The rule still applies to one-to-one client messages.

**Open:**
- Playmaker two days per week at $295/month is on the live site ("opens in January") but was not confirmed in chat. Do not quote it until Oliver confirms.
- Live pages still say "AthleteHD Basic": home, `/playmaker-football-academy`, `/elite-football-academy`, `/programsandpricing`. Rename in Systeme.io.
- `ojf-brand-system` skill still says AthleteHD and lists 2x/week rates as retired. Needs updating.
- `ojf-parent-communications` skill still carries the pre-2026-09-28 price list. Needs updating.

---

## 2026-09-28 — Credential spelling: Nike SPARQ (AUTHORITATIVE)
Confirmed by Oliver. The correct spelling is **Nike SPARQ**. Not "Nike Spark." Supersedes the 2026-08-02 proof-point wording. Proof point now reads: **Nike SPARQ / NFL methodology**. Updated in `_System/business-context.md`, `Legs/OJF/business-context.md`, and `Blueprints/2026-05-17-blueprint-1-person.md`. The `ojf-brand-system` skill and Claude preferences still say "Nike Spark" and need a manual update.

---

## 2026-09-28 — Monthly membership model adopted, pricing reset (AUTHORITATIVE — supersedes 2026-08-07 pricing)
Confirmed by Oliver, revised same day (v3). Full reasoning, policy language, and AthleteHD plan: `2026-09-28-pricing-strategy.md` (same folder).

**1. Monthly membership is back and is the primary offer.** Reverses decision #3 of 2026-08-07 ("No subscription or monthly membership model"). The make-up tracking concern is handled by policy: missed sessions do not roll over, individual makeups are not guaranteed, families who need flexibility buy Flex.

**2. Pricing:**

| Program | Monthly | Drop-In | 4-Pack | 8-Pack | 12-Pack |
|---|---|---|---|---|---|
| Playmaker Academy (9–12) | $170/month | $50 | $200 | $360 | $500 |
| Elite Football Academy (13–18) | $225/month | $60 | $240 | $440 | $600 |

| Private & Semi-Private | Price |
|---|---|
| Private Training | $80/session, flat (4 = $320, 8 = $640, 12 = $960). No volume discount. |
| Semi-Private Partner Session | $140 per pair ($70 each) |
| Semi-Private Partner 4-Pack | $560 per pair ($70 each/session) |

Semi-private applies only when both athletes train together in the same session with a shared focus. Otherwise, book private separately. Offered by request.

**Sibling discount: 15% (CONFIRMED 2026-09-28).** Additional siblings, same household, on monthly memberships and Flex Packs (4/8/12). Not on Drop-In, Private, or Semi-Private. Same training period, no stacking. Website shows the rule only, not discounted prices; apply manually or at checkout.

| Additional Sibling (internal) | Monthly | 4-Pack | 8-Pack | 12-Pack |
|---|---|---|---|---|
| Playmaker | $144.50/month | $170 | $306 | $425 |
| Elite | $191.25/month | $204 | $374 | $510 |

**3. Website hierarchy:** Monthly Membership → AthleteHD Basic included → Flex Packs ("Need more schedule flexibility?") → Private Training → Semi-Private Partner Training (by request) → sibling discount note. Monthly and Flex are never presented as equal options. The site sells a membership-based development program, not a session menu.

**4. Membership includes:** live academy training, reserved roster spot, monthly training calendar, AthleteHD Basic, at-home resources, parent resources, development guidance, priority over Flex and Drop-In athletes. Never describe membership as a guaranteed number of sessions.

**5. Policy:** no rollover on missed sessions; planned closures communicated before the month begins; coach cancellation or weather/facility issue gets a group reschedule, bonus session, or training credit when appropriate. Approved FAQ language lives in the strategy file.

**6. AthleteHD:** Basic is included with monthly membership (reusable resource library, build once). Plus is NOT launched. Future targets: Playmaker Plus +$30/month, Elite Plus +$40–50/month, template-based only. Do not quote or promote Plus.

**Rules:** group pricing is never above private ($80). Per-athlete ladder: group $60 max, semi-private $70, private $80. Semi-private sits above every group tier and below private. Semi-private revised twice on 2026-09-28: 4-pack $440 ($55/athlete, undercut Elite Flex) → $480 ($60/athlete, matched Elite Flex) → final $140 session / $560 4-pack ($70/athlete). Quote semi-private per pair.

**Retired, do not quote:** Playmaker $160/month, Elite $200/month; flat $50/$180/$340/$480 flex table; 2026-08-07 pack table (Elite $65 drop-in, $230 4-pack; Playmaker $180/$340/$480); Private $70/session and $260/$500/$720 packages; Semi-private $120 session and $440/$480 4-packs; the "no monthly membership" competitive wedge.

**Open:**
- `ojf-brand-system` skill and the claude.ai Project instructions still carry older pricing and need updating.

---

## 2026-08-16 — Athlete Hub app approved (AUTHORITATIVE)
Confirmed by Oliver in chat, in response to seeing islandbuilttraining.com/coach/workouts and wanting the same for OJF, aimed squarely at his stated attendance problem.

**Scope approved:** coach + parent/athlete login web app. Coach assigns workouts and marks attendance per session (not athlete self-check-in); parents log in and see only their own linked athlete's workouts and attendance. MVP is lean: roster, workout assign/complete, attendance mark/view. Progress charts, PRs, and the age-appropriate testing battery are explicitly phase 2.

**Data storage exception approved:** a new Supabase database, scoped to this app only — see `data-rules.md` for the exact boundary. This is the first athlete data ever stored outside Drive/`/Athletes`.

**Builder:** Claude Code. Stack: React/TypeScript/Vite/Tailwind + Supabase (Postgres/Auth/RLS) + Netlify. Built 2026-08-16; full plan and setup steps live in `Athlete-Hub/SETUP.md`. Status tracked in `projects.md`.

---

## 2026-08-09 — Complete Speed System: title, price, structure approved (AUTHORITATIVE)
Confirmed by Oliver, resolving the 4 open items in `program-draft-v2.md`.

**Title:** "First Step Fast: The OJF 5-Week Football Speed System"

**Price:** $67 for the PDF. Flagship-tier depth (5 weeks, two tracks, 35 drills, testing battery) priced at the top of the suggested $47–67 range.

**Structure:** Week 4 Elite combo (reaction + flying 10s same week) and Playmaker caps (2 days/wk, no flying 10s, plyo Tier 2 max, 40–60 contacts) approved as drafted, no changes.

**TMP-002 (In-Season 20-Minute Sharpener) fall pull-forward:** No preference given — defaulting to keeping it in the normal 18-drill approval batch rather than pulling it forward as a standalone fall offer. Revisit if fall retention content becomes urgent before the batch review happens.

**Still open, blocking launch:** the 17 remaining expansion drills (18 total minus TMP-002 default) still need Coach Oliver's approve/edit/cut pass before entering `ojf_drill_db_updated.xlsx` or the final PDF. This is a coaching-judgment review, not a filing task — estimated ~45 minutes per the production notes.

---

## 2026-08-09 — Content and store model decided (AUTHORITATIVE)
Confirmed by Oliver. Two decisions, both close open items from `_System/Plans/2026-08-09-website-architecture.md`.

**1. Content/SEO model:** No full blog or separate content platform. Build a small number (3-5 to start) of static local-SEO pages directly on Systeme.io, each targeting one named search phrase from the Phase 6 list (e.g. "football training Westerville," "football speed training Central Ohio"). No content-ops system, no category/tag taxonomy, no second platform. Email (`ojf-weekly-newsletter`) and social remain the primary content channels; these pages exist purely to capture organic local search.

**2. Store model:** Keep funnel-per-product as the primary sales model — every ad, social CTA, and email link keeps pointing at one dedicated funnel per product, unchanged. Add exactly one low-priority "All Programs & Guides" catalog page for people who land on the site directly and want to browse. That page is never used as a CTA destination in marketing. Reasoning: a multi-product store page as the primary model would conflict with the single-CTA-per-page rule in `ojf-landing-page-cro`.

---

## 2026-08-07 — USATF credential resolved (AUTHORITATIVE)
Confirmed by Oliver: the correct credential is **USATF Level 1**. Not "Level 1 and 2." Not "Level 1 & Level 2."

Every OJF asset, page, and file uses exactly: **USATF Level 1**.

**Local files:** corrected. `Blueprints/2026-05-17-blueprint-1-person.md` said "Level 1 & Level 2" and was fixed (backup saved). All 2026-08 outputs already used Level 1. No other local file carried the wrong claim.

**Live pages still wrong — Oliver to fix in Systeme.io:**

| Page | Current text |
|---|---|
| `/opt--in` | "NASM · USATF Level 1 and 2 certified" |
| `/checkout` | "NASM · USATF Level 1 and 2 certified" |

Any other page, PDF, or email carrying the Level 1 and 2 wording needs the same correction. This is a credential claim on pages people pay from, so it is a correctness issue, not a style one.

---

## 2026-08-07 — Fall offer named, funnel status corrected
**Fall offer name:** "Off Season Football Program." Chosen by Oliver, provisional. Same flex-pack pricing as the Summer table, new name and window replacing "Summer Flex Clinic 2026" after August 16.

*Flag for Oliver:* football season runs August through November, so "off season" during the season may read wrong to a parent whose kid plays Friday. Worth revisiting before it goes on a sales page.

**Recruiting Camp Toolkit funnel: BUILT AND LIVE.** Corrected 2026-08-07 by auditing the live pages. Five pages: `/opt--in`, `/thank-you-6a58745b7fe4a`, `/checkout`, `/toolkit` (confirmation plus upsells), `/toolkitportal` (delivery dashboard, renamed from `/toolkitt` on 2026-08-07). It has never received traffic.

**Two high-ticket offers already live** on the confirmation page: Camp Prep Intensive $297 (4 in-person sessions) and Recruiting Readiness Consultation $147 (60-minute Zoom, film and resume review). These were not previously recorded anywhere in `_System`. Full audit: `Outputs/2026-08-07-recruiting-funnel-audit.md`.

**Consequence:** the planned November product build is cancelled. The $147 consultation already serves the post-season film-and-outreach window at 5x the price with zero build cost.

**Open:** live pages claim "USATF Level 1 and 2 certified." `decisions.md` and `ojf-brand-system` say "USATF Level 1." Oliver to confirm which is correct.

---

## 2026-08-07 — Pricing resolved, sibling discount confirmed, no subscriptions (AUTHORITATIVE)
Confirmed by Oliver. Three decisions:

**1. The tiered Summer program table in `ojf-brand-system` is the current, authoritative pricing.** The flat single-column table from 2026-07-11 is retired. Pricing by track:

| Pack | Playmaker (9–12) | Elite (13–18) | Private (all ages) |
|---|---|---|---|
| Drop-in / Single | $50 | $65 | $70 |
| 4-Pack | $180 | $230 | $260 |
| 8-Pack | $340 | $440 | $500 |
| 12-Pack | $480 | $600 | $720 |

**2. Sibling discount CONFIRMED at 15%.** Applies to the second and subsequent sibling, on the equal or lower-priced package, same training period, no stacking. Cleared to publish and quote.

**3. No subscription or monthly membership model.** Flex packs and drop-ins only. Reason: Oliver's schedule changes, and a monthly model forces make-up session tracking he does not want to manage. This also protects the stated competitive wedge (no monthly contract) against Redline, Ohio Athletic Performance, Greene Speed, and SportsOhio. The historical "Playmaker Academy $160/month" and "Elite Football Academy $200/month" rates are retired and must not be quoted.

**Open:** the pack table is currently framed as the "Summer Flex Clinic 2026" offer, which expires August 16. Pricing carries forward; the offer name and window need a fall replacement.

---

## 2026-08-02 — Proof points confirmed (AUTHORITATIVE)
Confirmed by Oliver: **400+ athletes trained**, **20+ years experience**, **NASM**, **USATF Level 1**, **Nike Spark / NFL methodology**. The older "USATF Speed Endurance coaching background" wording is retired. `business-context.md` Reference Points updated to match. Every skill and every piece of marketing copy pulls proof points from that table and does not vary them.

## 2026-08-02 — Pricing pointer fixed in business-context
`business-context.md` no longer points to the nonexistent `/docs/PRICING_SOURCE_OF_TRUTH.md`. It now carries the 2026-07-11 authoritative table inline and names `decisions.md` as the source of truth. The sibling discount is marked LEANING / DO NOT PUBLISH in both files until confirmed.

## 2026-08-02 — Seasonal operating mode documented
The 2026-07 seasonal pivot is now written into `business-context.md` as a Seasonal Operating Mode table. In-season (from Aug 2026) work leads multi-sport speed and agility; offseason returns to football focus. Content, offers, and research loops check the mode before producing anything.

## 2026-07-11 — Workspace cleanup (archive, don't delete)
Root-level strays, backups, superseded drafts, and expired May campaign outputs moved to `_Archive/2026-07-11-cleanup/` (see its README for the full manifest). Current strategy docs now live in `_System/Plans/`, automation SOPs in `_System/SOPs/`. Products, athlete waivers, coaching resources, and funnel deliverables untouched. Convention going forward: dated working files get created inside `Outputs/` or a project folder, never at the root; anything superseded gets archived, not deleted.

## 2026-07-11 — AI operating system adopted
Claude (Fable) defines projects and writes briefs; builds are assigned per project to Claude Code (connector/business work) or Codex GPT-5.6 (pure code work). One builder per project. Details in `ai-operating-system.md`.

## 2026-07-11 — Pricing (AUTHORITATIVE — supersedes all older pricing tables)
- Drop-In: **$50**
- 4-Pack: **$180**
- 8-Pack: **$340**
- 12-Pack: **$480**
- Sibling discount: 15% off second+ sibling, on the equal/lower-priced package, same training period, no stacking (leaning — confirm before publishing).

**Why:** three conflicting pricing tables existed; this resolves the backlog's #1 blocker. Any file with different pricing is deprecated.

## 2026-07-11 — Speed System is the flagship digital product
OJF Complete Football Speed System (draft v2, 5 weeks, Playmaker 9–12 + Elite 13–17/18 tracks) is SOLD as the flagship product. Homework Hub stays free/client-only as funnel + retention. Still open: v2 sign-off, final title, PDF price ($47–67 suggested).

## 2026-07 — Media consent reads from JotForm
The JotForm onboarding form already collects image/photo/video social-media consent; submissions live in Drive. No separate consent tracker will be built — spotlight/proof workflows read consent from existing submissions.

## 2026-07 — Seasonal pivot
Football season (from Aug 2026) slows football training → pivot messaging and offers to multi-sport speed & agility (basketball, soccer, baseball) during the season; football-focused in the offseason.

---

## Open decisions

| Decision | Needed from Oliver | By |
|---|---|---|
| Speed System v2 sign-off + title + PDF price | Review draft v2 | Before Aug launch |
| Newsletter platform | Pick (Systeme.io vs other) | Next month |
| First joint build: voice-feedback loop scope | Approve brief | This week |
