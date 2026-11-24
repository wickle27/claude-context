# In-Season Survival Kit: Product Spec and 2-Week Launch Plan
**Oliver Jordan Football Performance / Excelerate Sports LLC**
**Built:** August 6, 2026
**Price:** $27
**Ship target:** August 20, 2026

---

## The Product

| Field | Value |
|---|---|
| Name | The In-Season Survival Kit |
| Subtitle | Keep your athlete healthy, fueled, and fast from Week 1 to the last whistle |
| Price | $27 |
| Format | 3-part PDF package, delivered by email after checkout |
| Audience | Parents of athletes ages 9 to 18 currently in a season, any sport |
| Buying trigger | Week 4 to 6 fatigue. Athlete is sore, dragging, cramping, or slowing down. |

---

## Contents

| # | Component | Status | Work required |
|---|---|---|---|
| 1 | **The Game Week Playbook** | NEW, drafted in `01-game-week-playbook.md` | Coach review, then design |
| 2 | 4-Week Football Stretching Program | Finished 10-page PDF, exists today | Add the in-season adaptation page |
| 3 | Fueling the Future: Nutrition Guide for Young Athletes | Finished DOCX, 86 sections plus recipes | Convert to PDF |

---

## Two findings from the source audit

### Finding 1: The stretching program is not usable in-season as written

The existing PDF prescribes **2 sessions daily, 7 days per week**, morning and evening. An athlete at practice five days a week with a game on Friday cannot run that and will quit by day four. Nothing is wrong with the program. It was built for the offseason.

This is exactly why the bundle needs a third component. The Game Week Playbook is the connective tissue that makes the other two work during a season. It is also the honest answer to "why buy the bundle instead of the parts."

### Finding 2: Keep Smart Eats Nutrition out of this kit

The Smart Eats guide contains bodyweight calorie multipliers and explicit weight-loss instructions ("decrease your third choice carbohydrate intake by 10 to 15%"). Marketing weight-loss protocols to a 9 to 18 year old audience carries real risk, both to the athlete and to the brand. Fueling the Future covers the same ground with a growth and performance frame instead of a weight frame, which is the correct message for this age group.

**Recommendation: Fueling the Future goes in the kit. Smart Eats stays out.** If you want to keep selling Smart Eats, sell it separately to high school athletes only, with the weight-loss section removed or reframed.

---

## Proof points used in all copy

Only the four claims that appear identically in both `decisions.md` and `ojf-brand-system` are used, which sidesteps the unresolved conflict between those two files:

- 400+ athletes trained
- 20+ years coaching experience
- NASM Certified
- USATF Level 1

Contested claims (NCAA All-American, Nike SPARQ, 30+ college athletes, 56+ CoachUp reviews) are held out until you resolve the source-of-truth conflict. Add them back once settled and the copy gets stronger.

---

## 2-Week Sprint

### Week 1: August 6 to 13

| Day | Task | Time | Owner |
|---|---|---|---|
| Thu Aug 6 | Review the Game Week Playbook draft. Correct anything that is not how you coach. | 45 min | Oliver |
| Fri Aug 7 | Convert Fueling the Future DOCX to PDF. Add a cover page. | 30 min | Claude |
| Sat Aug 8 | Write the in-season adaptation page for the stretching program | 30 min | Claude, after your review |
| Mon Aug 10 | Design pass: covers for all three PDFs, consistent look | 90 min | Canva |
| Tue Aug 11 | Build the Systeme.io checkout and delivery email | 60 min | Oliver |
| Wed Aug 13 | Test the full purchase flow with your own card | 20 min | Oliver |

### Week 2: August 14 to 20

| Day | Task | Time | Owner |
|---|---|---|---|
| Fri Aug 14 | Sales page live. Copy is in `02-sales-page-copy.md`. | 60 min | Oliver |
| Sat Aug 15 | Tripwire placement: add the kit at $17 to the free lead magnet thank-you page | 30 min | Oliver |
| Mon Aug 17 | Email 1 to the list | 10 min | Oliver |
| Tue Aug 18 | Email 2 | 10 min | Oliver |
| Thu Aug 20 | Email 3 plus 3 social posts | 30 min | Oliver |
| Fri Aug 22 | Email 4, close | 10 min | Oliver |

Total build time: roughly 7 hours across two weeks, matching the 3 to 4 hours per week you allocated.

---

## Revenue Expectation

| Scenario | Units in first 30 days | Revenue |
|---|---|---|
| Conservative | 8 to 12 | $216 to $324 |
| Expected | 15 to 25 | $405 to $675 |
| Strong | 30 to 40 | $810 to $1,080 |

Add the $17 tripwire on existing ad traffic and expect another $100 to $300 a month on top, with no additional work after setup.

This does not replace groups and privates. It runs alongside them and it stays live and selling through the whole season, then again next August with no rebuild.

---

## Tier 2: The Web Version (built August 6)

`web/index.html` is a single self-contained file. No build step, no dependencies, no hosting cost beyond the Netlify account you already have.

| Feature | Detail |
|---|---|
| Setup | Parent picks Friday games, Saturday games, or two games a week. Saved, asked once. |
| Today view | Opens on the current day with that day's practice load, mobility, recovery, and fueling |
| Day strip | Tap any day. Game days are marked red, today is marked gold. |
| Two-games schedule | Full seven-day plan, not a footnote. Built for basketball and soccer families. |
| Game day checklist | Tappable, saves between visits, resets when you want |
| Soreness triage | Colour-coded three-column reference |
| Expandable sections | Three rules, in-season stretching adaptation, Week 6 wall |
| Video slots | Five placeholders ready for your filmed clips |

**To deploy:** drag the `web` folder onto Netlify, or ask and it can be pushed to a new site on your existing account. Deliver the link in the post-purchase email alongside the PDFs.

**Sequencing:** PDFs launch August 20. Web version goes to buyers around September 15 as a free upgrade, which gives you a legitimate reason to email them again.

---

## After Launch

Once this kit has 30 days of live data, the same three-part pattern repeats with assets you already own:

| Next kit | Components (all existing) | Window |
|---|---|---|
| Fall Recruiting Pack | 6 camp-agnostic assets from the Recruiting Camp Toolkit | November |
| Speed System | Draft v2, needs sign-off | December |
| Recruiting Camp Toolkit | As built, all 12 assets | January to April |

---

## Item Most Likely to Need Revision

**The Game Week Playbook's assumption of a Friday game and a five-day practice week.** That fits high school football in Central Ohio. It does not fit your Playmaker-age youth athletes, who often play Saturday with two or three practices, or the basketball and soccer families you are targeting in October, who may play two games a week with no clear recovery day. The draft includes a Saturday-game variant, but if a meaningful share of your buyers are multi-sport or two-game-a-week athletes, that variant needs to become a third column rather than a footnote.
