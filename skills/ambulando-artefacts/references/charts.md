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

One chart answers one question. If there's no comparison (a target, a previous period, another series), ask whether
a sentence would do. Five or fewer numbers often read better in a table.

| Question | Type |
|---|---|
| How has it changed over time? | `line` |
| How much in each period, and which broke a limit? | `columns` |
| Which categories are biggest? | `bars` |
| How does a whole split? | `share` |
| Are we on track against a target? | `bullet` |
| How did we get from one total to another? | `waterfall` |
| Which way is it heading? (inline, next to a figure) | sparkline |

## Types and options

All take `"format": {"prefix": "£", "suffix": "%", "decimals": 0}` for values, and `"summary"`.

**line**: `"labels"` (x, in time order), `"series": [{"name", "values"}]`. A series with `"compare": true` is grey
and dashed (last year, the plan). `"partial": true` dashes the last segment, for a forecast or a period in
progress. `"target"` and `"targetLabel"` draw a level line. `"zero": false` lets the axis start above zero; use it
only when small changes matter and zero is meaningless (a temperature, an index). The latest value is labelled.

**columns**: `"labels"`, `"values"`, always from zero. `"target"` + `"targetLabel"` draw a limit; `"flag": "above"`
or `"below"` colours only the columns on the wrong side of it and quiets the rest. Or `"highlight": index` for one
column.

**bars**: `"items": [["Label", value], …]`, ranked longest first (`"sort": false` keeps your order, for ordinal
categories like age bands). `"highlight": "Label"` picks one out.

**share**: `"parts": [["Name", value], …]` in a meaningful order, largest or most important first. `"rows": [{"label",
"parts"}]` compares splits (same part names in each row). `"highlight": "Name"` picks one part out; `"decimals"` sets
places in the shares. Up to five parts; group the rest as "Other".

**bullet**: `"items": [{"label", "value", "target", "bands": [poor, fair], "max", "format"}]`. Bands are the
thresholds below which a value is poor, then fair.

**waterfall**: `"start": ["Budget", 240000]`, `"steps": [["Agent usage", 38500], ["Annual billing", -21600]]`,
`"end": "Forecast"`. `"good": "down"` when a fall is good news (costs); rises are then marked.

**sparkline**: `<span class="spark" data-values="12 15 14 18 21"></span>`, in a table cell or inside a `.stat`. No
axes, so the number next to it must say the value. Heights aren't comparable between sparklines.

## Updating

Pages that change their data (sliders, scenario switches) rewrite the JSON and call
`AmbulandoCharts.draw(figure)`; `AmbulandoCharts.draw()` redraws sparklines. See `templates/cost-model.html`.

## Rules

- Columns and bars start at zero. Totals in a waterfall start at zero.
- Colour marks meaning: the one thing that needs attention (flag, highlight), or good and bad changes. Everything
  else stays the default colour.
- Label directly (the latest value, the target) rather than with a legend when you can.
- Don't plot a period in progress as if it were complete (`references/numbers.md`).
- A chart that can't be drawn says so in place, and the checker reports it.
