# YouTube Transcript to Execution Workflow

Convert any YouTube training video transcript into structured content for Claude, ChatGPT, social media, and Canva in 6 steps.

**Use this when:** You've filmed a training video and have the transcript (auto-generated or manual). You want to repurpose it into multiple formats for different audiences and platforms.

**Time investment:** 30-45 minutes per transcript.

**Output:** One folder in `/outputs/[DATE]_[VIDEO_TITLE]/` containing all six deliverables.

---

## Step 1: Extract & Structure the Transcript

**Input:** Raw YouTube transcript (YouTube auto-generated or manual transcription)

**Action:**
1. Copy the transcript into a blank document
2. Remove timestamps and duplicate lines
3. Note the natural sections (drill intro → demonstration → coaching cues → common mistakes → progression)
4. Identify the main drill, skill, or concept being taught
5. Flag any terminology Coach Oliver uses repeatedly — this is brand voice

**Output:** Clean transcript divided into sections. Save as `/outputs/[DATE]_[TITLE]/00_transcript_clean.txt`

**Example from running back drill:**
```
[VIDEO INTRO]
Today we're working on burst acceleration off the snap. 

[DRILL SETUP]
We use three cones: 5 yards, 10 yards, 20 yards...

[DEMONSTRATION]
Watch how my hips load first...

[COACHING CUES]
First foot out, second foot fast. Low pad level matters.

[COMMON MISTAKE]
Athletes rush the first step. Stay coiled.

[PROGRESSION]
Start walking. Then 75%. Then full speed.
```

---

## Step 2: Key Takeaways (For Parents & Athletes)

**Purpose:** Summarize what the video teaches in 3-5 bullet points. Parents want to understand: What is my athlete learning? Why does it matter? What should I see them improve?

**Action:**
1. Read through the clean transcript
2. Identify the 3-5 most important lessons
3. Frame each as an athlete outcome or parent-relevant benefit
4. Use plain language (not coaching jargon)

**Format:**
```
## Key Takeaways

- **[Skill/Concept]:** [One-sentence explanation of what's being taught]
  - Parent version: [Why this matters for their athlete's game]
  
- **[Skill/Concept]:** [One-sentence explanation]
  - Parent version: [Why this matters for their athlete's game]

- **[Skill/Concept]:** [One-sentence explanation]
  - Parent version: [Why this matters for their athlete's game]
```

**Output:** Save as `/outputs/[DATE]_[TITLE]/01_key-takeaways.md`

**Example from running back drill:**
```
## Key Takeaways

- **Burst Acceleration Off the Snap:** The first two steps out of the box determine how fast you get to top speed.
  - Parent version: Athletes who master this drill get to the hole faster and create scoring opportunities.

- **Hip Load Before Foot:** Coiling your hips first creates power; rushing the foot wastes energy.
  - Parent version: This teaches efficiency — less energy wasted means more explosive plays.

- **Low Pad Level:** Staying low in the hips beats height in almost every situation.
  - Parent version: This is why we emphasize body position over just "being fast."
```

---

## Step 3: Step-by-Step Execution Instructions

**Purpose:** Turn the coach's verbal demonstration into a written guide an athlete can follow independently. This is for the athlete who watched the video but needs a checklist to practice.

**Action:**
1. Extract the drill setup from the transcript
2. Write each step as a numbered action with a specific cue or checkpoint
3. Include setup (equipment, spacing, starting position)
4. Include common mistakes and how to fix them
5. Include progression/scaling (easier → harder)

**Format:**
```
## Execution Instructions

### Setup
- [Equipment needed]
- [Spacing/field layout]
- [Starting position]

### Steps (Complete in order)
1. [Action] — *Cue: [What athlete should focus on]*
2. [Action] — *Cue: [What athlete should focus on]*
3. [Action] — *Cue: [What athlete should focus on]*
4. [Action] — *Cue: [What athlete should focus on]*

### Common Mistakes & Fixes
- **Mistake:** [What often goes wrong]
  - **Fix:** [What to correct]
- **Mistake:** [What often goes wrong]
  - **Fix:** [What to correct]

### Progression
- **Level 1 (Beginner):** [Simplified version or slower tempo]
- **Level 2 (Intermediate):** [Standard version as shown in video]
- **Level 3 (Advanced):** [Faster, more complex, or competitive version]
```

