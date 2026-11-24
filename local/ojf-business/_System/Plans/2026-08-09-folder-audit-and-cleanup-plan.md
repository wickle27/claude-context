# OJF Business Folder — Audit and Cleanup Plan
Date: 2026-08-09
Scope: `C:\Users\olive\OJF business folder`

## 1. Bottom line

This folder is further along than "messy." You already have most of the single-source-of-truth infrastructure the AI ecosystem plan calls for: `_System` (business context, brand voice, decisions, SOPs, prompts), `_AI-Collaboration` (Inbox → Briefs → Active Projects → Reviews → Handoffs → Archive), and `Skills/Skill-Sources` (source files behind your installed `ojf-*` Claude skills). Tonight's cleanup is about removing what doesn't belong, merging what's duplicated, and closing two real gaps — not a rebuild.

Total size: 3.7 GB across 5,094 files. 1.6 GB / 4,719 files of that is a single folder that isn't OJF content at all (see below).

## 2. The one big problem: `hyperframes/`

`hyperframes/` is HeyGen's open-source video-rendering coding framework — a full GitHub repo (package.json, docs, CI scripts, 300+ release notes, its own `.claude` and `.agents` folders). It has nothing to do with football training. It's 1.6 GB and 4,719 of your ~5,100 files.

**Recommendation:** move it out of the OJF business folder entirely. If you're using it for video generation, it belongs in a dev/tools folder, not the business source-of-truth. This alone removes 93% of the file clutter.

## 3. Duplicates and overlaps found

| Item | Issue | Recommendation |
|---|---|---|
| `Outputs/` (top level) and `Business Operations/Outputs/` | Two separate "Outputs" folders, both using your dated-file convention | Merge into one `Outputs/` at the top level |
| `ojf_drill_db_updated.xlsx` and `oliver_jordan_football_derived_drill_database.xlsx` | Both in `Coaching Resources/Drills/Databases/` — names suggest one is derived from the other | Need your call on which is canonical (see questions below) |
| `AGENTS.md` (root) and `_System/agents.md` | Different content (Codex instructions vs. Claude skill directory) but near-identical filenames on a case-insensitive Windows filesystem | Rename one for clarity — recommend `_System/agents.md` → `_System/claude-skills-directory.md` |
| Backup files scattered inline: `business-context_2026-08-02_backup.md`, `business-context_2026-08-07_backup.md`, `decisions_2026-08-02_backup.md`, `decisions_2026-08-07_backup.md`, `automations_2026-08-02_backup.md`, `2026-05-17-blueprint-1-person_backup_2026-08-07.md`, `2026-08-06-9-month-gameplan..._backup...md`, `2026-08-07-oliver-action-checklist_backup...md` | Your dated-backup rule is working correctly, but backups sit next to live files and clutter the main view | Move backups into an `_Archive` subfolder per source location, keep only current versions visible |
| `Lead Magnets/` contains paid content | "12 month programs.docx," "Free Membership program.docx" sit next to real free lead magnets like "10 Tips to Increase Speed" | Needs a sort pass: free/gated → Lead Magnets, paid → Digital Products |
| `Business Operations/Social Media/Raw Video/coach oilver.mp4` | 1.9 GB, single file, filename typo ("oilver") | Confirm what this is (raw footage bank?) before deciding where it lives long-term |

## 4. Gaps versus your target structure

Your plan calls for a `Brand` folder and a `Testimonials` folder. Neither exists anywhere in the current tree.

| Target category | Current state |
|---|---|
| Brand (mission, philosophy, voice guide, logo, photos) | Partial — `brand-voice.md` exists in `_System`. No mission statement file, no logo/photo folder found. |
| Testimonials | **Not found anywhere in the folder.** If you have these, they're not in this business folder yet. |

These are real gaps, not filing problems. I can't manufacture testimonials or a mission statement — that's content only you can supply or approve.

