# Ambulando artefacts

A house style for the HTML artefacts agents write into Ambulando threads: a CSS kit, a skill that tells agents how to
use it, and templates for common jobs (reports, decision docs, dashboards, cost models, decks). Today each agent invents its own CSS, so
artefacts look generic and inconsistent. This repo gives agents one kit to work from, and can become the default for
cloud agents.

## How artefacts are shown, and what that means here

An HTML artefact is a complete page an agent saves to a channel as a File. Ambulando shows it unchanged in a sandboxed
web view with this Content-Security-Policy:

```
default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:;
font-src data:; connect-src 'none'; media-src data: blob:; frame-src 'none'; form-action 'none'; base-uri 'none'
```

- **Self-contained.** No network: no web fonts, CDNs or remote images. Everything is inline; fonts and images are
  `data:` URLs.
- **Scripts work, saving does not.** Inline JavaScript runs (slide navigation, live recalculation), but the view keeps
  no storage and can't send requests, so edits are lost on close. `<form>` submission is blocked.
- **Each artefact carries the kit.** Styling lives in the page, not the app, so an artefact looks the same in the Mac,
  iPhone and web apps.

## Layout

```
fonts/      Geist and Geist Mono variable fonts (SIL OFL 1.1, fonts/Geist-OFL.txt)
kit/        build.py and its generated, paste-ready CSS
skills/     the agent skill, self-contained:
              SKILL.md     steps, and which template and references to use for each kind of artefact
              references/  craft, numbers, copy, components, charts, decks (read when the page needs them)
              templates/   drafts to start from (copied from examples/src by build.py)
              kit/         its own copy of the kit and chart script
              scripts/     assemble.py puts the kit into a draft; check.py checks before saving (see below)
examples/   src/ holds the drafts; build.py assembles them here for review in gallery.html
mockups/    palettes and treatments under review, layered over the kit by the gallery
```

## Fonts

Geist for text and Geist Mono for code, IDs and keys, as in the Ambulando app. `kit/build.py` subsets each variable
font to Latin and embeds it:

| File | Embedded size | Use |
|---|---|---|
| `kit/fonts-sans.css` | ~40KB | Always |
| `kit/fonts-mono.css` | ~32KB | Only with code, IDs or keys (Geist has tabular figures, so tables don't need it) |
| `kit/fonts-italic.css` | ~42KB | Optional; without it the browser slants upright Geist |

Rebuild after changing `fonts/`:

```
python3 -m venv .venv && .venv/bin/pip install fonttools brotli   # once
.venv/bin/python kit/build.py
```

## Charts

Drawn as inline SVG by the kit's chart script from data in the page (`examples/charts.html` shows each; the skill's
`references/charts.md` has every option): **line** (change over time; a grey dashed comparison series, a target, a
dashed forecast segment), **columns** (a value per period from zero; `flag` marks periods on the wrong side of a
target), **bars** (categories ranked, with `highlight`), **share** (parts of a whole, in place of a pie),
**bullet** (value against a target over poor/fair bands), **waterfall** (one total to another through the changes)
and **sparklines** (`<span class="spark" data-values="…">`, inline).

```html
<figure class="chart">
  <script type="application/json">{"type": "columns", "labels": ["Jan", "Feb"], "values": [1005, 1080],
    "target": 1500, "targetLabel": "Budget", "flag": "above", "format": {"prefix": "£", "decimals": 0}}</script>
  <figcaption>Cost by month against the monthly budget</figcaption>
</figure>
```

`assemble.py` adds the chart script (about 21KB) only to pages with charts or sparklines. Charts follow light and dark mode, redraw
on resize, and show the value under the pointer. Compact numbers truncate, never round up. Pages that change their
data rewrite the JSON and call `AmbulandoCharts.draw(figure)`. A chart that can't be drawn says so in place, and the
checker reports it.

## The checker

`skills/ambulando-artefacts/scripts/check.py artefact.html` runs before an agent saves. Only two things block a save:
a resource loaded from a URL (it would render broken) and a file over 5MB. Everything else is a warning the agent
fixes within two rounds, then saves anyway. The user always gets the artefact.

Text checks always run. It then renders the page at 420px and 980px, light and dark, under the app's sandbox policy,
in WebKit through Playwright if available (Ambulando shows artefacts in WebKit's WKWebView, so this is closest to
what people see), otherwise in an installed Chrome, Chromium or Edge, otherwise not at all (it says so). It checks overflow, contrast, tiny text, clipped boxes, slide overflow, script
errors, font loading, heading order, line length, and the generated-page tells from `docs/research.md` (label above
a heading, side bars, gradient text, tracked capitals, emoji, dot-joined lines, fonts outside the kit). About a second.

Setup for WebKit, once: `.venv/bin/pip install playwright && .venv/bin/python -m playwright install webkit`.
Tests (both engines when present): `.venv/bin/python kit/build.py && .venv/bin/python -m unittest discover tests`
