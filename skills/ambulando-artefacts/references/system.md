# The visual system

Everything in the kit is built from these tokens. Use them in your own CSS and SVG too (`var(--data)`), never
literal colours: tokens switch with light and dark, literals don't (the checker warns on literals).

## Colour

| Token | Use |
|---|---|
| `--bg` | the page |
| `--surface` | a quiet fill; the page itself on `body.tinted` |
| `--raised` | cards on a tinted page |
| `--fill` | tracks, code backgrounds, empty parts of meters |
| `--fg` | text and ink |
| `--fg-2` | secondary text |
| `--muted` | labels, captions, axes (still readable) |
| `--faint` | rules and markers only, never text |
| `--border`, `--border-strong` | hairlines |
| `--data` | lilac: the data colour, for shapes (bars, columns, blocks, dots) |
| `--data-soft` | pale lilac: the rest, when one item is highlighted |
| `--data-line` | violet: lines, caps on bars, the highlighted item, emphasis |
| `--line-2`, `--line-3` | teal and green: a second and third series |
| `--quiet` | teal-grey: a comparison or baseline (last year, the plan) |
| `--attn` | orange: what needs attention, for shapes only (it fails contrast as text); orange text uses `--warn` |
| `--cat-1` … `--cat-5` | parts of a whole, in order |
| `--sage-1` … `--sage-3` | quiet bands and ranges |
| `--ok`, `--warn`, `--risk`, `--info` | text in a status colour; each has a `-bg` tint |
| `--primary`, `--link`, `--accent-bg`, `--accent-fg` | controls, links, selection |
| `--field` | the lilac field (deck cover, accent tile); the same in both modes |
| `--ink`, `--on-ink`, `--on-ink-2` | near-black ground and its text; the same in both modes |
| `--block`, `--on-block`, `--on-block-2` | the one emphasised block (`.callout.ink`); ink in light, violet-black in dark |

Colour carries meaning: lilac and violet for data, orange for attention, green and red only in status text and
changes. Most of a page is type on the background.

## Type

Geist for everything (Geist Mono with `/*@kit-mono*/` for code, IDs and keys). `var(--sans)`, `var(--mono)`.

| Role | Size / weight |
|---|---|
| Page title (`h1`) | 32px / 600 |
| Section (`h2`) | 21px / 600; 16px inside a panel |
| Sub-section (`h3`) | 16px / 600 |
| Body | 16px / 400, line height 1.6, about 68 characters a line |
| Lede | 18px |
| Figure (`.stat .value`) | 26px / 500 |
| Labels, captions, table text | 12–14px |

Nothing a person must read goes below 12px. Large type is tight (letter-spacing about −0.02em); small type isn't.

## Space and shape

Spacing steps: `--s1` 4px, `--s2` 8, `--s3` 12, `--s4` 16, `--s5` 24, `--s6` 32, `--s7` 48, `--s8` 64. Radii:
`--r-control` 6px, `--r-panel` 12px. Space separates sections; rules and boxes are for tables and panels.

## Numbers in type

Tabular figures wherever digits line up (`.num` in tables; the kit sets it on figures and charts). A real minus
(−, U+2212) before the currency: −£600. Thousands separators. Units in a column header rather than every cell.
"pts" for a change between percentages. A dash (—) where there is no value.

## Your own CSS and visuals

Add a second `<style>` block for anything the kit doesn't have: a timeline, a diagram, a custom layout. Keep to the
tokens and the type scale, and it will look like part of the kit.

```html
<style>
  .timeline { display: grid; grid-template-columns: 120px 1fr; gap: var(--s2) var(--s4); font-size: 14px; }
  .timeline .span { height: 28px; border-radius: 4px; background: var(--data-soft); }
  .timeline .span.now { background: var(--data-line); }
  .timeline .mark { color: var(--attn); font-weight: 600; }
</style>
```

Inline SVG works the same way: give shapes classes styled with tokens, or `style="fill: var(--data)"` (a token in a
plain `fill="…"` attribute isn't reliable in WebKit);
text in SVG uses `font-family: var(--sans)` and the kit's sizes. Check your visual at 420px: let it stack, scroll in
its own container, or simplify when narrow.
