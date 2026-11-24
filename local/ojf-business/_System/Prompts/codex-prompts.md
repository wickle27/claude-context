# Codex Prompts

Prompts for GitHub Copilot / VS Code Codex integration.

*Note: These prompts are for automating code generation, scripts, or structured data transformation.*

---

## Prompt 1: Batch Email Generator Script

**Use when:** You want to generate Python code to create multiple personalized emails from a CSV.

**Copy and paste into Codex:**

```
Generate a Python script that:
- Reads a CSV with columns: email, parent_name, athlete_name, program, status
- Loads an email template from /templates/parent-email-templates.md
- Replaces [PARENT_NAME], [ATHLETE_NAME], [PROGRAM], [STATUS] with values from CSV
- Generates one personalized email per parent
- Saves to /outputs/emails/[DATE]_batch/[parent_name]_email.md

Include:
- File I/O for reading CSV
- String replacement for template variables
- Error handling for missing CSV or template
- Usage instructions in comments

Requirements:
- Use standard library only (no external packages)
- Add docstring with usage example
- Create output directory if it doesn't exist
```

---

## Prompt 2: Video Compress Batch Script

**Use when:** You want Python code to compress videos for social media.

**Copy and paste into Codex:**

```
Generate a Python script that:
- Takes a folder of MP4 files
- Compresses each to 720p resolution, 8 mbps bitrate
- Saves to /outputs/social/compressed/
- Shows progress (files done / total)

Include:
- Error handling for missing ffmpeg
- Batch processing loop
- File size comparison before/after
- Usage: python video-compress.py [input_folder]

Requirements:
- Use subprocess to call ffmpeg (don't include ffmpeg itself)
- Add docstring and comments
- List output files at the end
```

---

## Prompt 3: Pricing Reconciliation Script

**Use when:** You want Python code to merge three pricing tables into one.

**Copy and paste into Codex:**

```
Generate a Python script that:
- Reads three pricing files (CSV or JSON) from /docs/
- Compares pricing for Playmaker and Elite programs
- Identifies conflicts and shows them side-by-side
- Creates a reconciliation report in /docs/pricing-reconciliation-report.md
- Asks user to confirm which prices are correct
- Outputs final pricing table to /docs/PRICING_SOURCE_OF_TRUTH.md

Include:
- File read and comparison logic
- Print conflict summary to console
- Prompt user to confirm each conflict
- Save final table with timestamp

Usage: python pricing-reconciler.py
```

---

## Prompt 4: Glide Portal Sync Script

**Use when:** You want PowerShell code to sync athlete data from Glide Portal.

**Copy and paste into Codex:**

```
Generate a PowerShell script that:
- Connects to Glide Portal API [BASE_URL] with API key from environment variable
- Fetches all athlete records
- Extracts: athlete_name, parent_email, program, start_date, status
- Saves to /outputs/data/glide_athletes_[DATE].csv
- Compares to previous export and shows changes (new athletes, status changes)
- Logs sync status to /notes/glide-sync-log.txt

Include:
- Error handling for API errors
- Timestamp in output filename
- Change detection (new rows vs. updated rows)
- Usage: .\glide-sync.ps1

Requirements:
- Use Invoke-RestMethod for API calls
- Handle authentication via environment variable
- Add comments explaining Glide Portal structure
```

---

## Prompt 5: Social Batch Content From Transcript

**Use when:** You want Python code to automatically extract key takeaways from a transcript.

**Copy and paste into Codex:**

```
Generate a Python script that:
- Reads a transcript file from /templates/youtube-transcript-to-execution-workflow.md
- Extracts 3-5 key coaching cues or takeaways using regex or sentence splitting
- Formats each as a social media teaser (1-2 sentences)
- Outputs to /outputs/social/generated-teasers-[DATE].md

Include:
- File I/O
- Extract sentences containing key phrases (cue, drill, progression, mistake)
- Format as markdown bullet list
- Usage: python extract-social-teasers.py [transcript_file.txt]

Requirements:
- Use standard library only
- Add docstring with example
- Show how many teasers were extracted
```

---

## Prompt 6: Email Template to Markdown Table

**Use when:** You want Python code to convert email templates into a reference table.

**Copy and paste into Codex:**

```
Generate a Python script that:
- Reads /templates/parent-email-templates.md
- Parses each email template (sections: [SUBJECT], [GREETING], [BODY], [CTA])
- Creates a markdown table with: Email Type | Subject | Greeting | CTA
- Outputs to /docs/email-template-index.md

Include:
- Regex or string parsing to find template sections
- Table formatting in markdown
- Count total templates
- Usage: python index-email-templates.py

Requirements:
- Use standard library only
- Handle missing sections gracefully
- Add comment explaining template format expectations
```

---

## Prompt 7: Canva Brief Generator

**Use when:** You want Python code to convert design instructions into Canva-ready briefs.

**Copy and paste into Codex:**

```
Generate a Python script that:
- Reads /templates/ or /docs/ files (design briefs in markdown)
- Extracts: dimensions, text elements, colors, imagery, layout
- Outputs a structured JSON or CSV file to /outputs/canva-briefs-[DATE].json
- Includes a plain-text summary for copy-pasting into Canva

Include:
- Markdown parsing
- JSON/CSV export
- Text summary generation
- Usage: python generate-canva-briefs.py [input_folder]

Requirements:
- Use standard library only
- Show extracted dimensions and text
- Format colors as HEX codes
- Add docstring with example
```

---

## Prompt 8: Batch Update File Paths

**Use when:** You want PowerShell code to find and replace file paths in all markdown files.

**Copy and paste into Codex:**

```
Generate a PowerShell script that:
- Finds all .md files in current folder + subfolders
- Searches for references to /templates/ or /outputs/ files
- Updates any broken links to correct paths in /templates/, /docs/, /prompts/
- Creates a report of changes in /notes/path-update-log-[DATE].md
- Shows before/after for each change

Include:
- Recursive folder search
- Regex matching for markdown links
- Backup of original files (optional)
- Usage: .\update-file-paths.ps1 [--backup]

Requirements:
- Use Get-ChildItem for recursion
- Use regex for link matching
- Log all changes
- Confirm before making changes (or use -Force flag)
```

---

## How to Use Codex Prompts

1. Open VS Code
2. Activate GitHub Copilot Chat (Cmd/Ctrl + Shift + I)
3. **Paste the prompt** into the chat
4. Copilot generates code
5. Review and test the code
6. Save to `/scripts/` when ready to use

---

## Requirements for All Scripts

- **Use standard library only** (no `pip install` unless absolutely necessary)
- **Add usage instructions in comments** at the top of each script
- **Create output directories** if they don't exist
- **Add error handling** (file not found, permission denied, etc.)
- **Add timestamps** to output files where applicable
- **Test end-to-end** before saving to production

---

## Next Steps

Once you identify a repetitive task:
1. Document the workflow in `/notes/`
2. Create a Codex prompt in this file
3. Generate and test the code
4. Save to `/scripts/`
5. Document usage in `/scripts/README.md`

*Example: If you notice you're manually creating 5 emails per week, that's a candidate for `batch-email-generator.py`.*
