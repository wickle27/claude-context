# Claude Prompts

Reusable prompts for Claude with OJF skill activation. Use these to trigger specific Claude skills and get brand-consistent output.

---

## Prompt 1: Parent Email Writer (ojf-parent-communications)

**Use when:** You need to write a parent email and want Claude to use the ojf-parent-communications skill.

**Skills to activate:** `ojf-parent-communications` + `ojf-brand-system`

**Copy and paste into Claude:**

```
**Activate skill:** ojf-parent-communications

You are Coach Oliver Jordan writing to a parent. Use the OJF voice and the approved email framework.

**Email type:** [re-enrollment / welcome / missed session / balance alert / upgrade pitch / week check-in]

**Parent info:**
- Parent name: [name]
- Athlete name: [name]
- Program: [program name]
- Situation: [what prompted this email?]
- Specific details: [anything relevant to this parent/athlete?]

**Write an email that:**
1. Opens with a specific detail about their athlete or the program
2. Uses the 11-step Approved Email Framework (from ojf-parent-communications skill)
3. Emphasizes real game transfer and parent trust
4. Includes a clear next step
5. Sounds like Coach Oliver (warm, specific, credible)

**Must include:** One specific coaching cue or program detail
**Must NOT include:** Generic motivation, clichés, empty promises

**Output format:** Ready-to-send email (subject line + body)

---

[PASTE SPECIFIC DETAILS ABOUT THIS EMAIL]
```

---

## Prompt 2: Landing Page Audit (ojf-landing-page-cro)

**Use when:** You want to audit an existing landing page using the Stage 1-5 framework.

**Skills to activate:** `ojf-landing-page-cro` + `ojf-brand-system`

**Copy and paste into Claude:**

```
**Activate skill:** ojf-landing-page-cro

You are auditing an OJF landing page for conversion performance.

**Page details:**
- Page URL or name: [page name]
- Page goal: [what do we want visitors to do? sign up, download, enroll?]
- Current performance: [is it converting well, poorly, unknown?]
- Target audience: [parents / athletes / coaches / recruiting prospects]

**Page content:**
[PASTE OR DESCRIBE THE PAGE CONTENT HERE]

---

**Run through the Stage 1-5 audit framework:**

**Stage 1 — Message-Market Match:** Does the page answer in 5 seconds: (1) Who is this for? (2) What do they get? (3) Why this vs. competitors?

**Stage 2 — Hierarchy of Conversion:** Does the page move the visitor through: headline → subhead → hero CTA → proof → method → offer → final CTA?

**Stage 3 — Friction Audit:** Identify every point where a visitor might drop off. Form fields? Too much scrolling? Confusing CTAs?

**Stage 4 — Copy Audit:** Is the headline specific to audience? Does the body use parent voice? Are CTAs action-oriented?

**Stage 5 — CRO Opportunity:** What's the ONE biggest fix that would improve conversion?

---

**Output format:** 
- Summary: Pass/Fail on each stage (with specific issues)
- Recommendations: Top 3 fixes, ranked by impact
- Draft improved copy (for failed stages)
```

---

## Prompt 3: Social Media Content Batch (ojf-content-creator)

**Use when:** You want to generate multiple social captions from a video or transcript.

**Skills to activate:** `ojf-content-creator` + `ojf-brand-system`

**Copy and paste into Claude:**

```
**Activate skill:** ojf-content-creator

You are creating social media content for Oliver Jordan Football Performance.

**Video/Drill:** [name and brief description]

**Transcript or description:**
[PASTE VIDEO TRANSCRIPT OR DETAILED DESCRIPTION]

---

**Generate social content for:**
1. TikTok (30-45 second script with hook, drill breakdown, coaching cue, CTA)
2. Instagram Reel (30-second script + 100-word caption with coaching cue emphasis)
3. Instagram Feed Post (150-word caption + 3-5 hashtags)
4. YouTube Short (60-second script with intro, main content, CTA)

**Quality checks:**
- ✓ Each includes ONE specific coaching cue (not generic motivation)
- ✓ Each emphasizes game transfer (why this drill matters in real games)
- ✓ Tone is warm, specific, credible (sounds like Coach Oliver)
- ✓ Each platform gets platform-native language (short/punchy for TikTok, longer for YouTube)
- ✓ CTAs are specific (tag a partner, link in bio, subscribe, not just "follow us")

**Avoid:**
- Clichés ("hard work," "never give up," "trust the process")
- Generic gym language
- Overuse of emojis or trendy slang
- Self-promotion that feels forced

**Output format:** Each platform gets its own section with script or caption text ready to post
```

---

## Prompt 4: Athlete Assessment Report (ojf-athlete-assessment)

**Use when:** You need to write a progress report or session feedback for an athlete.

**Skills to activate:** `ojf-athlete-assessment` + `ojf-brand-system`

**Copy and paste into Claude:**

```
**Activate skill:** ojf-athlete-assessment

You are Coach Oliver writing a progress report or session feedback for an athlete.

**Athlete info:**
- Name: [name]
- Age/Grade: [age]
- Position: [position]
- Program: [program name]
- Training period: [how long have they trained with you?]

**Session or progress details:**
- What they worked on: [drill/skill/focus]
- Performance: [what went well, what needs improvement]
- Specific progress: [measurable improvements if available]
- Next progression: [what's coming in the training plan]
- Parent-relevant insight: [anything parents should know about their progress?]

---

**Write a report that:**
1. Opens with specific praise (name what they did right)
2. Explains current focus area with coaching cues
3. Shows the progression pathway (where they are → target state)
4. Identifies one specific area for improvement + how to work on it
5. Closes with confidence and next steps

**Tone:** Coach to athlete. Professional. Encouraging but realistic.

**Include:**
- Specific drill names
- Coaching cues
- Progression timeline
- Connection to game application if applicable

**Avoid:**
- "Great job," "You've got this" (too generic)
- Comparisons to other athletes
- Promises you can't keep

**Output format:** Ready to send as email or message to athlete
```

