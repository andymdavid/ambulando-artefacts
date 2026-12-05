# Components

Everything here is styled by the kit. Use these classes and plain HTML; add no CSS of your own for them.

## Page

```html
<main class="doc">            <!-- reading width; .doc.wide for tables, dashboards and tools -->
  <header class="title">
    <h1>Native rollout: week 48</h1>
    <dl class="meta">
      <div><dt>Period</dt><dd>19–26 Nov 2026</dd></div>
      <div><dt>By</dt><dd>Scout (agent)</dd></div>
    </dl>
    <p class="lede">What it found, in one or two sentences with the key numbers.</p>
  </header>
  …
  <footer class="sources"><p>Sources</p><ol><li>Tower activity export, 19–26 Nov.</li></ol></footer>
</main>
```

Meta holds the facts a reader needs to place the page: period, channel, author, "Decide by", "As of".

## Text and structure

- `h2` sections, `h3` inside them; `p`, `ul`, `ol`, `strong`, `a`, `code`, `pre`, `hr`.
- `.cols`: two or more columns that stack when narrow. Give each a `section`; a heading as its first child starts a
  new section with the usual space.
- `.muted`, `.small`.
- `<p class="unsaved">Changes aren't saved.</p>` on any page that invites edits.

## Callouts

```html
<div class="callout ink"><p class="head">Recommendation: pay per run</p><p>Why, in a sentence or two.</p></div>
```

`ink` is the recommendation or decision: the one block that must be seen (one a page). Other tones: `note` (a key
point), `ok`, `warn`, `risk` (something failing now), or none. One or two callouts a page.

## Panels

```html
<body class="tinted">   <!-- optional: a grey page with white cards, for dashboards and data-heavy reports -->
…
<section class="panel">
  <h2>Tickets by category</h2>
  <p>Week 49 against week 48</p>      <!-- one line under the title, muted -->
  <figure class="chart">…</figure>
</section>
<div class="panels"><section class="panel">…</section><section class="panel">…</section></div>   <!-- side by side, stacking when narrow -->
```

A panel frames one chart, one table or one group of figures. Prose and lists stay on the page. On a white page a
panel is a light fill; on `body.tinted` it's a white card.

## Tables

```html
<div class="table-wrap"><table>
  <thead><tr><th>Workspace</th><th class="num">Active</th><th class="num">Change</th></tr></thead>
  <tbody><tr><td>Design studio</td><td class="num">164</td><td class="num good">+12%</td></tr></tbody>
  <tfoot><tr><td>Total</td><td class="num">412</td><td></td></tr></tfoot>
</table></div>
```

`.num` right-aligns with tabular figures. `.good`, `.bad`, `.flat` colour a change by meaning. A meter:
`<span class="bar" style="--v:.71"></span>` (0 to 1), with the value in the next cell.

## Status

Tags: `<span class="tag ok">Healthy</span>`, `warn`, `risk`, `info`, `note`, or plain. Keep the words short and the
same for the same state everywhere on the page.

## Figures

```html
<div class="stats tiles">
  <div class="stat accent"><div class="label">Tickets opened</div><div class="value">318</div>
    <div class="note"><span class="delta bad">+28%</span> on week 48 (249)</div></div>
  <div class="stat"><div class="label">Runs today</div><div class="value">2,184</div>
    <div class="note">1,960 by this time yesterday</div><span class="spark" data-values="40 22 96 210 260"></span></div>
</div>
```

For the headline figures of a report, dashboard or cost model: two to four tiles, each with its baseline in
`.note`. A `.delta` pill shows the change (`.good`, `.bad`, or plain for neutral). `accent` (lilac) marks the one
figure that matters most, at most one. Without `tiles`, figures sit on the page with no cards.

## Controls (tools, cost models)

```html
<label class="field"><span class="row"><span>Agents at start</span><output id="o-agents"></output></span>
  <input type="range" id="agents" min="1" max="40" value="8"><span class="source">Agents live on 26 Nov</span></label>
<div class="segmented" role="group" aria-label="Scenario">
  <button type="button" aria-pressed="true">Base</button><button type="button" aria-pressed="false">High</button>
</div>
<button class="btn">Reset</button> <button class="btn primary">Show forecast</button>
```

Open in a realistic state with the inputs filled. Recalculate on `input`. Every assumption says where it comes from.

## Charts and decks

See `charts.md` and `decks.md`.
