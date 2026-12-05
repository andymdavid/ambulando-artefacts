# Craft: the floor, and the generated look

## Looks that read as AI-generated: don't

The checker catches most of these.

- **A small label above a heading or title** ("WEEKLY REPORT" over the h1, "WHAT THE TEAM SAID" over a slide title).
  Context goes in the meta line under the title, or in the slide's `.run` line.
- **Lines under headings**, coloured underlines, a coloured bar down one side of a box.
- **Small spaced capitals** as labels. Sentence case.
- **Emoji as icons or bullets.**
- **Items joined with " · "** in a line. Use `dl.meta`, separate lines, or commas.
- **Gradient text, glows, glassy cards, shadows on everything.**
- **Number badges (01 / 02 / 03) on things that aren't a sequence.**
- **Everything centred.** Text is left-aligned.
- **Boxes inside boxes**, or a box around every paragraph. Panels frame charts, tables and figures.
- **More than one of anything loud**: one accent tile, one ink block, orange only on what needs attention.
- **Fonts other than the kit's**, colours other than its tokens.

## The floor

- Body text 16px; nothing a person must read below 12px.
- Running text about 68 characters wide (`.doc`); wider layouts keep their paragraphs narrow.
- Contrast that passes in both themes (the tokens do; your own colours must use them).
- Nothing scrolls sideways at 420px: wide tables in `.table-wrap`, visuals that stack or simplify.
- Headings in order (`h1`, `h2`, `h3`), chosen by structure, not size.
- The same thing looks the same everywhere on the page.

## Calm, not plain

Colour only where it means something, one thing standing out at a time. But calm isn't bare: draw what can be
drawn, frame charts on data-heavy pages, set the key figure large, and make a visual for the point when the kit
doesn't have one.
