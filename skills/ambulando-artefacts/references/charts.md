# Charts

The kit draws charts as inline SVG from data in the page. Write the data; never draw a chart yourself, load a
chart library (the sandbox blocks them), or make a chart an image.

```html
<figure class="chart">
  <script type="application/json">{"type": "columns", "labels": ["Jan", "Feb", "Mar"], "values": [1005, 1080, 1610],
    "target": 1500, "targetLabel": "Budget", "flag": "above", "format": {"prefix": "£", "decimals": 0}}</script>
  <figcaption>Cost by month against the £1,500 monthly budget</figcaption>
</figure>
```

`assemble.py` adds the chart script when the page has charts. Every chart needs a `figcaption` that says what it
shows and against what. Add `"summary"` (one sentence with the numbers) for screen readers.

## Choosing

One chart answers one question, and its heading or caption says the answer ("Login tickets nearly tripled").
Chart a comparison or a trend whenever it's the point of the section; keep tables for exact values and detail. A
weekly report usually has two or three charts. On a data-heavy page, frame each chart in a `.panel` with a short
title (`h2`) and a one-line subtitle.

| Question | Type |
|---|---|
| How has it changed over time? Two or three things over time? | `line` |
| How much in each period, and which broke a limit? | `columns` |
| Which categories are biggest? How did each change since last time? | `bars` (paired) |
| How does a whole split? | `share` |
| Are we on track against a target? | `bullet` |
| How did we get from one total to another? | `waterfall` |
| Which way is it heading? (inline, next to a figure) | sparkline |

## Types and options

All take `"format": {"prefix": "£", "suffix": "%", "decimals": 0}` for values, and `"summary"`.

**line**: `"labels"` (x, in time order), `"series": [{"name", "values"}]`. Up to three real series (opened and
closed, Mac and iPhone) each take a colour and get their latest value labelled; one series gets a faint area under
it. A series with `"compare": true` is grey and dashed: a baseline (last year, the plan), not a second measure. `"partial": true` dashes the last segment, for a forecast or a period in
progress. `"target"` and `"targetLabel"` draw a level line. `"zero": false` lets the axis start above zero; use it
only when small changes matter and zero is meaningless (a temperature, an index). The latest value is labelled.

**columns**: `"labels"`, `"values"`, always from zero. `"target"` + `"targetLabel"` draw a limit; `"flag": "above"`
or `"below"` turns the columns on the wrong side of it orange. Or `"highlight": index` makes one column solid (this
month, the selected one) and the rest pale. The flagged or highlighted columns are labelled with their values (else
the last); `"values": "all"` labels every column that has room.

**bars**: `"items": [["Label", value], …]`, ranked longest first (`"sort": false` keeps your order, for ordinal
categories like age bands). `"highlight": "Label"` makes one solid; `"flag": "Label"` (or a list) turns one orange
because it needs attention. **Paired**: `[["Label", value, previous], …]` with `"name": "Week 49"` and
`"compareName": "Week 48"` draws the earlier value as a thin grey bar and shows the change; `"good": "up"` or
`"down"` colours the change by meaning.

**share**: `"parts": [["Name", value], …]` in a meaningful order, largest or most important first. `"rows": [{"label",
"parts"}]` compares splits (same part names in each row). `"highlight": "Name"` picks one part out (violet); `"flag": "Name"`
marks one that needs attention (orange); `"decimals"` sets places in the shares; `"counts": true` shows counts
instead of percentages, for small groups. Up to five parts; group the rest as "Other".

**bullet**: `"items": [{"label", "value", "target", "bands": [poor, fair], "max", "format"}]`. Bands are the
thresholds below which a value is poor, then fair.

**waterfall**: `"start": ["Budget", 240000]`, `"steps": [["Agent usage", 38500], ["Annual billing", -21600]]`,
`"end": "Forecast"`. `"good": "down"` when a fall is good news (costs); rises are then marked.

**sparkline**: `<span class="spark" data-values="12 15 14 18 21"></span>`, in a table cell or inside a `.stat`. No
axes, so the number next to it must say the value. Heights aren't comparable between sparklines.

## On slides

Charts scale with the slide's type. Keep them simple: one series or a few bars, a heading that states the finding.

## Updating

Pages that change their data (sliders, scenario switches) rewrite the JSON and call
`AmbulandoCharts.draw(figure)`; `AmbulandoCharts.draw()` redraws sparklines. See `templates/cost-model.html`.

## Rules

- Columns and bars start at zero. Totals in a waterfall start at zero.
- Colour marks meaning: violet for the one that matters (highlight), orange for what needs attention (flag), the
  change coloured by whether it's good news. Everything else stays lilac.
- Label directly (the latest value, the target) rather than with a legend when you can.
- Don't plot a period in progress as if it were complete (`references/numbers.md`).
- A chart that can't be drawn says so in place, and the checker reports it.
