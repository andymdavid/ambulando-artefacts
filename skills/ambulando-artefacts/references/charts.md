# Charts

The kit draws charts as inline SVG from data in the page, in the house style, in light and dark. Write the data;
don't load a chart library (the sandbox blocks them). `specimens/charts.html` shows every type.

```html
<figure class="chart">
  <script type="application/json">{"type": "columns", "labels": ["Jan", "Feb", "Mar"], "values": [1005, 1080, 1610],
    "target": 1500, "targetLabel": "Budget", "flag": "above", "format": {"prefix": "£", "decimals": 0}}</script>
  <figcaption>…</figcaption>
</figure>
```

`assemble.py` adds the chart script when the page has charts. A `figcaption` goes under the chart; `"summary"` (a
sentence) is read by screen readers.

## Which chart for which data

| The data | Chart |
|---|---|
| Values over time; two or three series over time | `line` |
| A value per period, perhaps against a limit | `columns` |
| Categories; categories now against before | `bars` (paired) |
| Parts of a whole (instead of a pie) | `share` |
| Small counts of people or things ("3 of 8") | `dots` |
| A value against a target | `bullet` |
| One total becoming another through changes | `waterfall` |
| A small trend inline, next to a number | sparkline |
| A sequence of steps that narrows (a funnel) | `bars` with `"sort": false` |

Position and length are read accurately; colour intensity only in grids; avoid angles and areas (pies, donuts,
gauges). If nothing fits, draw your own with the tokens (`system.md`).

## Types and options

All take `"format": {"prefix": "£", "suffix": "%", "decimals": 0}` and `"summary"`.

**line**: `"labels"` in time order, `"series": [{"name", "values"}]`. Up to three series, each in its own colour
with its latest value labelled; one series gets a faint area under it. `"compare": true` draws a series grey and
dashed, for a baseline. `"partial": true` dashes the last segment (a forecast, a period in progress). `"target"` and
`"targetLabel"` draw a level line labelled with the label and the value ("Goal" becomes "Goal £40k"). `"zero": false`
lets the axis start above zero.

**columns**: `"labels"`, `"values"`, from zero. `"target"`, `"targetLabel"` (the value is appended); `"flag": "above"`
or `"below"` turns columns past the target orange. `"highlight": index` makes one solid and the rest pale. Flagged or
highlighted columns show their values, otherwise the last; `"show": "all"` labels every column with room.

**bars**: `"items": [["Label", value], …]`, longest first (`"sort": false` keeps your order). `"highlight": "Label"`
(violet), `"flag": "Label"` or a list (orange). Paired: `[["Label", value, previous], …]` with `"name"` and
`"compareName"` adds a thin grey bar for the earlier value and the change; `"good": "up"` or `"down"` colours the
change; `"change": "pts"` writes it in points when the values are percentages.

**share**: `"parts": [["Name", value], …]` in order; `"rows": [{"label", "parts"}]` to compare splits.
`"highlight"`, `"flag"`, `"decimals"`, `"counts": true` (counts instead of percentages). Up to five parts.

**dots**: `"rows": [{"label", "parts": [["Agree", 3], ["Disagree", 5]]}]`. One dot per item, coloured by part;
`"highlight"`, `"flag"`. Dots grow to use the width (up to three times their small size). Up to about 40 per row.

**bullet**: `"items": [{"label", "value", "target", "bands": [poor, fair], "max", "format"}]`.

**waterfall**: `"start": ["Budget", 240000]`, `"steps": [["Usage", 38500], ["Billing", -21600]]`, `"end": "Forecast"`,
`"good": "down"` when falls are good news.

**sparkline**: `<span class="spark" data-values="12 15 14 18 21"></span>`.

Keep labels short: a label too long for its space is cut with "…" and the checker reports it.

## Drawing rules the kit keeps

Columns and bars start at zero. Lilac with a violet cap by default; violet for the highlighted item; orange only for
what's flagged. Charts scale with the slide's type on decks. To change data live, rewrite the JSON and call
`AmbulandoCharts.draw(figure)`; `AmbulandoCharts.draw()` redraws sparklines.
