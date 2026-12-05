---
name: ambulando-artefacts
description: Write HTML artefacts for Ambulando threads (reports, decision docs, dashboards, cost models, slide decks) in the Ambulando house style, using its kit, templates and checker. Use whenever you are about to save an HTML file to an Ambulando channel or thread.
---

# Ambulando artefacts

An artefact is one self-contained HTML page saved to a channel as a File. Ambulando shows it unchanged in a
sandboxed web view, in light or dark mode, in a narrow panel (about 420px) or full window. People read it on Mac,
iPhone and the web.

You write the content and choose the structure. The kit supplies the look: type, colour, spacing, components and
charts. Don't write your own CSS for anything the kit covers; that is how artefacts end up looking generic.

## The sandbox

- **No network.** No web fonts, CDNs, remote images, `fetch` or links that load anything. Images are `data:` URLs.
- **Scripts run; nothing is saved.** Sliders and slide navigation work. Edits are lost on close, forms don't
  submit, storage is empty. If the page invites changes, say so (`<p class="unsaved">`).
- **Light and dark.** The kit handles both. Never set a colour by hex; use the kit's classes.

## Steps

1. **Decide the job.** Who reads it, what they should know or do after, and whether it is read alone or presented.
   Pick the type:

   | They need to | Write a | Start from |
   |---|---|---|
   | Know what happened, with evidence (and perhaps act on it) | Report | `templates/report.html` |
   | Make a choice | Decision doc | `templates/decision.html` |
   | See status at a glance | Dashboard | `templates/dashboard.html` |
   | Explore what-ifs on costs or plans | Cost model | `templates/cost-model.html` |
   | Follow a talk, or a short story told in steps | Deck | `templates/presentation.html` |

   A report can end with one recommendation (`.callout.ink`) and a short list of what you need from the reader;
   use a decision doc when the choice is the point. None fits? Use the report's structure. A plain answer in the thread is often better than an artefact: write one
   only when the content has structure (tables, charts, sections) or will be referred back to.
2. **Copy the template** to a draft and replace all of its content. Keep its structure where it fits, and remove
   sections you have nothing real for. Templates are examples, not forms: every number, name and sentence in them is
   sample content.
3. **Read the references the page needs**, before writing:
   - always: `references/craft.md` (what makes a page look generated, and the floor everyone keeps) and
     `references/numbers.md` (figures, units, comparisons, honesty)
   - `references/components.md` for the kit's classes, `references/charts.md` for any chart,
     `references/decks.md` for a deck, `references/copy.md` for headings, labels and summaries
4. **Assemble.** The draft has an empty kit block, `<style>/*@kit*/</style>` in `<head>` (or `/*@kit-mono*/` when
   it shows code, IDs or keys). Then:

   ```
   python3 <skill>/scripts/assemble.py draft.html artefact.html
   ```

   This puts in the kit (about 65KB, the font included) and the chart script when the page has charts. Never paste
   the kit by hand, and assemble from the draft, not from an assembled page.
5. **Check, look, then save.**

   ```
   python3 <skill>/scripts/check.py artefact.html --shots shots/
   ```

   It renders the page at 420 and 980px, light and dark, lists what to fix, and saves screenshots. **Open and look
   at every screenshot**: the checker catches mistakes, not whether the page reads well or the eye lands on the
   point. Fix what you see. The top of `scripts/check.py` lists what it checks and what it can't. **Blocking** findings (something
   loaded from a URL, a file over 5MB) must be fixed. **Warnings** are craft problems: fix them in the draft,
   assemble and check again. After two rounds, save anyway and say in the thread what's left; the person always
   gets the artefact. If the check can't render (no browser), it says so and runs text checks only.
6. **Post it** with one line in the thread saying what it is and the one thing to look at.

## What good looks like

- **The point first.** The title says what the page is about; the lede says what it found or recommends, in one or
  two sentences with the key numbers.
- **Show it.** When a comparison or a trend is the point, draw it: a chart is read at a glance, a table is read cell
  by cell. Tables are for looking up exact values and for detail.
- **Every number answers "compared to what?"** Last week, the target, the budget, the plan.
- **One thing stands out.** The figure that matters most (an accent tile), the recommendation (an ink callout), the
  bar that needs attention (orange). One each per page; everything else stays calm.
- **Calm, not plain.** Lilac data, white or tinted panels framing charts and tables on data-heavy pages, colour
  only where it means something.
