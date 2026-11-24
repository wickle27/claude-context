# Page 2 — Parent inquiry and thank-you

## Parent inquiry form

**Form title:** Find the Right OJF Training Option  
**Intro:** A few quick details help us point you toward the right starting option.  
**Submit button:** `Show Me the Right Starting Option`

### Required fields

1. Parent/guardian first name
2. Parent/guardian email
3. Athlete age range: `9–12` | `13–18`
4. Main goal: `Speed / quickness` | `Movement mechanics` | `Football skills / position work` | `Confidence` | `Prepare for camps` | `Not sure yet`

### Optional field

5. Preferred path: `Playmaker` | `Elite` | `Private training` | `Not sure`

### Form boundaries

- Do **not** request a phone number, school, injury history, medical details, athlete full name, or free-text “tell us everything” field at this stage.
- Use a single-column mobile layout with visible labels and a full-width button.
- Add this privacy line near the button: `Your information is used only to follow up about OJF training. It is never sold or shared.`
- Use only the approved parent/guardian contact record in Systeme.io; do not create a separate athlete database.

### Proposed tags — review before creation

Reuse the existing status tag **New Lead - Follow Up**. Add **one** seasonal/source tag only if it does not already exist:

`OJF Local Training Inquiry - 2026`

Store age range, goal, and preferred path as form fields for personalization—not as a new cluster of tags.

## Thank-you page

### Headline

# You’re on the list.

### Body

Thanks. We received your training inquiry. The next step is a quick fit call so we can confirm the current group schedule and recommend the best starting option for your athlete.

### Primary CTA

`Book a Brief Fit Call`

**CTA destination:** `[[CURRENT CALENDLY / APPROVED BOOKING LINK]]`

**Micro-copy:** Calls are brief and pressure-free. We will confirm availability before you enroll.

### If the booking destination is not live

Do not publish this page with a broken CTA. Replace the CTA with:

`We will follow up with current training options and next steps.`

Then keep the page live only after Oliver approves the exact manual response process and timing.

## Follow-up logic — draft only

1. Form submitted → apply `New Lead - Follow Up` and `OJF Local Training Inquiry - 2026`.
2. Show thank-you page.
3. Send no automated parent email until Oliver approves the exact message and the workflow has passed the required review gate.
4. If the fit call is booked, apply the existing `call-booked` status tag.
5. After enrollment, apply the existing `enrolled client` status tag.

