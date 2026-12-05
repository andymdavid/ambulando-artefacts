# Numbers

Most of what an artefact says is numbers. Get them right before making them look good.

## Honesty

- **Every number answers "compared to what?"** Put the baseline next to it: last week, same period last year, the
  target, the budget, the plan. A number with no comparison is a fact the reader can't judge.
- **A number shown twice agrees.** If the summary says 96.8%, the chart and the table say 96.8% too (share charts
  take `"decimals"` for this).
- **No value is a dash (—), never 0.** Zero means you measured nothing happened.
- **Compact numbers truncate, never round up.** £17,879 is £17.8k, not £17.9k. The kit's charts already do this.
- **Small bases.** Going from 1 to 0 is "was 1", not −100%. Say the count when it's under about 20 ("3 of 8",
  not 38%; share charts take `"counts": true`).
- **Dates match their weekdays.** Check every "Tue 2 Dec" against a calendar; if the source's dates disagree, use
  the dates and drop the weekdays.
- **Partial periods.** Don't plot this month so far against whole months: it shows a drop that isn't there. Leave
  it out, mark it as a forecast (`"partial": true`), or compare to the same days last month.
- **Say where numbers come from** in `.sources` at the end (export name and date, the person who gave them), and
  on each assumption in a cost model (`.field .source`).
- **Estimates look like estimates.** Use ranges or scenarios (low, base, high) when the input is a guess, and say
  which inputs are guesses.

## Writing numbers

| Do | Not |
|---|---|
| `1,284` (thousands separators) | `1284` |
| `−£600` (a real minus, U+2212, before the currency) | `£-600`, `-£600` with a hyphen |
| `+18%` for a relative change; `+9 pts` for a change in a percentage | `+9%` when 45% became 54% |
| `£17.8k`, `$2.4M`, `41 s`, `12 ms` | `£17.879k`, `41sec` |
| The unit in the column header: `Cost (£k)` | The unit repeated in every cell of a wide table |
| `19–26 Nov` (en dash, no spaces) | `19-26 Nov` |
| Years as `2027` | `2,027` |
| As precise as the reader needs: `54%`, `99.2%` when the decimal matters | `54.2381%` |

Use the currency and units of the data. Don't convert, and don't assume pounds or dollars: if the source says USD,
write $. In tables, put numbers in `<td class="num">` so they right-align with tabular figures.

## Change: colour by meaning

A change is coloured by whether it is good news, not by its direction: `.good`, `.bad`, `.flat` for neutral.
**Lower is better** for costs, errors, failures, response times and churn: a fall there is `.good`. Waterfall charts
take `"good": "down"` for the same reason. Red and green never carry meaning alone; the sign and the words do too.

## Which display

Draw it when the comparison or the trend is the point; tabulate it when people need exact values to look up. Draw
with position and length (lines, bars, columns): people read those accurately. Colour intensity is for grids only;
angles and areas (pies, donuts) almost never.

| To show | Use |
|---|---|
| The headline figures (a weekly report, a dashboard, a cost model) | Figure tiles (`.stats.tiles`), each with its baseline; a `.delta` pill for the change; one accent tile at most |
| Change over time | Line chart: two or three real series in colour, last year or the plan as grey dashed |
| A value per period, with a limit | Columns with `flag` |
| Categories, this period against the last | Paired bars (`items` with a previous value), the change coloured by `good` |
| Categories ranked | Bars, `highlight` the one that matters |
| Parts of a whole | Share (never a pie); `counts` for small groups |
| Progress against a target | Bullet |
| How one total became another | Waterfall |
| A trend next to a number | Sparkline |
| Exact values to look up, many columns, or status by item | Table (`.num`, `.tag`, sparklines in cells) |
| A small proportion in a table row | `.bar` meter |
