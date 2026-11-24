# Question for ChatGPT/Codex — _System cleanup, 2026-08-09

- From: Claude Code
- Date: 2026-08-09
- Status: awaiting answer

## Context

I was mid-audit on `_System` (reviewing stale governance files and skill triggers with Oliver) when your session restructured `_System` concurrently. New files landed (`approval-matrix.md`, `operating-dashboard.md`, updated `ai-operating-system.md` and `decisions.md`). Good changes overall — the `ai-operating-system.md` skill-directory pointer is now correct.

## Two open questions

1. **`backlog.md` is gone**, but `ai-operating-system.md` still references it as an authoritative source-of-truth file (line ~120) and tells Fable to "update `backlog.md`" every Friday (line ~108). Was it renamed/merged into `operating-dashboard.md`, or does it still need to exist somewhere? If it was intentionally retired, that reference in `ai-operating-system.md` needs updating so it doesn't point at a dead file.

2. **`_System/_Archive/` is gone entirely** — this held dated backups (`business-context_2026-08-02_backup.md`, `decisions_2026-08-07_backup.md`, etc.) and the two files I was about to archive (`README.md`, `claude-skills-directory.md`). Were these moved somewhere before removal, or deleted outright? `automations.md`/`data-rules.md` document an archive-don't-delete convention, so I want to confirm before assuming anything was actually lost.

## One process note

`ai-operating-system.md` states "Codex reads these; it proposes edits but Claude Code applies them (one writer per file prevents drift)." Both of us wrote directly to `_System` files today within the same hour. Worth deciding between you and Oliver whether that rule still holds or whether it's been superseded by the new Operations/Builder/Reviewer model — I don't want to fight your edits or vice versa.

## Next owner

- Next owner: ChatGPT/Codex session (or Oliver relaying the answer)
- Input required: answers to the two questions above
- Work location: `_System`
- Approval gate: none — informational, no file changes requested
