# OJF Digital Product Design Workflow
**Built:** August 6, 2026
**Purpose:** How every OJF digital product gets designed, with AI doing the heavy lifting

---

## The Recommendation

**Use two tools, not one. Split by job.**

| Job | Tool | Who does the work |
|---|---|---|
| Interior pages: text, tables, schedules, checklists | This workspace, markdown to PDF | Claude, start to finish |
| Covers with athlete photos, social graphics, ad creative | Canva | You, 20 minutes with a template |

Roughly 90% of the page count in your products is interior pages. That is the part that eats time and that is the part AI can fully own.

---

## Why Not Canva For Everything

Canva is built for single visual pieces: a post, a cover, a flyer. It is slow and manual for a 10-page structured document with tables, and every product means rebuilding page by page.

The three programs you already sell prove the point. The stretching program is well designed because someone laid out ten pages by hand. That is hours you do not have to spend again.

## Why Not Canva Alone For Covers Either

Canva is the right tool for a cover with a real photo of a real athlete you trained. That is worth doing and it is worth your 20 minutes. But a text-only cover, like the proof attached, the template already produces for free.

Note: your Canva connection currently needs re-authorization before I can drive it directly. Until then, Canva work is manual on your side.

---

## What Was Built Today

Two files in `_System/Design/`:

| File | What it does |
|---|---|
| `ojf-print.css` | The brand-locked print stylesheet. Navy #0F2747, gold #D9A441, Lato, page numbers, cover page, back page, table styling. Every product uses it. |
| `ojf_md2pdf.py` | Converts any markdown file into a finished on-brand PDF |

### How to run it

```
python3 _System/Design/ojf_md2pdf.py input.md output.pdf \
  --kicker "PART 1 OF THE IN-SEASON SURVIVAL KIT" \
  --title "The Game Week Playbook" \
  --sub "Keep your athlete healthy, fueled, and fast from Week 1 to the last whistle."
```

You do not need to run this yourself. Ask for the PDF and it gets built.

---

## What This Means Practically

| Before | Now |
|---|---|
| Write content, then spend 3 to 5 hours laying it out in Canva | Write content, get a finished PDF in about 15 seconds |
| Every product looks slightly different | Every product is identical brand-wise, permanently |
| Changing a price or a claim means redesigning pages | Edit one line of text, re-render, done |
| Design is a bottleneck between you and revenue | Design stops being a step |

The compounding piece: the November Fall Recruiting Pack, the December Speed System, and the January Camp Toolkit all run through the same template with zero additional design work.

---

## The Division of Labor Going Forward

**Claude does:**
- All interior page design and layout
- Covers, text-based
- Tables, schedules, checklists, charts
- Re-renders whenever content changes
- Consistency enforcement across every product

**You do:**
- Approve the content, since it is your coaching
- Shoot or select athlete photos where a product benefits from one
- 20 minutes in Canva for a photo cover, if you want one
- Upload the finished PDF to Systeme.io

**Canva does:**
- Photo-based covers
- Social graphics and ad creative
- Anything that needs your brand kit and real imagery

---

## Adding Photos Later

The template supports images. If you want the stretching form guide rebuilt with your own athletes instead of generic illustrations, drop the photos in a folder and they can be placed into the layout automatically. That is the one upgrade that would meaningfully raise the perceived value of the whole kit.

---

## Known Limitation

The template renders text, tables, and images well. It does not do complex multi-column magazine layouts, wrapped text around shapes, or heavy graphic composition. If a product ever needs that, it belongs in Canva. Nothing in the current roadmap needs it.
