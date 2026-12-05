# Decks

A fixed 1920×1080 stage scaled to the window, never reflowed. Under 640px wide it becomes a reading view: the slides
stack as cards at reading sizes, with speaker notes shown. Start from `starters/deck.html` (markup and navigation);
`specimens/deck.html` shows every layout.

## A slide

```html
<section class="slide">
  <div class="run"><span>Section or context</span><span>3</span></div>
  <h2>…</h2>
  …a layout…
  <aside class="notes">Speaker notes: hidden on the stage, shown in the reading view.</aside>
</section>
```

Sizes inside a slide are at 1920 wide: body 38px, `h2` 72px. Nothing below 24px on the stage.

## Grounds

Three backgrounds; any slide, the first included, can use any of them.

- `.slide` (paper): the default.
- `.slide.cover`: the lilac field, with the title set at the foot of the slide.
- `.slide.ink`: near-black, the same in both modes. For a dark element on a paper slide, use `--block` /
  `--on-block`, which stay visible in dark mode; `--ink` disappears there.

## Layouts

| Layout | Markup |
|---|---|
| A statement set large | `<p class="statement">` |
| Two columns filling the slide | `<div class="split">` (or `.wide-left`, `.wide-right`) with any two blocks: a big number, a chart, a list, your own visual |
| A big number | `<p class="big-number">14.7<span class="unit">h</span></p>` then a `p`; `.attn` makes it orange |
| Values as proportional blocks | `.versus` (below) |
| Two to four items side by side | `.points`: each a `div` with `h3` and `p`; `.n` step numbers for a real sequence |
| A few figures | `.stats` |
| A chart | a `figure.chart`, alone or in a `.split` |
| A short list | `ul` |

`.bottom` sends a block to the foot of the slide.

```html
<div class="versus">
  <div class="row lead"><div class="block" style="--v:1"><span class="name">Actual</span><span class="value">110 min</span></div></div>
  <div class="row short"><div class="block" style="--v:.68"><span class="name">Booked</span></div><span class="value">75 min</span></div>
</div>
```

`--v` is the share of the largest value (0 to 1); `.lead` is ink. Values sit inside their block; `.short` puts the
value beside a block that can't hold it. Keep values short (about six characters). Check the reading view: blocks
get narrow there.

Your own visuals work on slides too (a timeline, one dot per person, a map); size them in slide pixels, keep them
inside the slide's padding, and give them a narrow-view version. Charts grow with the slide; set `--chart-height`
on a line or columns chart to make it taller.

## Composing

- Fill the stage: a slide with one short line and a lot of empty space usually wants a `.split` with a visual.
- Vary the layouts; break long runs of paper slides with an ink one.
- Titles sit in the same place on every content slide.
