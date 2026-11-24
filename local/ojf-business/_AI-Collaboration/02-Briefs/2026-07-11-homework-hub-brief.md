# OJF Project Brief — Homework Hub

Status: APPROVED by Oliver 2026-07-11. Drafted 2026-07-11 by Claude (Fable). Builder: Codex.

## Business problem
Athletes get homework verbally at sessions and parents can't remember or supervise it. There's no single place showing the at-home movements, how to do them correctly, and how they progress. Homework compliance is invisible.

## Customer (who uses or pays)
Current OJF athletes and their parents. Free, client-only — this is a retention and funnel asset, NOT a paid product (per decisions.md 2026-07-11: the paid flagship is the OJF Complete Football Speed System; the Hub must not give away its programming).

## Desired result
A parent can open one link on their phone, find their athlete's assigned movement(s), and see how to do it correctly — in under 30 seconds.

## Revenue or time-saving opportunity
- Retention: homework between sessions = visible progress = renewals.
- Funnel: the Hub demonstrates OJF's structured approach; footer CTA points to the paid Speed System and booking.
- Time: Oliver stops re-explaining the same movements; feedback emails can link a movement instead of describing it.

## User experience (customer's view)
Mobile-first single page: a short list of at-home movements grouped by category (e.g., wall drives, starts, footwork), each with a name, 2–3 coaching cues, reps/sets, and a short demo video or image. Clean, fast, OJF-branded. No login.

## Owner workflow (what Oliver does)
- One-time: approve the movement list and record/select short demo clips.
- Ongoing: tell Claude Code "add movement X" → content updated → Codex redeploys (or content lives in a simple data file Codex makes editable).

## Inputs
- Existing movement content: `Player Development Modules\` PDFs (athlete/QB/TE modules) — audit for reusable free-tier movements
- Speed System draft v2 — reference for which drills are PAID and therefore EXCLUDED
- Demo videos: Oliver to provide (phone clips are fine); `coach oilver.mp4` exists in workspace as a sample asset
- Brand rules: `_System\brand-voice.md`, colors/typography per ojf-brand-system skill

## Outputs
A static site deployed to Netlify (extend or sit alongside ojf-recruiting-toolkit.netlify.app or a new site — Codex proposes, Oliver decides). Content stored in a simple editable format (e.g., one markdown/JSON file) so non-technical updates are possible.

## Required integrations
Netlify (deploy). No forms, no database, no login in MVP.

## Human approval points
- Oliver approves the movement list and all copy before deploy (brand + safety).
- Oliver approves the URL/site decision.
- No athlete names, faces, or identifying info on the page — it is generic by design (no consent surface).

## Privacy requirements
None if built as specified: no athlete data, no minors' images unless Oliver later adds demo clips of athletes (which would then require consent check per `_System\data-rules.md`). Coach-only demo videos avoid this entirely — recommended for MVP.

## Minimum viable version
One static page, 6–10 movements with cues and reps, coach demo clips or placeholder images, OJF branding, one CTA (book a session). Editable content file. Deployed and linkable from feedback emails.

## Future enhancements (explicitly deferred)
Per-athlete homework pages, progress tracking/check-offs, video hosting strategy, integration with session records, Speed System upsell sequences, search/filtering.

## Success measurement
- Live URL linkable from voice-feedback emails within one build cycle
- Oliver can get a movement updated without touching code
- Parents actually open it (add simple analytics if trivial; otherwise ask parents directly for 2 weeks)

## Assigned builder: Codex
## Required capabilities (files, connectors, deployment, approvals)
Read access to this workspace (`Player Development Modules\`, `_System\`), Netlify deploy access. **Codex must verify Netlify access in its own active session before building — access verified in a Claude Code session does not carry over.**
## Builder verification (how the builder proves the result works)
Live URL loads on mobile, all movements render, links/CTA work, no paid Speed System content present, no athlete-identifying content present. Report per AGENTS.md handoff standard.
## Non-owner rule
Claude Code may review and recommend; it does not edit Codex's implementation files for this project.
