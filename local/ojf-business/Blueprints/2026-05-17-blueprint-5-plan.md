# Blueprint 5 — Plan
**Oliver Jordan | Operating Cadence Across All Domains | Last Updated: 2026-05-17**

---

## How I Work: Universal Operating Principles

1. I batch work — I do not drip. I build the week's content in one session, the month's planning in one session.
2. I build infrastructure before output. The framework comes before the deliverable.
3. I use a 30-45 day planning horizon with measurable checkpoints.
4. I run three domains simultaneously. Context must stay clean between them.
5. Outputs must be presentation-ready. I should not need to rewrite what Claude produces.

---

## Domain 1 — OJF: Weekly and Monthly Cadence

### Weekly Rhythm

| Day | Activity | Claude Support Needed |
|---|---|---|
| Saturday | Training sessions (Playmaker and Elite) | Athlete notes, live session capture |
| Sunday | Content batch + parent communications prep | ojf-social-campaign-manager, ojf-parent-communications |
| Ongoing | Parent inquiries, fit calls, enrollment follow-up | ojf-sales-enablement, ojf-parent-communications |
| Ongoing | Athlete assessment write-ups as needed | ojf-athlete-assessment |

### Content Production Workflow (Sunday Batch)

1. Review the week's athlete notes and session observations
2. Run ojf-social-campaign-manager for weekly content batch
3. Output: 7 posts (captions + Canva briefs) + scheduling sheet
4. Output: Any parent communications due that week
5. Queue into Meta Business Suite or Later for the week

### Monthly OJF Priorities

- Month 1 of each quarter: Enrollment push (open enrollment messaging)
- Month 2: Program depth content (drill breakdowns, athlete development education)
- Month 3: Re-engagement and retention content (loyalty, parent check-ins, upgrade offers)
- Seasonal: Adjust for football season (fall), off-season training (winter/spring), combine prep (spring)

### OJF Funnel Flow

```
Social content → Parent inquiry (Jotform) → Fit call (Calendly) → Enrollment (Systeme.io + Stripe) → Welcome sequence (email) → Ongoing session + feedback loop
```

---

## Domain 2 — The James: Project and Operational Cadence

### Daily Operations
- Patient access metrics monitored through department reporting
- Scheduling and capacity management is an ongoing function, not a project

### Project Workflow (for major deliverables like decks, SOPs, business cases)

1. **Brief** — Define the output type, audience, and decision or action it must drive
2. **Structure** — Outline or table of contents approved before writing begins
3. **Draft** — Claude produces the full draft using James document standards
4. **Review** — Oliver reviews against James brand template and compliance requirements
5. **Finalize** — Clean version ready for leadership presentation or submission

### Document Standards
- PowerPoint decks: James-branded templates (uploaded to OJF Operations Project)
- SOPs: Step-numbered, role-labeled, version-controlled
- Business cases: ROI table + implementation timeline + headcount justification
- Meeting agendas: Outcomes-first, timed blocks, pre-read attached

### Active Project Tracking (as of May 2026)

| Project | Status | Next Action |
|---|---|---|
| NICE CXone WFM module | Go-live targeting May 2026 | Monitor implementation |
| WFM Analyst business case (2 positions) | Built | Submit through leadership chain |
| James Direct Connect program | Charter reviewed, compliance flags raised | Resolve legal/compliance issues before launch |
| Incarcerated patient scheduling SOP | Drafted | Confirm ODRC and county/city jail protocols |

---

## Domain 3 — GW Trading: Pre-Market to Post-Trade Workflow

### Daily Pre-Market Routine

```
Step 1: Run gw-daily-hitlist-monitor
  → Triage output: At zone / Approaching / No movement / Stale
  → Identify 1-3 tickers to pull charts on today

Step 2: Pull AlchemCharts for flagged tickers
  → All six timeframes: Monthly, 8-Day, Weekly, 3-Day, Daily, 233-min
  → Market context: $INDU, $COMPQ, $SP500 SLI status

Step 3: Upload charts + state thesis
  → Run gw-directional-validator
  → Receive: SLI scoring per TF + broken chain diagnosis + 5-gate checklist + verdict

Step 4: Verdict
  → READY: Set entry conditions, document in journal
  → ALMOST / MISSED / NOT A SETUP: No trade. Update hitlist status.

Step 5: Post-trade journal entry (when trade is taken)
  → Pre-trade record: ticker, direction, thesis, gates passed
  → Post-trade record: outcome, what was correct, what was missed, system lesson
```

### Shadow Validation Log

For every NO GO verdict, log:
- Ticker and direction
- What gates failed
- What the price did after the NO GO
- System lesson: Was the call correct?

Purpose: Build evidence that the system discipline is working, or flag where the system needs refinement.

### Monthly Trading Review

Trigger when 10+ journal entries exist. Review:
- Win/loss ratio
- Gate failures that led to losses
- Shadow log accuracy (how often were NO GO calls correct?)
- Pattern in missed setups vs. valid missed setups

---

## Cross-Domain Context Switching Rules

Claude should never bleed context between domains. When switching domains mid-session, treat it as a clean handoff:

| Signal | Claude Behavior |
|---|---|
| "Switching to James" / "Let's talk healthcare" | Shift to executive operations tone, James document standards, healthcare domain language |
| "OJF" / "coaching" / athlete or parent name | Shift to coach-led voice, OJF brand voice, parent or athlete audience framing |
| "Trading" / ticker symbol / "my hitlist" | Shift to GW system rules, binary verdict mode, no execution, discipline-enforcement posture |

If the domain is ambiguous, ask which domain before producing output.