**Output:** Save as `/outputs/[DATE]_[TITLE]/02_execution-instructions.md`

**Example:**
```
## Execution Instructions

### Setup
- 3 cones: 5 yards, 10 yards, 20 yards (straight line)
- Starting position: Athletic stance, 2 feet behind the first cone
- Equipment: None required (add agility ladder or sand if scaling)

### Steps
1. **Load your hips** — Get into an athletic position (knees bent, chest over knees, weight on balls of feet)
   - *Cue: "Feel coiled, not standing straight"*

2. **Explode first foot forward** — Drive the first foot through the first cone
   - *Cue: "First foot fast, don't hesitate"*

3. **Second foot immediately follows** — The second foot follows quickly, building momentum
   - *Cue: "Feet never stop — momentum builds"*

4. **Run through cones** — Accelerate through all three cones, maintaining low pad level
   - *Cue: "Stay low the whole way — hips never rise up"*

### Common Mistakes & Fixes
- **Mistake:** Standing tall instead of staying low
  - **Fix:** Film yourself. Compare to the coach in the video. Reset lower each rep.
- **Mistake:** First foot is slow or hesitant
  - **Fix:** Exaggerate the hip load. Make the explosion obvious.

### Progression
- **Level 1:** Walk through the three cones, focusing on hip load and low position
- **Level 2:** Jog through at 75% intensity, maintaining form
- **Level 3:** Sprint through at game speed, competing against your previous time
```

---

## Step 4: ChatGPT Prompt

**Purpose:** A prompt you can copy-paste into ChatGPT to generate variations or expansions of the content.

**Action:**
1. Summarize the drill, skill, or concept in 2-3 sentences
2. Specify the output format you want
3. Include context (youth football, high school, position-specific)
4. Ask for a specific number of variations or angles

**Format:**
```
# ChatGPT Prompt

Copy and paste this into ChatGPT. Customize [BRACKETS] as needed.

---

You are a youth football coach writing training content for parents and high school athletes.

I have a video about [SKILL/DRILL NAME]. Here's the transcript:

[PASTE CLEAN TRANSCRIPT FROM STEP 1]

Please create:
1. [OUTPUT 1 — e.g., "An email to parents explaining why this drill matters to their athlete's game"]
2. [OUTPUT 2 — e.g., "A social media caption for Instagram that includes a coaching cue and a CTA"]
3. [OUTPUT 3 — e.g., "A practice plan card that athletes can print and use"]

Use this voice: [professional but approachable, emphasize parent trust, focus on real game transfer, avoid clichés]

Avoid: [Generic sports phrases, overly complicated terminology, anything that sounds like spam]
```

**Output:** Save as `/outputs/[DATE]_[TITLE]/03_chatgpt-prompt.md`

**Example:**
```
# ChatGPT Prompt

You are a youth football coach writing training content for parents and high school athletes.

I have a video about burst acceleration for running backs. Here's the transcript:

[TRANSCRIPT HERE]

Please create:
1. A 150-word email to parents explaining why this drill is essential for RB development and how to explain it to their child
2. A social media caption for Instagram that includes the main coaching cue and encourages athletes to tag their training partners
3. A printable practice card (one page) athletes can use to practice independently

Use this voice: professional but approachable, emphasize real game transfer, focus on parent trust, avoid clichés like "work hard" or "never give up"

Avoid: generic sports phrases, jargon without explanation, spam-like CTAs
```

---

## Step 5: Claude Prompt

**Purpose:** A prompt structured for Claude with OJF skill instructions. Use this to trigger the right skill and get brand-consistent output.

**Action:**
1. Specify which Claude skill to activate
2. Paste the clean transcript
3. Request specific output format
4. Include quality checks or constraints
5. Reference OJF brand voice if applicable

