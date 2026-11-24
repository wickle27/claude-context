# Waitlist page: systeme.io build steps

Status: DRAFT, 2026-11-11. Nothing here is live. Publishing needs Oliver's approval per `_System/approval-matrix.md`.

## Build status, 2026-11-11

Built in systeme.io (account on the Webinar Plan, Stripe gateway connected):

- Tag `coach-waitlist`.
- Funnel "Program Standard Waitlist (DRAFT)", id 7795875.
- Opt-in page: `https://oliverjordan.systeme.io/d289545d` (page id 46620698). Unlisted, but reachable by anyone with the link. Systeme.io has no draft state for funnel pages.
- Thank-you page: `https://oliverjordan.systeme.io/1f313ff8` (page id 46631094).
- Automation rule on the opt-in step: form subscribed, add tag `coach-waitlist`. Active.

Checked: practice plan builder runs inside Raw HTML on the live page. No sideways scroll at 1280 or 375 wide.

Not built: delivery email and lead magnet PDF (need Oliver's approval), test opt-in, welcome sequence.

Note: no blank template exists. A template was applied and its content replaced through the editor's save call. Both pages open in the editor normally.

## What gets built

| # | Item | Where in systeme.io | Source file |
|---|---|---|---|
| 1 | Tag `coach-waitlist` | Contacts, Tags | none |
| 2 | Funnel "Program Standard Waitlist", left as draft | Funnels, Create | none |
| 3 | Step 1: squeeze page, blank template | Inside the funnel | none |
| 4 | Section background `#0B130F` | Page editor | none |
| 5 | Raw HTML element, top | Page editor | `2026-11-11-waitlist-block-A-hero.html` |
| 6 | Native form: email field plus button "Send me the plan" | Page editor | none |
| 7 | Raw HTML element, bottom | Page editor | `2026-11-11-waitlist-block-B-body.html` |
| 8 | Step 2: thank-you page | Inside the funnel | copy below |
| 9 | Automation rule: form subscribed, add tag `coach-waitlist`, send delivery email | Funnel step, Automation rules | lead magnet PDF |

## Why the form is native

A form inside Raw HTML does not create a systeme.io contact. The email field and button must be systeme.io's own form elements so the tag and the delivery email fire.

## Thank-you page copy

**You are on the list.**
The Youth 60-Minute Fundamentals Day is on its way to your inbox. If it is not there in five minutes, check spam.
One email every Monday. One drill. One team talk. Nothing else.

## Checks before asking Oliver to publish

- [ ] The practice plan builder works inside the Raw HTML element on the published preview.
- [ ] A test opt-in creates a contact with the `coach-waitlist` tag only.
- [ ] No coach contact lands in any OJF parent campaign.
- [ ] Phone width: no sideways scroll.
- [ ] Founder credentials match `_System/Legs/OJF/business-context.md` word for word, and Oliver approved their use on this brand.
- [ ] No price appears anywhere. Pricing is not recorded in any `decisions.md` yet.

## Not confirmed

- Whether scripts run inside Raw HTML on this account's plan. Confirmed only by testing step 5 and 7 in the editor.
- Whether the account already has a Stripe gateway connected. The 2026-08-06 tool stack audit says Stripe is in use but was not verified.
