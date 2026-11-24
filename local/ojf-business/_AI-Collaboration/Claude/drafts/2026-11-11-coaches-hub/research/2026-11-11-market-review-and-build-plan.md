# Coaches Hub: Market Review and Build Plan

Date: 2026-11-11
Working brand name: Program Standard (placeholder, not approved)
Prototype: https://claude.ai/artifact/6KX3ht133J7AcnvLLpVLrj
Prototype source: `site/index.html`

## 1. Decisions locked

| Decision | Status |
|---|---|
| Sport | Football only at launch |
| Brand | Standalone, coach facing. Separate from OJF. |
| Business model | Free tier plus paid membership |
| Reference sites | WinLabs (tool platform: call sheet, practice plans, scouting) and CoachTube (course marketplace) |
| Platform | Systeme.io is available. Hybrid build recommended. |

## 2. Decisions open

| Decision | Recommendation |
|---|---|
| Target segment | Youth, middle school, and small high school staffs |
| Brand name | Needed before phase 1 |
| Systeme.io account | Separate account or clean tag structure, apart from the parent audience |
| Leadership content | Keep as a "Program" category inside the football library |

## 3. Market

| Segment | Size | Source quality |
|---|---|---|
| High school 11-player programs | 14,269 schools, about 1.03M players (2024-25) | NFHS survey, solid |
| High school coaches | Roughly 110K to 170K | Estimate at 8 to 12 coaches per program |
| Youth tackle players ages 6 to 14 | 2.58M | 2013 study, dated |
| Youth coach certifications | 900K+ completed since 2013 | Counts repeat certifications, not unique coaches |
| Trend | High school flat. Youth tackle ticking back up. Girls flag up 60% in one year. | 2025 and 2026 reports |

## 4. Competitors and price anchors

| Competitor | What it sells | Price | Implication |
|---|---|---|---|
| Hudl | Video and analysis | $900 to $3,300 per team per year | Do not compete on video |
| Glazier | Clinics plus online education | $139 one coach, $399 four coaches, $499 to $529 whole staff | Owns high school education. Price below it. |
| Glazier Drive only | Online library | $12 per month, billed annually | Ceiling for an individual content plan |
| FirstDown PlayBook | Play drawing and playbooks | $750 per year, unlimited users | Staff budgets do pay for tools |
| Tackle Football Playmaker | Youth playbook app | $7 to $11 per month | Youth coaches pay small monthly amounts |
| CoachTube | Course marketplace | About $10 to $30 per hour of content | Courses are an add-on, not the core |

Not verified: pricing for WinLabs, X&O Labs, Pro Quick Draw, and GameStrat. Current youth participation figures need a better source.

## 5. The gap

Video, playbook drawing, and high school clinics are taken. No competitor found owns weekly planning for the volunteer or small-staff coach:

- Age-appropriate practice plans
- A simple call sheet
- Safe contact progressions
- Parent communication

This matches the founder's credentials with athletes ages 9 to 18.

## 6. Product, version 1

| Component | Free | Paid |
|---|---|---|
| Practice plan builder | Build and view | Save, print, share with staff |
| Call sheet builder | Sample sheet | Your own calls, print to wristband or PDF |
| Library | 15 resources | 40+ drills, installs, team talks, templates |
| Monday email | Yes | Yes, plus archive |
| Courses | 1 starter course | All courses |

Out of scope for version 1: scouting and video.

## 7. Pricing

| Plan | Price | Buyer |
|---|---|---|
| Free | $0 | Any coach |
| Coach | $12 per month or $99 per year | Individual coach |
| Staff | $349 per year, unlimited coaches | Head coach or athletic director |
| League | $1,500 per year and up | Youth league board |

Profit levers:

- Staff and league licenses. One league sale equals about 15 individual subscriptions.
- One-off kits such as a season-in-a-box at $29 to $49.
- Equipment affiliates.
- Outside instructors on revenue share, later.

Planning target, not a forecast: 300 coaches, 60 staffs, and 5 leagues is about $58K in annual recurring revenue.

## 8. Platform: systeme.io hybrid