**Format:**
```
# Claude Prompt

Copy this entire section into Claude. Activate the [SKILL] skill first.

---

**Activate skill:** `[ojf-skill-name]`

You are Coach Oliver Jordan of Oliver Jordan Football Performance. I have a training video transcript below. 

**Video:** [TITLE]
**Topic:** [SKILL/DRILL/CONCEPT]
**Audience:** [youth athletes / high school athletes / parents / coaches]
**Goal:** [e.g., "Generate social media content that emphasizes real game transfer and builds parent trust"]

---

**TRANSCRIPT:**
[PASTE CLEAN TRANSCRIPT]

---

**REQUEST:**
Generate:
1. [OUTPUT 1 with specific constraints]
2. [OUTPUT 2 with specific constraints]
3. [OUTPUT 3 with specific constraints]

**Quality Checks:**
- ✓ Uses [brand voice element from ojf-brand-system]
- ✓ Emphasizes [specific OJF differentiation — e.g., "fundamentals-first approach"]
- ✓ Parent-trust language (avoid jargon, show real game transfer)
- ✓ Avoid: [things to exclude]

**Output format:** [Markdown / JSON / Table / etc.]
```

**Output:** Save as `/outputs/[DATE]_[TITLE]/04_claude-prompt.md`

**Example:**
```
# Claude Prompt

Activate skill: `ojf-content-creator`

You are Coach Oliver Jordan of Oliver Jordan Football Performance. I have a training video transcript below.

**Video:** Burst Acceleration for Running Backs
**Topic:** First-step explosion and hip load
**Audience:** Youth and high school running backs
**Goal:** Generate TikTok scripts and Instagram captions that emphasize real game transfer

---

**TRANSCRIPT:**
[TRANSCRIPT HERE]

---

**REQUEST:**
Generate:
1. A 30-second TikTok script (intro hook + drill setup + one key cue + call-to-action)
2. Three Instagram caption options (emphasize different angles: technique, mindset, game application)
3. One YouTube short description (150 words, includes drill name, main benefit, and CTA)

**Quality Checks:**
- ✓ Uses OJF voice (fundamentals-first, emphasize transfer)
- ✓ Specific coaching cues, not generic motivation
- ✓ Parent-trust language (show real game application)
- ✓ Avoid: Clichés like "hard work," generic inspirational phrases, jargon without explanation

**Output format:** Markdown with clear sections for each platform
```

---

## Step 6: Social Media Content Ideas

**Purpose:** Brainstorm 5-7 different ways to repurpose this video for social media. Each idea should have a platform, format, and angle.

**Action:**
1. List each major social platform (TikTok, Instagram, YouTube Shorts, LinkedIn)
2. For each platform, generate 1-2 content angles:
   - Educational angle (teach the drill)
   - Motivation angle (mindset/confidence)
   - Before/After angle (athlete improvement)
   - Parent angle (why this matters to them)
   - Quick tip angle (30-second cue)
3. Specify video length, format, and hook
4. Include script or caption starter

**Format:**
```
## Social Media Content Ideas

### TikTok
**Idea 1: [ANGLE] — [FORMAT]**
- Length: 30-60 seconds
- Hook: [First 3 seconds that stop the scroll]
- Script: [Main content / drill breakdown / cue demonstration]
- CTA: [What you want viewers to do]
- Caption: [Text overlay or hashtags]

**Idea 2: [ANGLE] — [FORMAT]**
[Same structure]

### Instagram
**Idea 1: [ANGLE] — [FORMAT]**
[Same structure]

**Idea 2: [ANGLE] — [FORMAT]**
[Same structure]

### YouTube Shorts
**Idea 1: [ANGLE] — [FORMAT]**
[Same structure]

### LinkedIn (for parents/coaches following OJF)
**Idea 1: [ANGLE] — [FORMAT]**
[Same structure]
```

**Output:** Save as `/outputs/[DATE]_[TITLE]/05_social-content-ideas.md`

