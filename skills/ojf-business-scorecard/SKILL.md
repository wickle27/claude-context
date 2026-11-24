---
name: "ojf-business-scorecard"
description: "Produces the OJF monthly and weekly business scorecard: revenue vs the $9-10K target, members, retention, capacity, inquiry to enrollment funnel, and three 30-day actions."
---

# OJF Business Scorecard (v1.0)

One page. Target, actual, trend, status, and what to do next. Built for an operator: the numbers first, then three actions.

## Data Sources (use what is connected; ask for exports for the rest)

| Data | Source | Fallback |
|---|---|---|
| Members, plan (1 or 2 days), program, start and cancel dates | Payment and membership records (Stripe or Systeme.io) | Export or Oliver's roster sheet |
| Attendance | Glide / Google Sheets session tracker | Tracker export |
| Flex, private, semi-private, drop-in revenue | Payment records | Export |
| Digital products ($27 Recruiting Camp Toolkit, bumps) | Systeme.io | Export |
| Inquiries | JotForm submissions, Meta lead forms, inbox | Oliver's count |
| Fit calls booked and held | Calendly | Oliver's count |
| List growth | Systeme.io contacts (Parent List, lead magnets) | Export |
| Reviews | CoachUp count | Oliver's count |
| Ad spend | Meta Ads export | Oliver's number |

Pricing and plan definitions come from `ojf-brand-system`. Compute every figure in code from the data. Mark any number Oliver supplied verbally as "reported." Missing data gets "no data," never an estimate.

**Zapier note:** Meta lead-form inquiries stopped flowing to Systeme.io when Zapier was cancelled (October 2026). Count them from Meta directly until the replacement is live, and report how many have no recorded follow-up.

## Metrics and Definitions

| # | Metric | Definition | Target |
|---|---|---|---|
| 1 | Total revenue | All OJF revenue collected in the month | $9,000 to $10,000 per month (long-term goal) |
| 2 | Membership MRR | Sum of active membership billing for the month | Set by Oliver |
| 3 | Active members | By program (Playmaker, Elite) and plan (1 or 2 days) | Set by Oliver |
| 4 | Capacity utilization | Members per group slot / 10 (group cap) | Set by Oliver |
| 5 | New members | Memberships started this month | Set by Oliver |
| 6 | Churn | Members who canceled / members at month start | Set by Oliver |
| 7 | Attendance rate | Sessions attended / sessions scheduled for members | Set by Oliver |
| 8 | Inquiries | New parent inquiries, by source | Set by Oliver |
| 9 | Inquiry to call | Fit calls held / inquiries | Set by Oliver |
| 10 | Call to enroll | Enrollments / fit calls held | Set by Oliver |
| 11 | Revenue mix | Membership vs Flex vs Private vs Digital share | Membership as the majority |
| 12 | Revenue per athlete | Total athlete revenue / paying athletes | Trend |
| 13 | Discount usage | Members on WELCOMEBACK or SIBLING | Trend |
| 14 | Digital sales | Toolkit units and revenue, order-bump take rate | Trend |
| 15 | List growth | Net new contacts (Parent List, lead magnets) | Trend |
| 16 | CAC (when ads run) | Ad spend / new members from paid sources | Trend |
| 17 | Proof | CoachUp review count | Trend |

Where Oliver has not set a target, show the trend only and list "targets to set" once at the bottom. Never invent a target.

## Status Rules

| Status | Rule |
|---|---|
| 🟢 On track | At or above target, or improving for two straight months when no target exists |
| 🟡 Watch | Within 10% below target, or flat |
| 🔴 Off track | More than 10% below target, or declining two straight months |

Compare against prior month and the same month last year when data exists. Name the season (in-season, winter academy, camp prep, summer) since enrollment is seasonal.

## Output

```
OJF Scorecard: [Month YYYY] | Season: [phase]

Headline: [one sentence: revenue vs target and the single biggest driver]

| Metric | Target | Actual | Prior Month | Trend | Status |
|---|---|---|---|---|---|

Funnel: Inquiries [n] > Calls [n] ([%]) > Enrolled [n] ([%])
Members: Playmaker [n] (1x [n] / 2x [n]) | Elite [n] (1x [n] / 2x [n])
Gap to $9K: [$ amount] = about [n] more 1 day memberships at current mix

Three Actions (next 30 days)
| Action | Owner | Due | Metric it moves |
|---|---|---|---|

Data gaps: [missing sources]
Targets to set: [list]
Review flag: [the one number most likely to be wrong and why]
```

Weekly version: rows 1, 3, 5, 6, 8, 9, 10 only, plus one action.

For a standing view, offer to build or update a Dashboard artifact so the numbers refresh in one place instead of a new report each month. Save Oliver's copy to `~/OJF-Cowork/outputs/YYYY-MM-DD-ojf-scorecard.md` when his computer is connected.

## Privacy

Athletes are minors. Use first names or initials only, and only where a row needs it. Never include parent payment details.

## Related Skills

- `ojf-brand-system`: plans, prices, codes
- `ojf-sales-enablement`: fixes for call and close rates
- `ojf-landing-page-cro`: fixes for inquiry volume
- `ojf-parent-communications`: retention and win-back messages
- `ojf-social-campaign-manager`: campaigns to move the funnel