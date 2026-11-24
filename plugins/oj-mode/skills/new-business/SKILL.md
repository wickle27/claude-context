---
name: new-business
description: Takes a new business or product idea from raw concept to a registered oj-mode business with brand rules and starter skills. Use when the user says "new business", "I have an idea for", "should I start", or describes a venture not yet in the oj-mode business registry.
---

# New Business

Four gates. Stop at any gate the idea fails and report why.

## Gate 1: Screen (T4)

Use `business-idea-screener` if available, otherwise `judgment-pool`. Score:

| Criterion | Question | Score 1 to 5 |
|---|---|---|
| Fit | Uses existing assets: 20+ years ops, 400+ athlete network, coaching credentials, systems skill? | |
| Demand | Evidence someone pays for this now? | |
| Time | Runs within current capacity, or needs hires? | |
| Cash | Startup cost and months to break even | |
| Conflict | Any conflict with the employer role or existing OJF offers? | |

Go if total is 18 or higher and Conflict is 4 or higher. Otherwise report and stop.

## Gate 2: Define

Confirm with the user: name, one-line offer, audience, price point, channel, 45-day goal.

## Gate 3: Register

Append a block to `~/.oj-mode/businesses.md` (back up first) using the same fields as existing businesses: name, audience, voice, colors, proof points, banned phrases, output folder, skills table. If it is a sub-brand of OJF, set `Parent business: ojf` and inherit.

## Gate 4: Starter skills

Propose the 5 skills this business needs first, most valuable first. Typical set:

1. Offer and sales page
2. Content engine (posts or newsletter)
3. Customer communications
4. Delivery (the core service or product)
5. Scorecard (weekly KPIs)

For each, reuse an existing skill when one fits. For new ones, use `skill-creator` to draft them into this plugin's `skills/` folder, then add them to the business block.

## Deliver

- Screen scorecard
- Registered business block
- Starter skill list with status (reused or new)
- 45-day launch plan: weekly milestones, one metric per week
