# GW Dashboard Publish: add exit fields (2026-10-28)

Approved by Oliver 2026-10-28 ("Yes, go live"). The task runs in Cowork, so the change is pasted there. It adds to the 2026-10-23 prompt and replaces nothing in it.

## Why

gw_outcome_tracker.py now grades each signal on Oliver's exits (live from the 6:10 PM feed on 2026-10-28; backup in `_backups/2026-10-28-outcome-exits/`). The publish task builds outcome rows from an explicit field list, so the new fields are dropped until the task carries them. The Review tab on GW SLI Watch reads them and shows "Not graded yet" until then.

## Message to paste into Cowork

Update my scheduled task "GW Dashboard Publish". In the outcomes step (step 4), add these fields to every outcomes.json row, copied from the matching entry in `signals` exactly as they are, and left out when the signal does not have them: x4_onset, x4_session, x4_date, x4_ret, x7_session, x7_ret, day5. Change nothing else in the task. Then reply with the updated step 4 so I can check it.

## Field meanings

| Field | Meaning |
|---|---|
| x4_onset | true once a closed 3-Day bar reached 4/4 your way at or after the signal |
| x4_session, x4_date, x4_ret | first close where the 3-Day scored 2/4 or less your way: session number, date, stock return % in the thesis direction |
| x7_session, x7_ret | first of the X4 exit or session 20 |
| day5 | "Working" or "Under water" at session 5 |
