---
name: verify-output
description: Final quality gate for any oj-mode deliverable. Use before delivering content, plans, specs, or analysis produced under oj-mode, or when the user asks to check, QA, or verify a draft against brand and accuracy rules. Checks banned phrases, unsupported claims, brand rules, format rules, and task completeness, then fixes what it finds.
---

# Verify Output

Run every check. Fix failures in place. Report only what changed.

## Light check (T1)

- [ ] No banned phrases from the business block in `businesses.md`
- [ ] No em dashes

## Full check (T2 and up)

| # | Check | Pass rule |
|---|---|---|
| 1 | Banned phrases | Zero matches, case-insensitive, including close variants |
| 2 | Claims | Every number, credential, or result traces to the registry or to user-provided data. Remove or flag the rest. |
| 3 | Promises | No guaranteed outcomes (scholarships, speed gains, returns, timelines) |
| 4 | Brand | Correct business name, colors referenced by hex if visual, voice matches the business block |
| 5 | Audience fit | Reading level and tone fit the named audience (parent vs athlete vs executive) |
| 6 | Format | Tables or checklists where structure exists. No paragraph over 4 lines. No em dashes. |
| 7 | Completeness | Every part of the original request is answered. List any part skipped and why. |
| 8 | Safety (coaching) | Age-appropriate loading, progression stated, no max-effort testing for under-13 without supervision note |
| 9 | Risk (trading) | Max loss stated. No "financial advice" framing. |
| 10 | Data (athlete-app) | No minors' personal data in examples. Consent noted where data is collected. |

## Output

If all pass: deliver with no verification commentary.
If fixes were made: append one line, `Verified: fixed [n] items ([short list]).`
If something cannot be fixed without user input: flag it as the revision item.
