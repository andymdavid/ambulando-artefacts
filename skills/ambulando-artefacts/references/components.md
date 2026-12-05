# Components

Plain HTML with these classes. `specimens/page.html` shows each one rendered.

## Page

```html
<body>                      <!-- or <body class="tinted">: a grey page where panels are white cards -->
<main class="doc">          <!-- reading width; .doc.wide for wide tables, dashboards and tools -->
  <header class="title">
    <h1>…</h1>
    <dl class="meta"><div><dt>Period</dt><dd>19–26 Nov 2026</dd></div><div><dt>By</dt><dd>Scout (agent)</dd></div></dl>
    <p class="lede">…</p>
  </header>
  …
  <footer class="sources"><p>Sources</p><ol><li>…</li></ol></footer>
</main>
```

The title block is a heading, then labelled facts (`dl.meta`), then an optional lede. `h2` sections, `h3` inside
them. Text: `p`, `ul`, `ol`, `strong`, `a`, `code`, `pre`, `hr`, `.muted`, `.small`. `<p class="unsaved">` on a page
that invites edits.

## Layout

- `.cols`: columns that stack when narrow; a heading as a column's first child starts a section.
- `.panel`: a card around one chart, table or group (a light fill on a white page, a white card on `body.tinted`).
  A panel's title is an `h2` (styled small) with an optional one-line `p` under it. `.panels` puts panels side by
  side, stacking when narrow.

```html
<div class="panels">
  <section class="panel"><h2>Runs by hour</h2><p>Today against yesterday</p><figure class="chart">…</figure></section>
  <section class="panel">…</section>
</div>
```

## Figures

```html
<div class="stats tiles">
  <div class="stat accent"><div class="label">Tickets opened</div><div class="value">318</div>
    <div class="note"><span class="delta bad">+28%</span> on week 48</div></div>
  <div class="stat"><div class="label">Runs today</div><div class="value">2,184</div>
    <div class="note">1,960 yesterday</div><span class="spark" data-values="40 22 96 210 260"></span></div>
</div>
```

`.stats` lays out two to four figures; without `.tiles` they sit on the page as a row of label, number and note
with no cards. `.tiles` makes them cards; `.accent` (lilac) sets one apart. `.delta` is a
change pill: `.good`, `.bad`, or plain. A sparkline (`.spark`) sits under the figure.

## Callouts and blocks

```html
<div class="callout ink"><p class="head">…</p><p>…</p></div>
```

`ink`: the one block that must be seen (dark in light mode, violet-black in dark). `note` (lilac tint), `ok`,
`warn`, `risk`, or no tone. Full tint, no side stripe.

## Cards

```html
<ol class="cards">
  <li><h3>…</h3><p>…</p><p class="aside">…</p></li>
</ol>
```

For items that each need a title and a few lines. `ol` numbers them (for a ranking or a sequence), `ul` doesn't.
`.aside` is a muted closing line.

## Tables

```html
<div class="table-wrap"><table>
  <thead><tr><th>Workspace</th><th class="num">Active</th><th class="num">Change</th><th>Share</th></tr></thead>
  <tbody><tr><td>Design studio</td><td class="num">164</td><td class="num good">+12%</td><td><span class="bar" style="--v:.71"></span></td></tr></tbody>
  <tfoot><tr><td>Total</td><td class="num">412</td><td></td><td></td></tr></tfoot>
</table></div>
```

`.num` right-aligns with tabular figures. `.good`, `.bad`, `.flat` colour text by meaning. `.bar` is a meter
(`--v` from 0 to 1). `.tag` is a status pill: `ok`, `warn`, `risk`, `info`, `note`, or plain. Sparklines work in
cells.

## Controls (tools)

```html
<label class="field"><span class="row"><span>Agents at start</span><output id="o-agents"></output></span>
  <input type="range" id="agents" min="1" max="40" value="8"><span class="source">Where the default comes from</span></label>
<div class="segmented" role="group" aria-label="Scenario">
  <button type="button" aria-pressed="true">Base</button><button type="button" aria-pressed="false">High</button>
</div>
<button class="btn">Reset</button> <button class="btn primary">Apply</button>
```

Recalculate on `input`. Charts redraw from new data with `AmbulandoCharts.draw(figure)` (`charts.md`). Open with
realistic values filled in.

## Charts and decks

`charts.md`, `decks.md`.