## 5. Existing structure mapped to your target categories

| Your target category | What already exists |
|---|---|
| Brand | `_System/brand-voice.md` only — thin |
| Programs | `Business Operations/Coaching Resources/Programs`, `Business Operations/Digital Products/Programs (Paid)`, `Player Development Modules` |
| Testimonials | Nothing found |
| Drills | `Business Operations/Coaching Resources/Drills` (databases, PDFs, one PPTX) |
| Videos | `Business Operations/Social Media/Raw Video`, `Training Videos`, `Website Training Videos` |
| Parent resources | `Communications/Parent Communications`, `Communications/Templates` |
| Recruiting resources | Scattered: `Lead Magnets/Recruiting Playbook`, `Digital Products/Sales Copy/Recruiting`, `Coaching Resources/Reference/Recruiting`, `Outputs/2026-05-29-recruiting-camp-funnel` |
| Digital products | `Business Operations/Digital Products` (needs the Lead Magnets sort pass above) |
| Athlete ops / evaluations | `Athletes/Onboarding & Waivers` — 21 folders, each named with a long numeric form-submission ID, containing one waiver PDF each. Functional, not human-searchable by athlete name. Contains minor data — handling stays subject to `_System/data-rules.md`. |
| AI system / Operations | `_System`, `_AI-Collaboration`, `Skills/Skill-Sources`, root `AGENTS.md` — already built, well organized |

## 6. Proposed consolidated structure

```
OJF Business Folder
│
├── Brand                          [gap — needs your content]
├── Programs
│   ├── Coaching Resources (drills, workouts, reference)
│   ├── Digital Products (paid)
│   └── Player Development Modules
├── Testimonials                   [gap — needs your content]
├── Athletes
│   └── Onboarding & Waivers
├── Video Library
│   ├── Raw
│   ├── Training Drills
│   └── Website Training
├── Communications
│   ├── Parent
│   ├── Athlete
│   └── Templates
├── Marketing
│   ├── Lead Magnets (free only)
│   ├── Recruiting Resources (consolidated)
│   ├── Sales Copy
│   └── Pricing & Offers
├── Outputs                        (single merged folder, dated-file convention)
├── Blueprints                     (strategy docs, unchanged)
├── _AI-Collaboration              (unchanged — already working)
├── Skills                         (unchanged — already working)
└── _System                        (unchanged — already working; add _Archive subfolder for backups)
```

Everything in `Business Operations` gets redistributed into the categories above rather than staying under one catch-all folder — that catch-all is most of why it currently feels sprawling.

## 7. Execution log — 2026-08-09

Executed same session, all approved items.

| Action | Status |
|---|---|
| `hyperframes/` renamed to `_REMOVE-hyperframes-not-OJF-content/` | Done — needs manual drag-out. Claude's file access is scoped to this folder only and can't write outside it. Move or delete it via File Explorer. |
| `Outputs/` merged (top-level + `Business Operations/Outputs/`) | Done, no filename collisions |
| `oliver_jordan_football_derived_drill_database.xlsx` archived, `ojf_drill_db_updated.xlsx` kept canonical | Done → `_System/_Archive/` |
| Dated backups moved to `_Archive` subfolders | Done → `_System/_Archive/`, `Blueprints/_Archive/`, `_System/Plans/_Archive/` |
| `_System/agents.md` renamed to `_System/claude-skills-directory.md` | Done — avoids case-collision risk with root `AGENTS.md` |
| `Programs/` built (Coaching Resources, Digital Products, Player Development Modules) | Done |
| `Video Library/` built (Raw, Training Videos, Website Training Videos) | Done |
| `Marketing/` built (Lead Magnets, Pricing & Offers, Sales Copy, Website & Systeme.io) | Done |
| `12 month programs.docx` moved out of Lead Magnets | Done → `Marketing/Pricing & Offers/12-month-programs-price-list.docx` — it's a price list ($7–$49 per item), not a giveaway |
| `Communications` subfolders renamed to `Athlete` / `Parent` | Done |

