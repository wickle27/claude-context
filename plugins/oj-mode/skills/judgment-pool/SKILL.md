---
name: judgment-pool
description: Gets independent opinions from 2 to 3 agents on a high-stakes business decision, then synthesizes a recommendation with dissent. Use for oj-mode T4 tasks such as pricing changes, new offers, hiring, tech stack or architecture choices, partnerships, or whether to start a new business. Also use when the user asks for a second opinion, a red team, or multiple perspectives on a decision.
---

# Judgment Pool

## Step 1: Frame the decision

Write a decision brief (max 200 words):
- The decision in one sentence
- Options (2 to 4), including "do nothing"
- Constraints: budget, time, capacity, brand rules
- Success metric and 30 to 45 day checkpoint
- Known facts vs assumptions, labeled

If facts critical to the decision are missing, ask the user before starting the pool.

## Step 2: Run the pool

Start the seats in one message so they run in parallel. Each seat gets the same brief and a different lens. Seats never see each other's output.

| Seat | Lens | Model |
|---|---|---|
| 1 Operator | Execution cost, capacity, cash, what breaks first | opus, high |
| 2 Customer | Parent and athlete view: value, trust, objections, churn risk | sonnet, medium |
| 3 Red team | Strongest case against the leading option. What would make this fail. | opus, high |

Lean posture: drop seat 2 and fold the customer lens into seat 1.

Each seat returns:
1. Recommended option
2. Top 3 reasons
3. Biggest risk and its mitigation
4. Confidence: low, medium, or high

## Step 3: Synthesize

| Option | Seat 1 | Seat 2 | Seat 3 |
|---|---|---|---|

Then:
- **Recommendation:** one option, with the logic in 3 bullets
- **Dissent:** the strongest disagreeing argument, stated fairly
- **Kill criteria:** the metric and threshold at the checkpoint that would reverse the decision
- **Next 3 actions** with owners and dates
