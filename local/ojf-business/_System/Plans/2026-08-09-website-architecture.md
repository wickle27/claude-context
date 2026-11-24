# OJF Website Architecture
Date: 2026-08-09

## 1. Bottom line

This isn't a greenfield build. You already have a live site, a live funnel with two high-ticket offers nobody's driving traffic to, and a second funnel that's fully built and just needs 3.5 hours of Systeme.io assembly. The gap isn't architecture — it's deployment and traffic. Below is what actually exists today, what's built but sitting on the shelf, and what's genuinely missing.

## 2. Live today (verified against oliverjordanfootball.com, 2026-08-09)

```
oliverjordanfootball.com
├── / (home) — routes to program pages, not a conversion page itself
├── /home-page
├── /aboutpage — Coach Oliver bio
├── /summer-program — Summer Flex Clinic sales page (Playmaker + Elite + Private)
│   ├── /checkout-summer-playmaker-program
│   ├── /checkout-summer-elite-program
│   └── /checkout-page-private-training
│
├── Recruiting Camp Toolkit funnel (separate funnel, live, zero traffic)
│   ├── /opt--in — free Camp-Ready Playbook
│   ├── /thank-you-6a58745b7fe4a — $27 Toolkit OTO
│   ├── /checkout
│   ├── /toolkit — confirmation + upsells ($297 Camp Prep Intensive, $147 Recruiting Readiness Consultation)
│   └── /toolkitportal — delivery dashboard, 10 assets
│
└── ojf-recruiting-toolkit.netlify.app — separate interactive quiz/tool app
```

Two live high-ticket offers ($297, $147) are sitting on the Toolkit confirmation page with no traffic pointed at them. Per the Aug 7 funnel audit, this changes your product-build math — the November digital product you might have planned doesn't need building. The $147 consultation already does that job at 5x the price.

## 3. Built, not yet deployed

**In-Season Survival Kit funnel** — built 2026-08-07, HTML pages sitting in `Outputs/2026-08-07-in-season-funnel/`. Same architecture as the live Toolkit funnel. This is your fall/winter acquisition engine — the Camp-Ready Playbook is camp-seasonal and has nothing to say to a parent August through December. Without this, your funnel goes quiet for five months.

| Step | Page | Offer |
|---|---|---|
| 1 | Opt-in | Free: Game Day Checklist |
| 2 | Thank you + OTO | $27: In-Season Survival Kit |
| 3 | Checkout | Systeme.io order form |
| 4 | Portal | Kit delivery dashboard |

Remaining build time: ~3.5 hours (paste 3 HTML pages into Systeme.io, build the $27 checkout with a $9 order bump, load the free PDF, set 3 tags, test). Full copy and build order already written — see the guide.

## 4. Planned, not started

**Homework Hub** — status "Ready" in `projects.md`, assigned to Codex, approved by Oliver 2026-07-11. Free, client-only (retention asset, not a paid product — the paid flagship, OJF Complete Football Speed System, must not be given away here). Netlify access not yet verified in a Codex session. This is the natural next page after the two funnels above are live.

## 5. What's genuinely missing (vs. your original Phase 2 plan)

Your original plan called for a `Resources` section — Blog, Parent Corner, Recruiting Center, Speed Training — as content pages. None of that exists today. Two things worth deciding before building it:

1. **Systeme.io isn't a blog platform.** It's built for funnels and sales pages, not a content archive with categories and search. A "blog" section there will feel bolted-on. Your actual content distribution already runs through `ojf-weekly-newsletter` (email) and the social skills (Instagram, TikTok, YouTube) — those are your Resources section today, just not living under a `/resources` URL.
2. If you still want on-site content (for SEO — this is exactly your Phase 6 local-search plan: "Best football training programs in Westerville," etc.), that's a real, separate build decision: either a blog section bolted onto Systeme.io, or a small companion site/subdomain built for content. Worth deciding deliberately rather than defaulting into it.

**Recruiting Center** — partially exists as the Netlify quiz app + the Toolkit funnel. Not consolidated into one place a parent would find by browsing the site.

**Store** (courses, guides, templates as a browsable catalog) — doesn't exist. Right now each digital product is its own funnel, not a catalog. Whether you want a unified store page or keep the funnel-per-product model is a real decision, not just a filing gap — funnel-per-product is arguably the stronger CRO pattern per your own `ojf-landing-page-cro` skill (one primary CTA per page, no decision paralysis), and a Store page cuts against that.

## 6. Fixes already flagged elsewhere, not yet done

These came out of the Aug 7 audit and are still open on the **live** site:

| Issue | Where | Severity |
|---|---|---|
| Broken "Continue to your dashboard" link → points to a leftover mockup filename instead of `/toolkitportal` | `/toolkit` | Critical — paying customers hit this |
| Credential mismatch: live pages say "USATF Level 1 and 2 certified," authoritative decision is "USATF Level 1" | `/opt--in`, `/checkout` | High — correctness issue on pages people pay from |
| No $17 order bump at checkout (spec called for one) | Toolkit checkout | Medium — cheapest revenue lift available |
| Seasonal copy dating itself ("this summer") | `/opt--in` | Medium |
| Check every place `/toolkitt` (old misspelled portal URL) is still linked — delivery emails, automations, Systeme.io buttons | Site-wide | Critical if any buyer email still points there |

## 7. Recommended sequence

| Order | Action | Effort | Why first |
|---|---|---|---|
| 1 | Fix the 5 live-site issues above | ~1 hour combined | Live, paying-customer-facing defects outrank any new build |
| 2 | Deploy the In-Season Survival Kit funnel | ~3.5 hours | Already fully written, closes the 5-month content gap, revenue-ready |
| 3 | Turn on traffic to the Toolkit funnel | Ad spend decision | Funnel's finished and has been sitting idle |
| 4 | Homework Hub build | Codex, scope unknown until Netlify access verified | Retention asset, already approved |
| 5 | Decide: on-site content/blog vs. stay email+social only | Strategy decision, not a build | Affects Phase 6 local-SEO plan directly |
| 6 | Decide: unified Store page vs. keep funnel-per-product | Strategy decision | Current model may already be the stronger CRO choice |

## 8. Note

`SKILL-ojf-brand-system.md` still references `Business Operations/Digital Products` for the 13+ unpackaged program files — that path changed to `Programs/Digital Products/Programs (Paid)` in tonight's folder reorg. Tried to fix it, file is locked by your sync client. Worth a manual one-line edit when you're at the file next, or tell me to retry.