**Left in place, not auto-sorted** (needs your call, not a filing decision):

| Item | Why flagged |
|---|---|
| `Marketing/Lead Magnets/Football Recruiting offer.docx` | PLR-style transcript with reproduction disclaimer, no free/paid marker in the text |
| `Marketing/Lead Magnets/Recruiting Playbook/` | Branded like a paid product ("Recruiting Secrets," "Recruiting-Blitz Guide") — may not belong in free Lead Magnets |
| `Marketing/Lead Magnets/5 star football/5 star football ebook.docx` | Full ebook with a supporting image library — could be a paid asset, not a giveaway |
| `Marketing/Lead Magnets/Baseball shutdown-Grid-2.pdf`, `Baseball-Shutdown-Report.pdf`, `EGT+Ultimate+Basketball+Workout.pdf` | Not football-specific — confirm these are still relevant to OJF before keeping |
| `Business Operations/` (empty shell, 3 empty subfolders) | Filesystem blocked the delete (permission error on this mount) — safe to delete manually in File Explorer |
| `Athletes/Onboarding & Waivers/` numbered subfolders | Left untouched — renaming to athlete names touches minor data, stays subject to `_System/data-rules.md`, your call not mine |
| `Brand/` and `Testimonials/` folders | Not created — no source content exists yet anywhere in this folder. Real gaps, not filing gaps. |
| `_System/_Archive/`, `Blueprints/_Archive/`, `_System/Plans/_Archive/` (9 backup files) | **Deleted 2026-08-09 per Oliver** — rebuild through conversation if ever needed |
| `OJF_Sprint_Log.md`, `OJF_Sprint_W01_2026-05.md` | **Deleted 2026-08-09 per Oliver** — abandoned weekly tracker, only Week 1 ever filled in |
| 3 `.bak` files in `ChatGPT-Port/skills-to-upload/`, `_System/__pycache__/` | **Deleted 2026-08-09** — byte-identical duplicates and Python bytecode cache, zero-risk either way |

## 8. System-layer audit — 2026-08-09

Same keep / stale / your-call exercise applied to `_System`, `_AI-Collaboration`, `Skills`, `Blueprints`, `Communications/Templates` (workflow and infrastructure files only — content library out of scope per Oliver).

### Keep — load-bearing, current, no action

| File | Why |
|---|---|
| `_System/decisions.md` | The authoritative log. Explicitly overrides every other file. Current through 2026-08-07. |
| `_System/business-context.md` | Current (Aug 7), referenced by `ai-operating-system.md` as Claude-maintained source of truth. |
| `_System/automations.md`, `_System/projects.md` | Referenced directly by root `AGENTS.md` as required reading. |
| `_System/data-rules.md` | Referenced by `AGENTS.md` and `ai-operating-system.md`. Minor-data governance. |
| `_System/ai-operating-system.md` | Current (Jul 11), describes actual model/tool routing in use. One stale cross-reference fixed (see below). |
| `Skills/Skill-Sources/OJF_Skills_INDEX.md` + `OJF_Skills_CHANGELOG.md` | The real, current skill inventory — 12+ skills with versions and status, last updated Jul 6. |
| `_System/ChatGPT-Port/` (Instructions, Context Pack, 12 skills-to-upload files) | Built Aug 6 — this is the ChatGPT-side single source of truth you asked about tonight. Current and complete. |
| `_AI-Collaboration/` (Inbox, Briefs, Active Projects, Reviews, Handoffs, Archive, Templates) | Working as designed. Thin (2 briefs, both match `projects.md`) but not stale — just early-stage. |
| `_System/Design/` (print CSS, md-to-PDF script) | Active tooling. |
| `_System/drill_of_the_week.py` | Active tooling — matches the `drill-of-week` outputs already in `Outputs/`. |
| `Blueprints/2` through `5` (People, Provision, Promise, Plan) | No contradictions found against current decisions. |
| `Communications/Templates/*` | Generic reusable templates, not time-sensitive. |
| `_System/Plans/*` | Dated, append-only planning log — same pattern as `Outputs/`, low risk by design. |