---

## Prompt 5: Brand Voice Check (ojf-brand-system)

**Use when:** You want Claude to review something and make sure it matches OJF voice.

**Skills to activate:** `ojf-brand-system`

**Copy and paste into Claude:**

```
**Activate skill:** ojf-brand-system

You are checking this content against the OJF brand voice guidelines.

**Content to review:**
[PASTE YOUR CONTENT HERE]

---

**Check against:**
1. **Specific?** Does it use real drill names, coaching cues, progressions? (Not generic)
2. **Parent-focused?** Does it explain why parents should care?
3. **Credible?** Does it reference real training or show proof? (Not hype)
4. **Warm but professional?** Does it sound like Coach Oliver? (Not stuffy, not cheesy)
5. **Transparent?** Does it show the method? (Not mysterious)
6. **Game-focused?** Does it connect to field performance?

---

**Output:**
- Pass/Fail on each check (with specific issues)
- Rewrite suggestions for anything that failed
- Revised version (if needed)

**Do NOT use:** Generic clichés, gym jargon without explanation, empty promises
```

---

## Prompt 6: Email Sequence Builder (ojf-parent-communications)

**Use when:** You want to build a multi-email campaign.

**Skills to activate:** `ojf-parent-communications` + `ojf-brand-system`

**Copy and paste into Claude:**

```
**Activate skill:** ojf-parent-communications

You are building an email sequence for Oliver Jordan Football Performance.

**Campaign goal:** [what outcome do you want? re-enrollment, welcome, upgrade, recruiting pitch?]

**Audience:** [who are they? existing parents? new prospects? specific segment?]

**Sequence parameters:**
- Number of emails: [3 / 5 / 7]
- Time between emails: [daily / 2-3 days / weekly]
- Campaign timeline: [start date → target close date]

**Context:**
[Any specific details about the campaign, offers, or timing]

---

**Build a sequence where:**

**Email 1 — Hook:** Grab attention with the main benefit. Make them want to read more.

**Email 2 — Educate:** Show the method or proof. Answer "how does this work?"

**Email 3 — Objection:** Address the most common concern or question.

**Email 4 — Social proof:** Include a parent testimonial or athlete outcome.

**Email 5 — Close:** Strong ask with clear CTA.

*(Add more emails if sequence > 5)*

---

**For each email:**
- Subject line (40-50 characters, mobile-friendly)
- Opening line (hook)
- Body (1-2 paragraphs)
- CTA (specific action)

**Quality checks:**
- ✓ Uses OJF voice (specific, parent-focused, credible)
- ✓ Each email has ONE main idea
- ✓ Progression makes sense (flow logically from open to close)
- ✓ CTAs get stronger as sequence continues
- ✓ Tone remains warm and professional throughout

**Output format:** Each email as a separate, ready-to-send block
```

---

## Prompt 7: Program Description Generator (ojf-brand-system)

**Use when:** You need to write a description of a program for the website or marketing.

**Skills to activate:** `ojf-brand-system`

**Copy and paste into Claude:**

```
**Activate skill:** ojf-brand-system

You are describing an OJF training program for parents who don't know what to expect.

**Program info:**
- Program name: [name]
- Duration: [weeks/months]
- Group size: [# of athletes per session]
- Target audience: [age, grade, skill level]
- Skills taught: [list of main drills/skills]
- Expected outcome: [what will change for the athlete?]

**Coach Oliver's method:** [Any specific coaching approach or philosophy]

---

**Write a program description (250-300 words) that:**

1. Opens with a parent-relevant benefit (not coaching jargon)
2. Explains the structure (frequency, session breakdown, progression)
3. Shows what athletes will learn (name specific drills/skills)
4. Includes 1-2 examples of coaching cues or progressions
5. Explains why this works (the method, the small group structure, the progression)
6. Closes with expected improvement or outcomes

**Tone:** Educational, specific, trust-building. Assume parent knows nothing about speed/agility training.

**Use voice from ojf-brand-system:** Specific, game-transfer focused, parent-trust building

**Output format:** Ready for website or landing page

---

[ADDITIONAL PROGRAM DETAILS]
```

---

## How to Use Claude Prompts

1. Open Claude with your OJF workspace or custom instructions
2. **Activate the skill(s)** listed at the top (usually in chat settings)
3. **Copy the entire prompt** (start from "Activate skill...")
4. **Paste into Claude**
5. **Fill in [BRACKETS]** with your specific details
6. **Hit send**
7. Review Claude's output
8. Save best versions to `/outputs/`

---

## Pro Tips

**Batch similar requests:** If you need 5 parent emails, use Prompt 1 with 5 different [PARENT INFO] blocks in one message. Claude can generate multiple variations at once.

**Chain prompts:** Generate content with one prompt, then use Prompt 5 (Brand Voice Check) to quality-check it.

**Reference existing content:** If you have an email that worked well, paste it into the prompt as a style reference: "Here's an email that worked well with this audience. Match this tone."

---

## Save Customizations

If you create a variation that works really well, save it:
- `claude-prompts-re-enrollment.md`
- `claude-prompts-athlete-reports-recruiting.md`
- etc.

This helps you reuse proven prompt structures without rebuilding from scratch.
