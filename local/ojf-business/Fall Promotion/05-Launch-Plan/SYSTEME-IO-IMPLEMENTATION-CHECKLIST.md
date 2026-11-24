# Systeme.io Implementation Checklist — In-Season Survival Kit Funnel

**Scope:** Assemble/import the existing in-season funnel safely. This is a checklist for Oliver's approved external work; it does not alter Systeme.io, collect payment, publish, or send anything.

## 1. Set up the draft funnel structure

- [ ] Duplicate the existing in-season funnel or create a draft-only funnel shell in Systeme.io.
- [ ] Add the pages in this order:
  1. `02-Funnel-Pages/01-game-day-checklist-opt-in.html`
  2. `02-Funnel-Pages/02-thank-you-offer.html`
  3. `02-Funnel-Pages/03-portal-next-steps.html`
- [ ] Preserve the shared design only where it is current; do not pull through Summer dates, Summer schedule, “223 E Broadway Ave,” monthly language, or outdated credential text.
- [ ] Replace every `#SYSTEME_...` or `#CURRENT_...` placeholder only after the linked destination is current and tested.

## 2. Form, tags, and sequence logic

- [ ] Form fields: parent/guardian first name and email only. Do not request athlete health details, injury history, payment details, or unnecessary minor information.
- [ ] On successful checklist form submission, apply or verify the tag **`in-season-checklist-lead`**.
- [ ] Redirect the submitted form to the thank-you/offer page.
- [ ] Connect the approved checklist delivery email only after a test passes.
- [ ] Build/verify the buyer event: successful $27 payment applies **`in-season-kit-buyer`**.
- [ ] Remove/exclude kit buyers from remaining kit-promotion messages.
- [ ] Keep any parent reply or health question for human follow-up; do not create an automated medical, injury, or individual nutrition response.

## 3. Digital product and delivery

- [ ] Create/verify a single one-time product named **In-Season Survival Kit**.
- [ ] Price: **$27 one time**. Confirm no subscription, recurring price, payment plan, or automatic renewal is enabled.
- [ ] Upload or securely link the three files listed in `04-Kit-Delivery/CUSTOMER-DELIVERY-MANIFEST.md`.
- [ ] Restrict portal/file delivery to successful buyers only, as supported by the platform.
- [ ] Replace the three portal placeholders with tested file links.
- [ ] Confirm the purchase-delivery email and portal both open each customer file without editing the file or exposing another customer's information.

## 4. Local training checkout price mapping (separate from the $27 kit)

Use this only if a current local in-season schedule/booking checkout is being built or updated. Do not add these prices to the digital kit checkout.

| Group | Option | One-time price |
| --- | --- | ---: |
| Playmaker (ages 9–12) | Single Session | $50 |
| Playmaker (ages 9–12) | 4-Pack | $180 |
| Playmaker (ages 9–12) | 8-Pack | $340 |
| Playmaker (ages 9–12) | 12-Pack | $480 |
| Elite (ages 13–18) | Single Session | $65 |
| Elite (ages 13–18) | 4-Pack | $230 |
| Elite (ages 13–18) | 8-Pack | $440 |
| Elite (ages 13–18) | 12-Pack | $600 |

- [ ] Verify one-time pricing on every option. There is no monthly membership.
- [ ] Show **Fitness Factory, 233 E Broadway Ave** only if location is included.
- [ ] Verify the 15% sibling rule is handled accurately: the second/each lower-or-equal package in the same training period; no stacking. If the checkout cannot calculate it reliably, use the approved manual process rather than an unverified automation.
- [ ] Insert only a current in-season schedule, capacity, waiver, booking policy, and contact path after Oliver confirms each one.

## 5. Test before any public traffic

- [ ] Oliver reviews and approves visible copy, prices, age groups, credential text, address, scheduling text, consent language, and all destinations.
- [ ] Test opt-in with an Oliver-controlled email: confirmation/redirect, tag, checklist delivery, unsubscribe, and mobile layout.
- [ ] Test buyer portal/file links using a permitted internal test account. Do not use real parent or athlete information.
- [ ] Before any paid checkout test, Oliver specifically approves the payment action and refund/reversal plan if one is needed.
- [ ] Confirm successful purchase event, buyer tag, delivery email, portal access, buyer exclusion, and no recurring charge.
- [ ] Confirm broken-link, bounce, and support contact handling.
- [ ] Save screenshots or a simple test log for Oliver's review before launch.

## 6. Approval gates

| Gate | Required decision |
| --- | --- |
| Before page publishing | Oliver approves final text, URLs, page design, form and tag behavior |
| Before payment activation | Oliver verifies $27 one-time kit price and any local Flex Pack price fields |
| Before test payment | Oliver explicitly approves the test payment method and reversal/refund process |
| Before email send | Oliver approves the exact audience, timing, subject, body, and destination links |
| Before social/Meta launch | Oliver approves final creative, captions, audience/location, budget, duration, and the tested destination |