### Fixed already (direct fallout of tonight's earlier decisions)

| File | Fix |
|---|---|
| `OJF_Claude_System_Reference.md` | Pointed to the drill database you had me archive as non-canonical. Corrected to reference `ojf_drill_db_updated.xlsx`. |
| `ai-operating-system.md` | Pointed to `agents.md`, which I renamed earlier tonight. Corrected to point to `Skills/Skill-Sources/OJF_Skills_INDEX.md` — the more accurate skill directory (see below). |

### Stale — recommend retiring or rewriting (need your go-ahead)

| File | Issue |
|---|---|
| `_System/README.md` | Describes a `/docs`, `/prompts`, `/templates`, `/scripts`, `/outputs`, `/assets`, `/notes` folder structure that no longer exists anywhere in this folder. Actively misleading if an agent reads it for orientation. |
| `_System/workflow-notes.md` | Says pricing reconciliation is "Not started." `decisions.md` shows it resolved 2026-07-11 and refined again 2026-08-07. Risk: could cause an agent to re-litigate settled pricing. Never updated since Apr 29. |
| `_System/claude-skills-directory.md` (formerly `agents.md`) | Lists only 5 of your 12+ current skills, dated Apr 29. `Skills/Skill-Sources/OJF_Skills_INDEX.md` (Jul 6) is the accurate, current version of the same thing — two competing skill directories, one wrong. Recommend deleting this one and relying on the Index. |
| `_System/backlog.md` | Internally contradictory — "Known Issues" still lists the pricing conflict as unresolved while the "Decisions Waiting" table in the same file shows it resolved 2026-07-11. "Completed" section describes the same defunct `/docs`, `/scripts`, `/assets` structure as README. The live Priority 1–4 task lists may still be useful — needs a cleanup pass, not full deletion. |
| `Skills/Skill-Sources/ojf-parent-communications-SKILL.md` (Apr 26) | Pre-dates the v2.1 update (Jul 6, per Changelog). Likely superseded by `ChatGPT-Port/skills-to-upload/SKILL-ojf-parent-communications.md` (Aug 6). |
| `Skills/Skill-Sources/Carousel Builder CSKILL.md` (May 31) | Likely superseded by `ChatGPT-Port/skills-to-upload/SKILL-ojf-carousel-builder.md` (Aug 6). |

### Resolved 2026-08-09 — all per Oliver

| Item | Action |
|---|---|
| `_System/README.md`, `workflow-notes.md`, `claude-skills-directory.md`, `backlog.md` | Deleted |
| `Skills/Skill-Sources/ojf-parent-communications-SKILL.md`, `Carousel Builder CSKILL.md` | Deleted |
| `_System/SOPs/` (both lead-automation files) | Deleted, empty folder removed |
| `_System/ideas.md` | Deleted |
| Cross-domain drift in `Skills/Skill-Sources/OJF_Skills_INDEX.md` | Fixed — removed the 3 Trading-domain skill rows (gw-directional-validator, gw-movement-forecaster, gw-daily-hitlist-monitor) and their scope-map entries. Trading skills live in their own domain now, not inside the OJF index. |

`_System` root is now 10 files: `OJF-Project-Instructions-v2-2026-08-06.md`, `OJF_Claude_System_Reference.md`, `OJF_Prompt_Library.docx`, `ai-operating-system.md`, `automations.md`, `brand-voice.md`, `business-context.md`, `data-rules.md`, `decisions.md`, `drill_of_the_week.py` — plus `ChatGPT-Port/`, `Design/`, `Plans/`, `Prompts/`. Every file left is either load-bearing or your explicit call.
