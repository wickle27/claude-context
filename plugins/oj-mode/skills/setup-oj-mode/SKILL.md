---
name: setup-oj-mode
description: One-time setup for oj-mode. Use when the user types /setup-oj-mode, installs oj-mode for the first time, or wants to reset or edit their model tiers, budget, or business registry. Creates local config overrides in ~/.oj-mode/ and checks which routed skills are available.
---

# Setup OJ Mode

## Steps

1. **Create the local config folder.** `~/.oj-mode/`. If it already has files, back each one up as `[name]-backup-YYYY-MM-DD.md` before changing anything.

2. **Copy defaults.** Copy `config/models.md` and `config/businesses.md` from the plugin root into `~/.oj-mode/` if they are not already there.

3. **Check skill availability.** For every skill named in `businesses.md`, check whether it is in the available skills list (with or without a prefix such as `anthropic-skills:`). Report as a table:

   | Business | Skill | Status |
   |---|---|---|
   | ojf | ojf-session-builder | Available |
   | trading | gw-signal-grader | Missing |

4. **Set the budget posture.** Ask once:

   | Option | Effect |
   |---|---|
   | Lean (recommended to start) | T3 drops to 2 agents, T4 pool drops to 2 seats, T2 uses haiku where quality holds |
   | Standard | Defaults as shipped |
   | Max rigor | T3 workers use opus, T4 adds a third seat at high effort |

   Write the choice into `~/.oj-mode/models.md` under a `## Posture` heading and adjust the tier table.

5. **Confirm output folders exist.** Create `~/OJF-Cowork/outputs/` and `~/OJF-Cowork/outputs/image-briefs/` if missing.

6. **Finish** with a one-screen summary: posture, skills available vs missing, and three example commands:
   - `/oj-mode build a 4-week speed clinic for 12U athletes`
   - `/oj-mode T4 should I add a monthly membership tier`
   - `/oj-mode new business: [idea]`