| Need | Systeme.io | Notes |
|---|---|---|
| Marketing site and landing pages | Yes | Funnel and page builder |
| Free signup and Monday email | Yes | Email and automation built in |
| Paid membership and checkout | Yes | Sources report no platform transaction fees |
| Courses and gated library | Yes | Course and membership areas |
| Saved practice plans and call sheets | No | No per-user database for custom tools |
| Staff and league seats | Partial | Not true seat management |

| Option | How it works | Tradeoff |
|---|---|---|
| A. Systeme.io only | Tools become templates and printable generators | Fastest. Weaker against tool competitors. |
| B. Hybrid (recommended) | Systeme.io runs site, checkout, email, courses. Tools run as a small web app on a subdomain. | Two systems to maintain |
| C. Custom build only | Everything custom with Stripe | Rebuilds what is already paid for |

Not verified: which systeme.io plan unlocks the API and webhooks, and whether custom code blocks are allowed on the current plan.

## 9. Build plan

Coaches buy from January through August.

| Phase | Window | Built on | Deliverable | Measure |
|---|---|---|---|---|
| 1 | Now to mid-December | Systeme.io | Brand locked. Sales page, waitlist, Monday email automation. | 200 emails |
| 2 | Mid-December to January | Systeme.io | Free member area: 15 resources, starter course, printable practice plan generator | 500 emails, 30% open rate |
| 3 | February to March | Systeme.io plus tool app | Paid plans. Saved practice plans and call sheets. | 50 paid, 5 staff licenses |
| 4 | April to July | Both | Staff and league licensing push before camp | 3 league licenses |

## 10. Next actions

| # | Action | Owner |
|---|---|---|
| 1 | Approve target segment | Oliver |
| 2 | Choose brand name and domain | Oliver |
| 3 | Confirm systeme.io plan name and account approach | Oliver |
| 4 | Draft phase 1 sales page copy and section layout | Claude |
| 5 | Draft waitlist and Monday email sequence | Claude |
| 6 | Draft first 15 free library resources | Claude, with Oliver review |

## 11. Model use

| Work | Model tier |
|---|---|
| Strategy, architecture, payments and login code | Top tier |
| Drafting library content, emails, course outlines | Sonnet |
| Tagging, formatting, bulk rewrites | Haiku |

## 12. Prototype status

- Single page, sample content, placeholder pricing.
- Working: call sheet filter, practice plan generator, library filters.
- Not working: signup form, payments, logins, saved data.
- Tested in a browser by Claude on 2026-11-11, desktop and phone width. No console errors.
- Local copy (`site/index.html`) updated 2026-11-11: now a standalone HTML document, pricing and tiers match section 7, scouting removed per section 6. The published artifact link above still shows the earlier version.

## Sources

- NFHS: https://nfhs.org/stories/high-school-football-continues-to-rebound-from-pre-pandemic-decline
- NFHS 2024-25 survey: https://a-us.storyblok.com/f/1022696/x/85a6414d04/2024-25-nfhs-high-school-athletics-participation-survey.pdf
- Glazier season pass: https://glazierclinics.com/pricing
- Glazier Drive: https://www.glazierclinics.com/drive-pricing
- Glazier digital: https://glazierclinics.com/pricing-digital
- FirstDown PlayBook: https://firstdown.playbooktech.com/coaches-community/consistent-transparent-playbook-pricing
- Tackle Football Playmaker: https://www.tacklefootballplaymaker.com/pricing
- Hudl high school pricing: https://www.hudl.com/pricing/high-school
- Hudl Assist pricing: https://www.hudl.com/pricing/high-school/assist
- USA Football accreditation: https://wtop.com/education/2022/04/usa-football-takes-a-major-step-in-coaching-accreditation/
- Youth football growth: https://www.adn.com/sports/national-sports/2026/08/29/youth-football-is-growing-again-as-coaches-adapt-to-cte-concerns/
- Youth participation study: https://www.foxsports.com/stories/other/study-youth-football-participation-up-in-13
- CoachTube: https://coachtube.com/coach
- Systeme.io pricing: https://www.capterra.com/p/198994/Systeme/pricing/
- Systeme.io review: https://www.schoolmaker.com/blog/systeme-io-review
