---
name: ambulando-artefacts
description: Design HTML artefacts for Ambulando threads (pages, data reports, dashboards, tools, slide decks) in the Ambulando house style, using its visual system, components, charts and checker. Use whenever you are about to save an HTML file to an Ambulando channel or thread.
---

# Ambulando artefacts

This skill is about how an artefact looks, not what it says. You decide the content, its structure and its order.
The skill gives you a visual system to build it in, so that whatever you write looks designed and looks like
Ambulando: type, colour, spacing, components, charts, slide layouts, and a checker that renders the result.

An artefact is one self-contained HTML page saved to a channel as a File. Ambulando shows it in a sandboxed web
view, light or dark, in a narrow panel (about 420px) or a full window, on Mac, iPhone and the web.

## The sandbox

- **No network.** No web fonts, CDNs, remote images or `fetch`. Images are `data:` URLs.
- **Scripts run; nothing is saved.** Edits are lost on close, forms don't submit, storage is empty.
- **Light and dark.** The kit handles both; your own CSS does too if it uses the kit's tokens.

## Steps

1. **Write the content** however the job needs it.
2. **Pick the form** and start from its starter:

   | Form | For | Starter |
   |---|---|---|
   | Page | anything mostly read: text, tables, a few charts | `starters/page.html` |
   | Data page | many figures and charts: a grey page with white panels | `starters/page.html` with `<body class="tinted">` |
   | Tool | inputs that recalculate: sliders, switches | `starters/page.html` plus a script (see `references/components.md`) |
   | Deck | slides on a fixed stage, presented or read | `starters/deck.html` |

3. **Build it from the kit.** `references/system.md` (tokens, type, your own CSS), `references/components.md`,
   `references/charts.md`, `references/decks.md` for a deck. `specimens/` shows every component rendered: open
   `specimens/page.html`, `specimens/deck.html` and `specimens/charts.html` to see what's available.
4. **Make your own visuals when the kit doesn't have one.** A timeline, a diagram, a map of who's where, a
   before-and-after: build it in HTML/CSS or inline SVG with the kit's tokens and type (`references/system.md`).
   A visual made for the point usually beats a generic one.
5. **Avoid the generated look** (`references/craft.md`): it lists the visual tells and the floor every page keeps.
6. **Assemble.** The draft has an empty kit block, `<style>/*@kit*/</style>` in `<head>` (or `/*@kit-mono*/` to
   include Geist Mono for code, IDs and keys). Then `python3 <skill>/scripts/assemble.py draft.html artefact.html`.
   It adds the kit (about 65KB, the font included) and the chart script when needed. Never paste the kit by hand.
7. **Check, look, then save.**

   ```
   python3 <skill>/scripts/check.py artefact.html --shots shots/
   ```

   It renders the page at 420 and 980px, light and dark, lists problems, and saves screenshots (a screen at a time).
   Rendering needs Playwright's WebKit (`pip install playwright && python3 -m playwright install webkit`) or an
   installed Chrome; without either it runs text checks only and says so. **Look at every
   screenshot**: the checks catch mistakes, not whether it looks good. **Blocking** findings (something loaded from a
   URL, a file over 5MB) must be fixed. Fix warnings and what you see in the draft, assemble and check again. After two
   rounds, save anyway; the person always gets the artefact. The top of `scripts/check.py` lists what it checks.
