> **Scope: OJF leg only.** Binding rules for athlete, parent, and minor data. This file is authoritative and always applies to OJF work.
> Entity-wide rules live in `_System/`. Where they conflict, the stricter rule applies.

# OJF Data Rules

Rules for handling athlete, parent, and minor information. These bind every AI tool and every automation. Oliver approves any change to this file.

---

## Minors

- Almost every OJF athlete is a minor. Treat all athlete data as minor data by default.
- **Never publish** a minor's name, face, image, or video without (a) consent on file AND (b) Oliver's approval for that specific post.
- Consent source of truth: **JotForm onboarding submissions** (in Drive, "Oliver Jordan Football Athlete Onboarding & Waivers"). The form includes image/photo/video social-media consent. Do not build or maintain a separate consent list.
- Consent to social media use ≠ consent to everything. Ads, testimonials with full names, or third-party sites need a fresh check with Oliver.

## Parent communication

- Emails/SMS to parents: drafted by AI, **sent only after Oliver approves** (see `automations.md` for the promotion path to auto-send).
- Use the parent's and athlete's correct names and current program — verify against source data, never guess.
- Pricing in any parent-facing message must match `decisions.md` (2026-07-11 table).

## Publishing

- Local event facts (dates, locations, other programs) must be verified before going in a newsletter or post — no AI-generated "facts."
- No performance guarantees ("get recruited," "guaranteed faster") — see `brand-voice.md` red flags.

## Data storage

- Athlete records stay in the `/Athletes` folder and Drive — not in AI chat histories, not in third-party tools without Oliver's sign-off.
- Codex and Claude Code both read from this workspace; neither maintains its own separate athlete database.
- **Scoped exception (approved by Oliver via chat, 2026-08-16):** the Athlete Hub app (`Athlete-Hub/`, see `_System/projects.md`) stores athlete names, program track, workout assignments, and attendance in a dedicated Supabase (Postgres) database — the first athlete data to live outside Drive. This is narrow to that app only; it does not authorize any other tool to hold athlete data. Access is restricted by Row-Level Security so each parent/guardian login can only ever see their own linked athlete(s); the coach account sees all. No athlete photos/video/social content lives there — that consent boundary (JotForm onboarding) is unrelated and unchanged. See `Athlete-Hub/supabase/migrations/0002_rls_policies.sql` for the enforcement mechanism.
