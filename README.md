# claude-context

Shared knowledge base for Oliver Jordan's AI stack. Claude builds and maintains it. Grok (and ChatGPT) read it, review it, and propose work against it.

## Purpose
- One source of truth for every workstream, skill, and output
- Any AI agent can pick up a project with full context
- Cross-model review: Claude builds, Grok and ChatGPT check

## Structure

| Folder | What it holds |
|---|---|
| `GROK-INSTRUCTIONS.md` | Operating rules for Grok. Read first. |
| `context/profile.md` | Who Oliver is |
| `context/operating-preferences.md` | Output, voice, and format rules for every agent |
| `context/workstreams/` | One file per active project or venture |
| `skills/` | Claude skill library (SKILL.md + supporting files) |
| `plugins/oj-mode/` | oj-mode router plugin and its skills |
| `local/gw-trading/` | GW Trading Folder markdown. **Start with `00-GW-INDEX.md`.** |
| `local/ojf-business/` | OJF business folder: system files, decisions, plans, outputs, AI collaboration |
| `local/my-agent/` | Fullstack agent setup docs |

## Workstreams

| File | Area |
|---|---|
| `ojf.md` | Oliver Jordan Football Performance / Excelerate Sports LLC |
| `gw-trading.md` | GW options trading system and Stock Direction Card |
| `james-operations.md` | Patient access operations, The James |
| `arena-football-sponsorship.md` | Texas arena team sponsorship sales |
| `arena-team-startup-consulting.md` | Indoor team startup consulting |
| `event-venue.md` | Event venue business |
| `emory-henry-board.md` | Board of Trustees work |
| `board-seat-search.md` | Outside board seat pursuit |
| `leadership-content-brand.md` | Leadership content system |
| `business-idea-screener.md` | Idea screening skill |
| `business-acquisition-search.md` | Ohio acquisition search |
| `coastal-key.md` | Coastal Key Acquisitions automation |
| `claude-skill-stack.md` | Skill library audits |
| `tools-and-stack.md` | Platforms and tools |
| `tax-planning.md` | Excelerate Sports tax items |

## Workflow
1. Claude updates `main` after work sessions.
2. Grok works on a branch named `grok/<topic>` and opens a pull request.
3. Oliver reviews and merges. Nothing lands on `main` without his approval.

## Privacy
API keys live only on Oliver's PC (Windows environment variables or a local `.env`). `.env.example` lists the variable names with no values. `.gitignore` blocks `.env`, `*.key`, and `token.json`.

Private repo. Family details, minor athlete names, backups, archives, scripts, and data files are excluded. Do not add patient data, account numbers, API keys, or passwords.

Last sync: 2026-11-24
