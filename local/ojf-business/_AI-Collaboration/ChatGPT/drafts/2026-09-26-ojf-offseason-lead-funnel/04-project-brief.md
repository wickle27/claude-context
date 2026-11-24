# Project name

OJF local-training inquiry funnel

## Current strategic priority

- **Month or active window:** Current football offseason demand.
- **Revenue objective supported:** Fill local Playmaker, Elite, and Private Flex-Pack training without creating a subscription offer.
- **Why this is the highest-value next step:** Local training is OJF's core revenue engine. One tested inquiry path is a prerequisite to responsible ad spend.

## Business problem

Parents are reaching out about training, but OJF needs one current, low-friction page path that explains the method, shows approved Flex-Pack pricing, captures a parent inquiry, and advances the right leads to an approved fit-call process.

## Customer and desired result

**Customer:** Parent/guardian of a local football athlete ages 9–18.  
**Desired result:** Understand the OJF training approach and submit an inquiry or book a brief fit call.

## Audience, offer, and channel

- **Audience:** Adult local traffic; no minor targeting.
- **Offer:** OJF Playmaker, Elite, or Private local training using the approved one-time session / Flex-Pack pricing.
- **Channel:** Systeme.io landing page, parent inquiry form, thank-you page, then Oliver-approved follow-up; later, a small adult-only Meta test.
- **Primary CTA:** Request Training Options.

## Revenue opportunity

Increase qualified local inquiries, fit calls, and Flex-Pack enrollments while preserving the no-monthly-contract operating model.

## User and owner workflows

1. Parent views the landing page and completes the short inquiry.
2. Systeme.io records the parent contact and approved fields, then applies the approved status/source tag.
3. Parent sees one thank-you-page next step: book an approved fit call.
4. Oliver reviews/handles follow-up until the automation is separately approved and proven.
5. Oliver confirms current session options and enrolls the athlete into the appropriate one-time Flex Pack.

## Inputs and existing assets

- Authoritative OJF pricing/offer decisions: `_System/Legs/OJF/decisions.md`.
- Current OJF voice and proof boundaries: `_System/Legs/OJF/brand-voice.md` and `business-context.md`.
- Binding minor/parent data rules: `_System/Legs/OJF/data-rules.md`.
- Existing Systeme.io account, tags, and Flex Training – Fit Call Nurture campaign, to be audited rather than duplicated.
- Draft copy: `01-offseason-training-page.md` and `02-parent-inquiry-and-thank-you.md`.

## Outputs

1. Draft Systeme.io landing page.
2. Draft parent inquiry form and confirmation behavior.
3. Draft thank-you / fit-call page.
4. Tested tag and follow-up plan.
5. A review-ready Meta traffic test plan.

## Required capabilities

- **Files:** This draft package and current OJF source-of-truth files.
- **Connectors/accounts:** Systeme.io, current scheduling destination, and eventually Meta Ads Manager.
- **Deployment:** Systeme.io draft pages only until Oliver approves publishing.
- **Human approvals:** Copy, claims, schedule, capacity, form fields, tags, booking link, checkout, creative, audience, budget, and go-live.

## Privacy and data requirements

- Adults/parents are the contact record; athletes are minors by default.
- Do not request medical, injury, full athlete-identifying, or unnecessary data on cold traffic.
- No use of athlete media, names, testimonials, or performance data without required consent and Oliver's specific approval.
- Do not send automated parent communications until they are approved under the automation rules.

## Minimum viable version

One landing page, one four-required-field parent inquiry form, and one thank-you page with a verified fit-call link or approved manual follow-up. No new offer, subscription, custom app, quiz, or membership.

## Explicitly deferred

- Monthly digital Vault / membership.
- 40-yard benchmark tool and Training Path Finder.
- Event presale.
- Broad content engine and multiple ad audiences.
- Retargeting, lookalikes, and automated nurture changes.

## Success measurements

- Completed parent inquiries.
- Landing-page → inquiry conversion rate.
- Fit calls booked and completed.
- Enrolled Flex Packs and collected revenue.

## Assigned builder

**Claude Code** for Systeme.io, scheduling, and Meta-connected implementation. Codex prepared this draft package only.

## Required review

- **Reviewer:** Oliver.
- **Review checklist:** brand voice; pricing and no-subscription rule; parent/minor privacy; credential/proof accuracy; current schedule/location; all links; mobile rendering; form submission; tags; follow-up routing.
- **Oliver approval required before:** page publishing, email sending, checkout/payment collection changes, and any ad spend.

## Builder verification

Use an Oliver-controlled test contact to verify mobile page rendering, form validation, tag behavior, thank-you redirect, scheduling link, follow-up routing, and no recurring payment setting. Capture a simple test log before traffic is sent.

## Non-owner rule

Codex has prepared copy and a build brief. Implementation is owned by Claude Code unless Oliver reassigns it in `_System/projects.md`.

