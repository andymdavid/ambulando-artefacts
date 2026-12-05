# Craft: the floor, and what makes a page look generated

The kit gets the basics right if you use it as given. These are the choices still left to you.

## Looks that read as AI-generated: don't

The checker catches most of these; avoid them in the draft.

- **A small label above the title or a heading** ("WEEKLY REPORT" over the h1). The heading stands alone; context
  goes in the meta line under the title (`<dl class="meta">`).
- **Lines under headings**, coloured underlines, or a coloured bar down one side of a box. Use space, not rules,
  to separate sections. Callouts are a full tint (`.callout`), never a side stripe.
- **Small spaced capitals as labels.** Sentence case.
- **Emoji as icons or bullets.**
- **Items joined with " · "** in a line ("Nov 26 · #ops · Scout"). Use `<dl class="meta">` or separate lines.
- **A row of big numbers as the opening move** of a report. A report compares in a table; big figures (`.stats`)
  are for dashboards and tools, where the figures are the point.
- **Gradient text, glows, glassy cards, a shadow on every block.**
- **Decorative numbering** (01 / 02 / 03) on things that aren't a sequence. Number steps only when order matters.
- **Everything centred.** Text is left-aligned; only slide titles on statement slides may sit alone.
- **A different card for everything.** Border, fill and radius mark one thing as separate. Most content sits on the
  page with no box at all.
- **Fonts other than the kit's.** Geist for text, Geist Mono (the `kit-mono` build) for code, IDs and keys.

## The floor

- **Body text 16px, never below 12px** for anything a person needs to read. The kit's sizes already do this.
- **Line length about 65 characters.** `.doc` sets it; don't widen paragraphs. Use `.doc.wide` only for tables,
  dashboards and tools, and keep running text inside it narrow.
- **Contrast.** Text uses the kit's colour classes, which pass in both themes. Don't put text on a chart colour.
- **Nothing overflows at 420px.** Wide tables go in `<div class="table-wrap">`. Long words and URLs wrap.
- **One h1**, then h2 for sections, h3 inside them. Don't skip levels for size; pick the level by structure.
- **Consistency.** The same thing looks the same everywhere: one way to show a change, one way to mark status,
  units in the same place.
- **Real content only.** No lorem ipsum, no "Lorem Corp", no invented figures presented as real. Sample data in a
  template or a mock-up is labelled as sample.

## Restraint

The house style is calm: type on a plain background, colour only where it means something. Ambition shows as
precision: the right comparison, the number that matters set where the eye lands, nothing extra. When unsure,
take something away.
