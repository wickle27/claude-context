# OJF Blog Section Scope: "The Huddle"
**Date:** 2026-10-24
**Site:** oliverjordanfootball.com (Systeme.io, paid plan)
**Status:** Draft scope. Needs Oliver's approval before build.

---

## 1. Decision Flag (Read First)

This build reverses an authoritative decision.

| Item | Recorded Decision | This Scope |
|---|---|---|
| `decisions.md`, 2026-08-09, item 1 | "No full blog or separate content platform... no category/tag taxonomy." 3-5 static local-SEO pages only. | Revive `/blog` as a weekly content hub tied to the newsletter |
| `decisions.md`, Open Decisions | Newsletter platform: Systeme.io vs other | Resolves to Systeme.io |
| `projects.md` / `backlog.md` | "Local newsletter" in backlog, blocked on platform | Unblocks it |

**Action if approved:** log a new dated entry in `_System/Legs/OJF/decisions.md` superseding 2026-08-09 item 1.

---

## 2. Current State Audit (Live Site, 2026-10-24)

A blog already exists at `/blog` with 9 football posts. It is not linked from the homepage and still carries Systeme.io template filler.

| # | Finding | Severity | Fix |
|---|---|---|---|
| 1 | Blog is not in the homepage navigation or footer | High | Add "The Huddle" to main nav and footer |
| 2 | Template filler live on `/blog`: "Interiors," "15 Best Interior Decorating Secrets," lorem ipsum, "Best from Interiors / Life / Style," "BUY NOW!" button | High | Delete all template sections |
| 3 | Template links point off-site to `systeme.io/blog-template-70` (Home, Contact, Articles, About) | High | Remove or repoint to OJF pages |
| 4 | Blog nav links 404: About Me (`/398b95f1`), Playmaker (`/46b04d0f`), Elite (`/ca5d1db4`) | High | Repoint to `/aboutpage`, `/playmaker-football-academy`, `/elite-football-academy` |
| 5 | Blog nav is the old menu (About Me / Training and Programs / Schedule Your Assessment) and does not match the homepage | Medium | Match homepage nav |
| 6 | "Schedule Your Assessment" links to a hardcoded Calendly date in Nov 2025 | Medium | Use `calendly.com/ojordanfootball/discovery` |
| 7 | "JOIN OUR LIST" button opens Calendly, not an opt-in | High | Replace with a real email opt-in form |
| 8 | Duplicate SEO titles and meta descriptions across posts (several posts show "Why Young Athletes Shouldn't Just Play One Sport" and the same parent-encouragement description) | High | Unique title and meta per post |
| 9 | Blog home title tag is "Home page"; post list is "Post list page"; no meta descriptions | Medium | Set titles and meta |
| 10 | Three post excerpts repeat the same "Parent Playbook" description with a stray closing quote mark | Low | Rewrite excerpts |
| 11 | Mixed slug styles (`/blog/6dd97f09` vs `/blog/hydration101`) | Low | Set readable slugs on new posts. Leave live URLs as-is unless redirects are available |
| 12 | `/blog/ccbb639e` (Parent Playbook) returns a page with no heading detected | Low | Open and confirm content renders |

**Asset to keep:** 9 existing posts across Training & Performance, Nutrition & Recovery, and Recruiting & College Prep. These keep their URLs.

---

## 3. Recommended Architecture

**Reuse the existing `/blog`. Do not create a second blog.** It already lives on the domain and has 9 indexed posts.

| Element | Spec |
|---|---|
| Section name | **The Huddle** (provisional) |
| Positioning | "A coach's take on Ohio football." Buckeyes, Browns, Bengals, Ohio HS football, plus training lessons from the game. |
| Blog home | Hero with tagline + opt-in form, latest issue featured, category tiles, program CTA |
| URL | Keep `/blog` |

### Content Model

| Option | How It Works | Weekly Effort | SEO Value | Verdict |
|---|---|---|---|---|
| A. One post per story | 5 to 6 short posts per issue, email links to each | High | Highest | Too heavy for current workload |
| **B. One issue post per week** | Full issue on one page with anchored sections; email teases each section and links to its anchor | **Low** | Medium | **Recommended** |
| C. Email only | No blog post | Lowest | None | Loses site traffic |

Add one evergreen training article per month (Option B plus evergreen) to keep building local SEO.

### Categories

| Category | Status | Content |
|---|---|---|
| The Huddle | New | Weekly issue posts |
| Training & Performance | Keep | Evergreen training articles |
| Nutrition & Recovery | Keep | Evergreen |
| Recruiting & College Prep | Keep | Evergreen; links to the Recruiting Toolkit funnel |

---

## 4. Weekly Issue Post Template

