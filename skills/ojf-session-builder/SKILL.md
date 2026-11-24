---
name: "ojf-session-builder"
description: "Builds OJF training sessions and 4-week blocks for Playmaker, Elite, private, semi-private, and position groups with timed blocks, drills, cues, reps, layout, and at-home work."
---

# OJF Session Builder (v1.0)

Every session is fundamentals first, safe in progression, and built to transfer to the field. If a drill cannot name the football movement it improves, it does not go in the plan.

## Step 1: Intake (use defaults, ask only if the program or duration is missing)

| Input | Default if not given |
|---|---|
| Program | Required (Playmaker, Elite, Private, Semi-Private, Position group) |
| Duration | 60 minutes group; 50 minutes private |
| Athletes | 10 for group (the cap); 1 private; 2 semi-private |
| Space | Indoor turf at Fitness Factory, 20 x 40 yards |
| Equipment | Cones, agility poles, mini hurdles, ladder, resistance bands, footballs, bags |
| Season phase | From today's date: Aug to Nov in-season, Dec to Feb off-season build, Mar to May camp prep, Jun to Jul summer prep |
| Focus | Pick from the program's core (below) and say which was picked |
| Athlete notes | Pull from `ojf-athlete-assessment` outputs or Oliver's notes when named athletes are involved |

**Drill source of truth:** `oliver_jordan_football_derived_drill_database.xlsx` (OJF business folder > Business Operations > Coaching Resources > Drills > Databases). When Oliver's computer is connected or the file is attached, pull drill names, cues, and progressions from it. Otherwise use standard drills and label the plan "database not checked."

## Step 2: Structure by Program

**Playmaker (ages 9 to 12), non-contact, five phases:**

| Phase | Share of time | Purpose |
|---|---|---|
| Movement warm-up | 15% | Posture, skips, coordination, dynamic range |
| Speed basics | 20% | Arm action, start position, first three steps |
| Footwork and agility | 25% | Stance, shuffles, stops, change of direction with control |
| Football fundamentals | 25% | Ball security, catching, backpedal, basic routes |
| Confidence finish | 15% | Competition, game, coaching feedback |

**Elite (ages 13 to 18):**

| Phase | Share of time | Purpose |
|---|---|---|
| Movement prep | 15% | Dynamic warm-up, activation, mobility |
| Acceleration and speed mechanics | 25% | Starts, 10 to 20 yard accelerations, posture |
| Multi-directional and deceleration | 25% | Cuts, breaks, plant mechanics, reactive change of direction |
| Football transfer | 25% | Position work: releases, route breaks, backpedal and turn, pursuit angles |
| Compete and feedback | 10% | Timed or head-to-head reps, coaching notes |

**Private (50 min):** assessment-driven. One primary focus and one secondary. More reps per drill, fewer drills.

**Semi-private:** one shared focus for both athletes. Alternate work and rest between the pair.

**Position groups:** use the Elite structure and swap the transfer phase for position work (example: LB/TE/DE = stance and start, shed and redirect footwork, pursuit angles, hip turn and drop).

## Step 3: Coaching Rules

- Teach before you time. New drills start at walk or controlled pace.
- Quality over volume. End a drill when form breaks.
- Full recovery between true speed reps (default: about 1 minute per 10 yards sprinted). Speed work comes early, before fatigue.
- Playmaker: no contact, no maximal resisted sprinting, short work bouts, frequent water breaks, game-based finish.
- In-season: reduce total sprint volume and keep intensity crisp; no new high-stress drills the day before a game.
- Group of 10: run 2 or 3 stations with timed rotations so no athlete stands more than about 60 seconds.
- Progress one variable at a time across weeks (distance, speed, complexity, or reaction).
- Any pain, injury, or medical question goes to a parent and a qualified professional. The plan does not diagnose or treat.

Volume and rest numbers in this skill are coaching defaults Oliver can change, not medical prescriptions.

## Step 4: Output

**Session Card**

```
OJF [Program] Session: [focus] | [duration] | [athletes] | [space] | [season phase]

| Time | Phase | Drill | Setup | Coaching cue | Reps x sets / work:rest | Transfer to the field |
|---|---|---|---|---|---|---|

Stations and rotation: [if group]
Equipment list:
Space layout: [simple text map of the 20 x 40]
Regressions / progressions: [one each for the two hardest drills]
At-home work (AthleteHD Basic): [one or two drills, under 10 minutes, parent-friendly cue]
Coach notes to capture: [what to watch for each athlete]
```

**4-Week Block (on request):** weekly focus table, the progression variable for each week, a deload or test in week 4 tied to `ojf-athlete-assessment` testing, and session cards for week 1.

**Parent-facing version (on request):** route to `ojf-parent-communications` for a plain-language session recap.

Save Oliver's copy to `~/OJF-Cowork/outputs/YYYY-MM-DD-[program]-[focus]-session.md` when his computer is connected; never overwrite without a dated backup.

End with: **Review flag:** the one drill or dose most likely to need adjustment for this group.

## Voice

Coach-led, direct, short cues an athlete can hear mid-rep ("Shin angle, push the ground"). No hype words. No em dashes.

## Related Skills

- `ojf-athlete-assessment`: baselines, testing, individual focus
- `ojf-content-creator` / `ojf-carousel-builder`: turn a drill into content
- `ojf-parent-communications`: session recaps to parents
- `ojf-brand-system`: program definitions and group caps