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
<div class="callout note"><p class="head">Recommendation: pay per run</p><p>Why, in a sentence or two.</p></div>
```

Tones: `note` (the recommendation, a key point), `ok`, `warn`, `risk`, or none. One or two a page; a callout is for
the thing the reader must not miss.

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

## Figures (dashboards and tools)

```html
<div class="stats">
  <div class="stat"><div class="label">Runs today</div><div class="value">2,184</div>
    <div class="note">1,960 by this time yesterday</div><span class="spark" data-values="40 22 96 210 260"></span></div>
</div>
```

Every figure has its baseline in `.note`; `.note.good` and `.note.bad` colour a change. Two to four figures; more
belongs in a table. A report doesn't open with these.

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