| Block | Content | Length |
|---|---|---|
| Header | "The Huddle, Issue #__ · [Date]" | 1 line |
| Intro | Coach's 3-sentence opener | 3 sentences |
| Lead Story | Biggest Ohio football story + Coach's Take (why it happened, what it teaches) + source link | 150-200 words |
| Quick Hits | 3 to 4 items: Buckeyes, Browns, Bengals, national | 2-3 sentences each, source linked |
| Around the State | Ohio HS storylines: teams, scores, playoff picture | Team-level only (see Section 7) |
| Film Room | One play broken down: what the athlete did right technically | 100-150 words |
| Quiz | 3 questions, answers at the bottom of the post | 3 Q&A |
| Poll | Hot-take question; email options link to anchors or tagged links | 1 question |
| The Training Room, presented by OJF | One drill or tip tied to the Film Room play + program CTA | 75-100 words + button |
| Opt-in | "Get The Huddle every week" form | Form block |

---

## 5. Conversion Setup

| Element | Spec |
|---|---|
| Opt-in form | Name + email. Applies tag `huddle-subscriber` |
| Placement | Blog home hero, end of every post, sidebar if template supports it |
| Welcome email | 1 email: what to expect, latest issue link, soft Training Room CTA |
| Segmentation | `huddle-subscriber` stays separate from parent/client tags. Parents can hold both |
| Program CTA | One CTA per post: "Book a 15-minute fit call" (Calendly discovery) |
| Pricing | No prices in blog posts. Link to `/programsandpricing` instead |

---

## 6. SEO Standards (Every Post)

- Unique title tag: `[Topic] | The Huddle | Oliver Jordan Football`
- Unique meta description, 140-160 characters
- Readable slug: `/blog/huddle-issue-01`, `/blog/[keyword-phrase]`
- One local phrase where natural: Westerville, Central Ohio, Columbus
- Internal link to one program page and one evergreen post

---

## 7. Content and Compliance Rules

| Rule | Source |
|---|---|
| **No minor athlete names, faces, images, or video.** Ohio HS coverage stays at team, school, and score level. | `Legs/OJF/data-rules.md` (binding) |
| OJF athletes are never featured without consent on file plus Oliver's approval for that post | `data-rules.md` |
| Write original takes. Link to sources. Never copy articles. | Copyright |
| Use only licensed or owned images. No team logos or broadcast stills. | Copyright / trademark |
| Headlines must match the story. No drama bait. | `brand-voice.md` |
| Any price quoted must come from `decisions.md` | `CLAUDE.md` |

---

## 8. Build Plan (30-45 Days)

| Phase | Days | Tasks | Owner | Checkpoint |
|---|---|---|---|---|
| 1. Clean up | 1-5 | Fix audit items 1-10. Remove template filler, repair nav, fix titles and meta | Oliver in Systeme.io (Claude can assist in the browser) | `/blog` has zero template content and zero 404 links |
| 2. Build | 6-12 | Create "The Huddle" category, opt-in form + tag, welcome email, issue post template, newsletter email template | Oliver + Claude | Test signup tags correctly and welcome email fires |
| 3. Soft launch | 13-20 | Publish Issue #1 and #2. Send to OJF parent list with opt-in invite | Claude drafts, Oliver approves | 100 `huddle-subscriber` contacts |
| 4. Run | 21-45 | Weekly issue + 1 evergreen post. Track opens, clicks, fit-call bookings | Weekly cadence | 40%+ open rate, 1+ fit call sourced from The Huddle |

---

## 9. Open Decisions for Oliver

| Decision | Options | Recommendation |
|---|---|---|
| Supersede 2026-08-09 content decision | Yes / No | Yes, logged in `decisions.md` |
| Section name | The Huddle / other | The Huddle |
| Merge with `ojf-weekly-newsletter` or run separately | Merge / Separate | Merge: one weekly email, Huddle format |
| Send day | Tue recap / Fri preview / both | One send per week to start (Thursday) |

---

## 10. Anchor Links (Verified 2026-10-24)

**Confirmed:** Systeme.io blog posts render every element with an ID (live check on `/blog/hydration101`), and Systeme.io supports anchors two ways: an HTML element or an element's auto ID.

**Method:** Add an HTML element above each section in the issue post template with a fixed, readable ID. Auto IDs (e.g. `section-e365b612`) change when a post is duplicated, so do not use them.

| Section | HTML Element Code | Email Link Format |
|---|---|---|
| Lead Story | `<div id="lead-story"></div>` | `[post URL]#lead-story` |
| Quick Hits | `<div id="quick-hits"></div>` | `[post URL]#quick-hits` |
| Around the State | `<div id="around-the-state"></div>` | `[post URL]#around-the-state` |
| Film Room | `<div id="film-room"></div>` | `[post URL]#film-room` |
| Quiz | `<div id="quiz"></div>` | `[post URL]#quiz` |
| Poll | `<div id="poll"></div>` | `[post URL]#poll` |
| Training Room | `<div id="training-room"></div>` | `[post URL]#training-room` |

**Test before every send:** click each email button from a phone and desktop and confirm it lands on the right section.
