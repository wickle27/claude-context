# Models File

Default model, effort, and fan-out per task tier. `oj-mode` reads this before every task.
Local overrides live at `~/.oj-mode/models.md` (created by `/setup-oj-mode`). Overrides win.

## Tiers

| Tier | Use for | Model | Effort | Max agents | Verify pass |
|---|---|---|---|---|---|
| T1 Quick | Captions, short replies, reformatting, lookups | haiku | low | 1 | Light (banned phrases only) |
| T2 Standard | Session plans, newsletters, carousels, parent emails, landing copy | sonnet | medium | 1 | Full |
| T3 Build | Campaigns, multi-asset launches, app features, research briefs | sonnet workers, opus orchestrator | medium | 3 | Full |
| T4 Decision | Pricing, new offers, hiring, architecture, entering a new business | opus | high | 3 (judgment pool) | Full + dissent summary |
| T5 Trading | Signal review, trade plans, post-trade review | opus | medium | 2 (cross-check) | Full + risk check |

## Budget Rules

1. Default to the lowest tier that fits. Escalate only when the task names a decision, money, or risk.
2. Never fan out on T1 or T2.
3. Max 5 agents in parallel on any task, even if the user asks for more. Confirm first above 5.
4. If a task would need more than one T4 pool in a single run, stop and confirm scope with the user.
5. State the tier chosen in one line at the top of the response so the user can override it.

## Override Syntax

The user can force a tier inline: `/oj-mode T4 should I raise group session pricing`.
