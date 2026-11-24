---
name: oj-mode
description: Single front door for all of Oliver Jordan's business work (OJF football performance, the OJF athlete app, trading workflow, digital business, and any new business). Use whenever the user types /oj-mode, or asks for business work that needs rigor, multiple steps, a decision, or more than one skill. Classifies the task, picks the business and tier from the config files, routes to the right skill, fans out agents when the tier calls for it, and verifies the output before delivery.
---

# OJ Mode

One entry point. Read the task, route it, run it at the right cost, verify it, deliver it.

## Step 0: Load config

1. Read `~/.oj-mode/models.md` and `~/.oj-mode/businesses.md` if they exist.
2. Otherwise read `config/models.md` and `config/businesses.md` from this plugin's root (two levels up from this file).
3. If neither exists, tell the user to run `/setup-oj-mode` and stop.

## Step 1: Classify

Produce this block internally before doing any work:

| Field | Value |
|---|---|
| Business | Key from `businesses.md` (ojf, athlete-app, trading, digital, or new) |
| Task type | One line |
| Tier | T1 to T5 from `models.md`, or the tier the user forced inline |
| Route | Skill name(s) from the business block |
| Fan-out | None, parallel workers, judgment pool, or cross-check |
| Output | Format and save location |

Rules:
- If the task matches an excluded area in `businesses.md`, decline that part and say why in one line.
- If the business is ambiguous, ask one question before starting. Do not guess.
- If the task is "new business" or describes an idea not in the registry, route to `new-business`.
- Show the user one line at the top: `Tier T3 | ojf | ojf-social-campaign-manager + ojf-parent-communications | 3 agents`.

## Step 2: Execute by tier

**T1 / T2: Single pass.** Invoke the routed skill directly. Skill names may appear with a prefix (for example `anthropic-skills:ojf-session-builder`); use whichever form is listed as available.

**T3: Parallel workers.**
1. Break the task into 2 to 3 independent workstreams. Each must be completable without the others.
2. Start one subagent per workstream in a single message so they run in parallel. Set each agent's model from `models.md`.
3. Each agent prompt must contain: the business block (brand, voice, banned phrases, proof points), the exact skill to use, the deliverable, and the format. Agents start cold; give them everything.
4. Merge the results yourself. Resolve overlaps and contradictions. Do not paste agent output unedited.

**T4: Judgment pool.** Invoke `judgment-pool` with the decision and the options.

**T5: Cross-check.** Run the routed `gw-*` skill(s), then start one independent agent to rebuild the conclusion from the raw data without seeing the first answer. Report agreement or disagreement. State max loss on any trade plan. Never frame output as financial advice.

## Step 3: Verify

Run `verify-output` on the final deliverable before showing it. T1 runs the light check only.

## Step 4: Deliver

- Lead with the deliverable, not the process.
- Tables, checklists, templates. Short sentences. No em dashes. No filler.
- Save to the business output folder if one is set. Never overwrite: if the file exists, copy it to `[name]-backup-YYYY-MM-DD-HHMM.md` first.
- End with one line flagging the single item most likely to need revision. Then stop.

## Anti-slop rules (apply to every tier)

- No invented stats, testimonials, results, or credentials. Use only proof points in the registry.
- No generic advice. Every recommendation ties to this business, this audience, and a measurable outcome.
- Coaching content: fundamentals first, safe progression, every drill tied to an on-field transfer.
- Plans default to a 30 to 45 day horizon with checkpoints and metrics.
- If required context is missing (dates, prices, athlete age), ask for it rather than filling with placeholders, unless the user asked for a template.
