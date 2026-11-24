# Recruiting Camp Toolkit Funnel: Live Audit
**Audited:** August 7, 2026, against the live pages
**Verdict:** The funnel is complete and working. It has never been given traffic.

---

## What Is Actually Live

| Step | URL | Purpose | Status |
|---|---|---|---|
| 1 | `/opt--in` | Free lead magnet opt-in, Camp-Ready Playbook | Live, clean |
| 2 | `/thank-you-6a58745b7fe4a` | One-time offer, Toolkit at $27 | Live, strong copy |
| 3 | `/checkout` | Order form | Live, working |
| 4 | `/toolkit` | Purchase confirmation plus upsells | Live, one broken link |
| 5 | `/toolkitportal` | Member delivery dashboard, all 10 assets | Live, fully populated. Renamed from `/toolkitt` on Aug 7. |

Correction to my earlier note: `/toolkit` and the portal are two different pages by design, not a duplicate. One is the confirmation, one is the delivery dashboard.

**Verified Aug 7 after Oliver's rename:** the live portal URL is `https://www.oliverjordanfootball.com/toolkitportal`. The spelling `tollkitportal` returns an empty page and is not live. Use `toolkitportal` everywhere.

---

## The Finding That Changes the Plan

**You already have two high-ticket offers live on the confirmation page.**

| Offer | Price | Format |
|---|---|---|
| Camp Prep Intensive | $297 | 4 in-person sessions, position-specific, built around a specific camp |
| Recruiting Readiness Consultation | $147 | 60-minute Zoom, film plus resume plus camp schedule review |

I built the nine-month plan without knowing these existed. Two consequences:

**1. The November product does not need to be built.** I proposed repackaging six toolkit assets into a new $27 fall product for the film-and-outreach window. The $147 Recruiting Readiness Consultation already does that job, at more than five times the price, and it is not camp-season dependent. Film review, resume review, and a custom plan is exactly what a junior's family wants the week their season ends.

**Revised November plan: point traffic at the existing $147 consultation. Zero build.**

**2. The funnel is worth far more per lead than I modeled.** I sized the Toolkit at $27 a unit. With a $147 and a $297 offer behind it, the real value per buyer is materially higher. That makes the January ad spend decision easier, not harder.

---

## Issues Found, Ranked

| # | Issue | Severity | Fix time |
|---|---|---|---|
| 1 | **Broken link on `/toolkit`, now more urgent.** "Continue to your dashboard" points to `/mockup-06-paid-toolkit-layout.html`, a leftover mockup filename. It never pointed at the portal, and the portal has since been renamed to `/toolkitportal`. Repoint it. | Critical | 2 min |
| 2 | **Credential mismatch. RESOLVED Aug 7: the correct claim is USATF Level 1.** The live `/opt--in` and `/checkout` pages both say "USATF Level 1 and 2 certified" and must be corrected. Local files already fixed. | High, action still needed on live pages | 5 min |
| 3 | **No order bump at checkout.** The original spec called for a $17 Resume Pro Pack bump. It is not on the page. This is the cheapest revenue increase available in the whole funnel. | Medium | 30 min |
| 4 | **Seasonal copy will date itself.** The opt-in reads "attending a college camp, combine, or showcase **this summer**." It is August. Swap to "this year" or make it seasonal. | Medium | 5 min |
| 5 | **Merge field on `/toolkitt`.** The heading renders `{first_name}` literally when fetched. Likely fine when reached through the real tagged link, but worth confirming with a test purchase. | Medium | 5 min to verify |
| 6 | ~~URL collision risk~~ **RESOLVED Aug 7.** Portal renamed from `/toolkitt` to `/toolkitportal`. The one-character collision is gone. | Resolved | Done |
| 7 | **Check every place the old `/toolkitt` link was used.** The delivery email, any automation, any Systeme.io button. If a buyer email still points at `/toolkitt`, they hit a dead page. | Critical | 15 min |

---

## What Is Genuinely Good

Worth saying, because it explains why this funnel deserves traffic rather than a rebuild.

- The copy is on brand. No hype, no guarantees, specific claims.
- The disclaimer on the opt-in is honest and well placed: "No recruiting service can promise a scholarship offer. Only college coaches can."
- The 14-day money-back guarantee is stated on both the offer page and the checkout.
- The FAQ pre-handles the four real objections: subscription, position fit, athlete too young, out of state.
- The delivery dashboard is complete. Ten assets, each with format and page count listed.
- The tripwire framing is strong: "The Playbook tells you what to do. The Toolkit gives you the templates to do it fast."

This is a finished product. The only thing missing is buyers.

---

## Revised Timing

The camp-registration buying window still runs January through April, so the Toolkit push stays there. But two things move earlier:

| When | Action |
|---|---|
| **Now, August** | Fix the broken link and the credential mismatch. These are live-page defects on a page a paying customer sees. |
| **November** | Point the film-and-outreach window at the existing $147 consultation. No new product build. |
| **January to April** | Turn on ad spend to the opt-in. The funnel is ready. |

---

## Item Most Likely to Need Revision

**The assumption that the $147 consultation can carry November on its own.** It is a 60-minute Zoom, so it is capacity-limited by your calendar, not by inventory. If it converts well you will hit a scheduling ceiling fast, and if it converts poorly you will have spent November with no fallback product. Worth deciding in October how many consultation slots per week you will actually hold, and whether the six-asset repackage stays on the shelf as a backup.
