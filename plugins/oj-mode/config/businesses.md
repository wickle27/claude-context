# Business Registry

Every business `oj-mode` serves. One block per business. `/oj-mode new business` appends here.
Local overrides live at `~/.oj-mode/businesses.md`. Overrides win.

---

## ojf
- **Name:** Oliver Jordan Football Performance (Excelerate Sports LLC)
- **Location:** Westerville, Ohio
- **Audience:** Parents of athletes ages 9 to 18; the athletes themselves
- **Brand source of truth:** `ojf-brand-system`
- **Colors:** Navy #0F2747, Gold #D9A441, White #FFFFFF, Charcoal #1F1F1F
- **Voice:** Clear, coach-led, practical, confident, no hype
- **Proof points:** 400+ athletes trained, 20+ years experience, NASM, Nike Spark, USATF Level 1
- **Banned phrases:** beast mode, grind 24/7, savage, secret formula, instant results, guaranteed scholarship
- **Output folder:** `~/OJF-Cowork/outputs/` as `YYYY-MM-DD-[description].md`
- **Image briefs:** `~/OJF-Cowork/outputs/image-briefs/YYYY-MM-DD-[asset-name]-brief.md`
- **Skills:**

| Task | Skill |
|---|---|
| Training session or practice plan | `ojf-session-builder` |
| Athlete evaluation or testing | `ojf-athlete-assessment` |
| Parent email, text, policy note | `ojf-parent-communications` |
| Answering a parent question | `ojf-parent-question-engine` |
| Social post or caption | `ojf-content-creator` |
| Carousel | `ojf-carousel-builder` |
| Multi-week social campaign | `ojf-social-campaign-manager` |
| Weekly newsletter | `ojf-weekly-newsletter` |
| Lead magnet | `ojf-lead-magnets` |
| Landing page or conversion fix | `ojf-landing-page-cro` |
| Sales script, offer, objection handling | `ojf-sales-enablement` |
| Business KPIs and scorecard | `ojf-business-scorecard` |

## athlete-app
- **Name:** OJF Athlete Training App
- **Status:** In build
- **Parent business:** ojf (inherits brand, voice, banned phrases)
- **Audience:** Athletes 9 to 18, parents, OJF coaches
- **Data rules:** Minors' data. Collect the minimum. Parent consent required under 13 (COPPA). No public profiles by default.
- **Repo:** to be linked
- **Skills:**

| Task | Skill |
|---|---|
| Feature spec, roadmap | T3 build: spec agent + `verify-output` |
| Architecture or stack choice | T4 `judgment-pool` |
| Workout content inside the app | `ojf-session-builder` |
| Code review, debugging | `code-review` in the app repo |

## trading
- **Name:** Structured options trading workflow
- **Risk rule:** Educational and personal workflow only. Never present output as financial advice. Every trade plan states max loss.
- **Skills:**

| Task | Skill |
|---|---|
| Daily watchlist | `gw-daily-hitlist-monitor` |
| Indicator calc | `gw-indicator-engine` |
| Direction check | `gw-directional-validator` |
| Signal grade | `gw-signal-grader` |
| Move forecast | `gw-movement-forecaster` |

## digital
- **Name:** Digital business and content systems
- **Skills:**

| Task | Skill |
|---|---|
| Campaign plan | `marketing:campaign-plan` |
| Email sequence | `marketing:email-sequence` |
| SEO | `marketing:seo-audit` |
| Brand check | `marketing:brand-review` |
| General small-business ops (cash, invoices, CRM, hiring) | `small-business:smb-router` |

---

## Excluded

- **Healthcare operations (employer role).** Not routed through this plugin. No employer data, patient information, or internal documents. Generic, self-authored frameworks are allowed only when the user states they contain no employer data.