**Example:**
```
## Social Media Content Ideas

### TikTok
**Idea 1: Coaching Cue Challenge**
- Length: 45 seconds
- Hook: "Your RB is slow off the snap. Here's why." [Show common mistake]
- Script: Show the mistake, then show the fix (hip load), then show result
- CTA: "Try this at practice. Tag us in your video."
- Caption: "First foot fast. Second foot faster. #FootballTraining #RunningBack"

**Idea 2: Before/After Acceleration**
- Length: 30 seconds
- Hook: Athlete running at different speeds (before drill, after week of drills)
- Script: Side-by-side comparison with coaching cues
- CTA: "This is what 1 week of intentional training looks like."
- Caption: "Speed development. Coached. Not assumed. #OJFTraining"

### Instagram
**Idea 1: Carousel Post (5 slides)**
- Slide 1: Problem headline ("Your RB feels slow off the snap")
- Slides 2-4: Step-by-step drill walkthrough (with coaching cue on each)
- Slide 5: CTA ("Link in bio to book a session")
- Caption: [2-3 sentences about real game transfer + hashtags]

**Idea 2: Reel + Parent Testimonial**
- Reel: 30-second drill breakdown with before/after
- Caption: Parent quote about their athlete's improvement + "This is why we train at OJF"

### YouTube Shorts
**Idea 1: Full Drill Breakdown**
- Length: 60 seconds
- Hook: [Coach demonstrating common mistake]
- Script: [Full drill walkthrough with audio cues]
- CTA: [Subscribe, link to Recruiting Toolkit]
- Description: [Drill name, skill focus, level (youth/HS)]

### LinkedIn
**Idea 1: Parent Education**
- Format: Quote graphic + short article link
- Quote: "Speed development should be coached, not assumed."
- Article link: [Blog post about why this matters]
- Caption: [Professional tone, emphasize parent trust]
```

---

## Step 7: Canva Design Instructions

**Purpose:** A structured brief for creating Canva graphics to accompany the content. Specifies layout, text, imagery, and brand elements.

**Action:**
1. Determine what visual is needed (thumbnail, social graphic, practice card, infographic)
2. Specify dimensions for each platform
3. List text elements (headline, coaching cues, CTAs)
4. Specify brand elements to include (logo, colors, font)
5. Suggest imagery (athlete photos, drill diagrams, video frames)
6. Include layout tips and hierarchy

**Format:**
```
## Canva Design Instructions

### Design Piece 1: [NAME/PURPOSE]
**Platforms:** [TikTok thumbnail, Instagram post, YouTube thumbnail, etc.]
**Dimensions:** [Standard sizes: Instagram 1080x1080, TikTok 1080x1920, YouTube 1280x720]

**Layout:**
- [Main visual area — what goes here?]
- [Text area — hierarchy and placement]
- [Brand elements — logo, colors, fonts]

**Text Elements:**
- Headline: [Primary message]
- Subhead: [Secondary message or coaching cue]
- CTA: [Call to action]

**Imagery:**
- Primary: [What image/video frame should be main focus?]
- Secondary: [Supporting imagery]
- Suggested sources: [OJF athlete photos, drill diagrams, Coach Oliver demo]

**Brand Elements:**
- Logo placement: [Where?]
- Color palette: [Brand colors from assets]
- Font: [Primary and secondary fonts]

**Design Tips:**
- [Tip 1 — specific to this piece]
- [Tip 2 — contrast, hierarchy, or hierarchy]
- [Tip 3 — mobile vs desktop rendering]

---

### Design Piece 2: [NAME/PURPOSE]
[Repeat structure]
```

**Output:** Save as `/outputs/[DATE]_[TITLE]/06_canva-design-instructions.md`

