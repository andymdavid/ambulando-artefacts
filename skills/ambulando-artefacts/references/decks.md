# Decks

A deck is a fixed 1920×1080 stage scaled to fit the window, never reflowed. In a narrow panel (under 640px) it
becomes a reading view: the slides stack as cards at reading sizes. Start from `templates/presentation.html`, which
has the markup and the navigation script (arrow keys, buttons).

## First: presented or read?

- **Presented** (someone talks over it): one point per slide, few words, big type. Detail goes in speaker notes.
- **Read** (sent round, read alone): each slide carries its own detail, but still one point per slide. If it's
  mostly reading, a report is usually better than a deck.

Plan the deck as a list before writing: each slide's point, its layout and its ground. Five to twelve slides is
typical; about one to two minutes each when presented.

## Slides

```html
<section class="slide">
  <div class="run"><span>The problem</span><span>3</span></div>      <!-- section left, slide number right -->
  <h2>Few artefacts were readable in dark mode last month</h2>
  …one of the layouts below…
  <aside class="notes">What to say; shown under the card in the reading view, hidden on the stage.</aside>
</section>
```

Grounds:

- `.slide.cover`: the first slide. The title on the lilac field, with a `.sub` line.
- `.slide` (paper): most slides.
- `.slide.ink`: a dark slide for a section break, a statement that matters, or the close.

Layouts inside a slide (pick by the point's shape):

| Point | Layout |
|---|---|
| One claim, said big | `<p class="statement">…</p>`, optionally a line under it, or `.bottom` to set it at the foot |
| Two to four values compared | `.versus`: proportional blocks (below) |
| A trend, a breakdown, a ranking | a chart (`charts.md`) under an h2 that states the finding |
| Two to four ideas side by side | `.points`: each a `div` with an `h3` and a `p`; `.n` step numbers only for a real sequence |
| A few key figures | `.stats` (the same markup as on a page) |
| A short list | `ul`, three to five items, no sub-bullets |

```html
<div class="versus">
  <div class="row lead"><div class="block" style="--v:1"><span class="name">With the kit</span><span class="value">100%</span></div></div>
  <div class="row short"><div class="block" style="--v:.14"><span class="name">Today</span></div><span class="value">14%</span></div>
</div>
<p class="note">What the values are, and where they come from.</p>
```

`--v` is the block's share of the largest value (0 to 1). `.lead` is the one that matters (ink); `.short` puts the
value beside a block too narrow to hold it. Values are short: `14%`, `£18k`, `41 s`, about six characters at
most. A block under about 0.4 needs `.short`; for "3 of 8" style values, or longer, use `.stats` instead. Add `.bottom` to any block to push it to the foot of
the slide.

## Rhythm and variety

- Start with a cover: the deck's subject in the `.run` line (the meeting and date), the title, and a `.sub` line.
  The author can go in the cover's `.run` too. No notes on the cover.
- End with the ask or the conclusion, often on ink. Open questions or risks, if any, get their own slide before it.
- No more than three paper slides in a row: break a long run with an ink statement or section slide.
- Don't use the same layout three slides running. A six-slide deck uses at least four layouts.
- Slide titles sit in the same place on every content slide (the template does this).
- Headings state the finding ("Fixes asked for after posting are rising"), not the topic ("Fixes").

## Limits

- Nothing past the slide's edge (the checker reports it). If it doesn't fit, split the slide; never shrink the type.
- No text below 24px on the stage. Captions and notes under charts use the kit's sizes.
- No animation needed; the slides switch with a short fade.
