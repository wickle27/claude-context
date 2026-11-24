# oj-mode

One front door for every business task. Routes the request to the right skill, runs it at the right model tier, fans out agents on hard decisions, and verifies the output before delivery.

## Install

**Claude Code**

```
/plugin marketplace add wickle27/oj-mode
/plugin install oj-mode@oj-systems
```

**Cowork / claude.ai:** add the repo as a plugin source, then enable `oj-mode`.

Then run once:

```
/setup-oj-mode
```

## Use

| Command | What happens |
|---|---|
| `/oj-mode [task]` | Classifies, routes, runs, verifies |
| `/oj-mode T4 [decision]` | Forces a judgment pool |
| `/oj-mode new business: [idea]` | Screen, define, register, starter skills |

## Structure

| Path | Purpose |
|---|---|
| `skills/oj-mode/` | Front door and router |
| `skills/setup-oj-mode/` | One-time config, budget posture |
| `skills/verify-output/` | Quality gate on every deliverable |
| `skills/judgment-pool/` | 2 to 3 independent opinions on decisions |
| `skills/new-business/` | Idea to registered business |
| `config/models.md` | Tier to model, effort, and fan-out |
| `config/businesses.md` | Business registry: brand, rules, skill routes |

Local overrides live in `~/.oj-mode/` and win over the repo defaults. Push repo updates and every install picks them up.

## Adding a skill

1. Create `skills/<name>/SKILL.md` with `name` and `description` frontmatter.
2. Add a row to the right business table in `config/businesses.md`.
3. Bump `version` in `.claude-plugin/plugin.json` and push.