**Example:**
```
## Canva Design Instructions

### Design Piece 1: TikTok Thumbnail + Hook
**Platforms:** TikTok, Instagram Reels, YouTube Shorts
**Dimensions:** 1080x1920px (vertical)

**Layout:**
- Top 40%: Bold text hook + coaching cue
- Middle 40%: Video frame from burst acceleration demo
- Bottom 20%: OJF logo + call-to-action

**Text Elements:**
- Headline: "First Foot Fast" or "Your RB is Slow"
- Cue: [Main coaching cue in white text, high contrast]
- CTA: "See the drill →"

**Imagery:**
- Primary: Frame of Coach Oliver demonstrating or athlete accelerating
- Secondary: Optional: slow-motion burst from video

**Brand Elements:**
- Logo: OJF logo bottom right, white with shadow
- Colors: Stark contrast (black background + white text is effective; or brand color)
- Font: Bold, sans-serif for headline (no fancy fonts)

**Design Tips:**
- Keep text minimal — TikTok viewers have 1 second
- High contrast between text and background
- Place logo small so it doesn't distract
- Video frame should show motion or intensity

---

### Design Piece 2: Instagram Carousel Slide (Drill Breakdown)
**Platforms:** Instagram Feed
**Dimensions:** 1080x1350px (vertical, story format)

**Layout:**
- Top 20%: Step number + coaching cue
- Middle 60%: Drill diagram or video frame
- Bottom 20%: Brand colors, next arrow, minimal text

**Text Elements:**
- Slide number: "Step 1 of 4"
- Cue: [One coaching cue, max 10 words]
- Optional: Athlete marker or position label

**Imagery:**
- Primary: Drill setup diagram or coach demonstration frame
- Use consistent visual style across all 5 slides

**Brand Elements:**
- Logo top left or bottom right
- Consistent color scheme (brand primary + white)
- Font: Clean, readable sans-serif

**Design Tips:**
- Each slide should be independent (scroll stopping, not swiping required)
- Text should be readable on mobile
- Consistent layout across all carousel slides
- Use arrows or numbers to guide progression
```

---

## Complete Workflow Checklist

After finishing all 6 steps, verify:

- [ ] Step 1: Clean transcript saved
- [ ] Step 2: Key takeaways written (3-5 bullets with parent framing)
- [ ] Step 3: Execution instructions complete (setup, steps, mistakes, progression)
- [ ] Step 4: ChatGPT prompt ready to copy-paste
- [ ] Step 5: Claude prompt ready with skill instructions
- [ ] Step 6: 5-7 social media ideas brainstormed with angles and hooks
- [ ] Step 7: Canva instructions with dimensions, text, and design tips
- [ ] All files saved to `/outputs/[DATE]_[TITLE]/`
- [ ] Summary document created linking all pieces

---

## Output Organization

```
/outputs/
└── 2026-04-29_Burst_Acceleration_RB/
    ├── 00_transcript_clean.txt
    ├── 01_key-takeaways.md
    ├── 02_execution-instructions.md
    ├── 03_chatgpt-prompt.md
    ├── 04_claude-prompt.md
    ├── 05_social-content-ideas.md
    ├── 06_canva-design-instructions.md
    └── README.md (links to all pieces, notes on what worked)
```

---

## Time-Saving Tips

- **Batch 3-5 videos at once:** Spend 2 hours generating all prompts and instructions for multiple videos. Then use the prompts over the next few weeks.
- **Reuse structure:** Copy the Step 1-7 templates for each new video. Most of the time is in extracting insights, not formatting.
- **Claude automation:** Once you have the Claude prompt (Step 5), you can generate multiple versions of the content by tweaking the "REQUEST" section.
- **Social media batching:** Use Step 6 ideas to plan a full week of posts from 2-3 video transcripts.

---

## Integration with Existing Workflows

**Link to AGENTS.md:**
- This workflow sits inside the **Social Media Content Workflow** (see AGENTS.md)
- Use Claude skill: `ojf-content-creator` for Step 5 prompts
- Use Claude skill: `ojf-brand-system` if you need to adjust copy for brand voice

**Link to /prompts:**
- Save the ChatGPT and Claude prompts to `/prompts/` for reuse
- Create variations (e.g., "YouTube to TikTok only") and save as separate prompts

**Link to /templates:**
- Use this file as your master template for all video repurposing
- Create shorter versions for specific use cases (e.g., "YouTube to 3 TikTok Scripts" workflow)

---

## Next: Automate with Scripts

When you're ready to scale:
- Create a Python script that takes a transcript file and auto-generates Steps 1-3
- Create a batch processor that runs multiple transcripts through ChatGPT and Claude prompts simultaneously
- See `/scripts/` for automation opportunities
