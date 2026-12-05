/* Ambulando artefact charts 0.3: inline SVG from data in the page; no libraries, no network.
   Markup: a figure with class "chart" holding a JSON script (type application/json) with the chart's data, then
   a figcaption saying what the chart shows. Types: line, columns, bars, bullet, share, waterfall, dots. Sparklines are
   <span class="spark" data-values="12 15 14 18"></span>, inside a table cell or next to a figure. Colours come
   from the kit's tokens, so charts follow light and dark mode. (No closing script tag in this comment: it would end the script early.) */
(() => {
  const NS = 'http://www.w3.org/2000/svg';
  const el = (name, attrs = {}, parent) => {
    const node = document.createElementNS(NS, name);
    for (const [k, v] of Object.entries(attrs)) if (v !== undefined && v !== null) node.setAttribute(k, v);
    if (parent) parent.appendChild(node);
    return node;
  };
  const text = (parent, x, y, value, attrs = {}) => { const t = el('text', {x, y, ...attrs}, parent); t.textContent = value; return t; };

  // Numbers: as precise as the reader needs; compact values truncate, never round up.
  const truncate = (v, d) => Math.trunc(v * 10 ** d) / 10 ** d;
  const compact = v => {
    const a = Math.abs(v);
    if (a >= 1e9) return truncate(v / 1e9, 1) + 'B';
    if (a >= 1e6) return truncate(v / 1e6, 1) + 'M';
    if (a >= 1e5) return truncate(v / 1e3, 0) + 'k';
    if (a >= 1e3) return truncate(v / 1e3, 1) + 'k';
    return String(Math.round(v * 100) / 100);
  };
  // No value is a dash, never 0. Negatives take a real minus before the prefix: −£600, not £-600.
  const formatter = spec => {
    const pre = spec.prefix || '', suf = spec.suffix || '';
    const out = (v, body, plus) => v === null || v === undefined ? '—' : (v < 0 ? '−' : plus && v > 0 ? '+' : '') + pre + body(Math.abs(v)) + suf;
    const exact = v => out(v, a => Number(a).toLocaleString('en-GB', {maximumFractionDigits: spec.decimals ?? 2}));
    const short = v => out(v, compact);
    const signed = v => out(v, compact, true);   // a change: +£2.4k, −£600
    return {exact, short, signed};
  };

  // Axis: a few round ticks.
  const ticks = (lo, hi, count = 5) => {
    if (lo === hi) { hi = lo + 1; }
    const raw = (hi - lo) / count, mag = 10 ** Math.floor(Math.log10(raw)), step = [1, 2, 2.5, 5, 10].map(m => m * mag).find(s => s >= raw);
    const start = Math.floor(lo / step) * step, out = [];
    for (let v = start; v <= hi + step * 0.001; v += step) out.push(Math.round(v / step) * step);
    if (out[out.length - 1] < hi) out.push(out[out.length - 1] + step);
    return out;
  };
  const labelled = (n, every) => { const keep = new Set(); for (let i = n - 1; i >= 0; i -= every) keep.add(i); return keep; };
  const scale = (d0, d1, r0, r1) => v => r0 + (v - d0) / (d1 - d0 || 1) * (r1 - r0);
  const axisHeight = svg => { const t = text(svg, 0, 0, '0', {class: 'axis'}); const h = t.getBBox().height || 15; t.remove(); return h; };
  const measure = (svg, value, cls) => { const t = text(svg, 0, 0, value, {class: cls}); const w = t.getComputedTextLength(); t.remove(); return w; };

  // Line and column plots are 240 high (200 when narrow), or --chart-height (slides set a taller one).
  const plotHeight = figure => parseFloat(getComputedStyle(figure).getPropertyValue('--chart-height')) || (figure.clientWidth < 480 ? 200 : 240);

  // Row sizes scale with the chart's type, so charts on slides (larger type) keep their proportions.
  const unitOf = figure => { const t = el('svg', {class: 'chart-svg'}, figure), u = axisHeight(t) / 15; t.remove(); return Math.max(1, u); };
  
  function frame(figure, height) {
    const width = Math.max(240, figure.clientWidth);
    const svg = el('svg', {width, height, viewBox: `0 0 ${width} ${height}`, role: 'img', class: 'chart-svg'});
    return {svg, width, height};
  }

  // Line: time on x. Compare series are grey and dashed; partial: true dashes the last segment, for a forecast.
  function line(figure, spec, fmt) {
    const labels = spec.labels || [], series = spec.series || [];
    const all = series.flatMap(s => s.values).concat(spec.target ?? []).filter(v => v !== null && v !== undefined);
    const lo = spec.zero === false ? Math.min(...all) : Math.min(0, ...all), hi = Math.max(...all);
    const ys = ticks(lo, hi);
    const {svg, width, height} = frame(figure, plotHeight(figure));
    figure.appendChild(svg);
    const targetText = spec.target !== undefined ? (spec.targetLabel || 'Target') + ' ' + fmt.short(spec.target) : '';
    const left = Math.max(...ys.map(v => measure(svg, fmt.short(v), 'axis'))) + 10, top = 12, ah = axisHeight(svg), bottom = Math.round(ah + 13);
    const u = unitOf(figure);
    const right = 16 * u + Math.max(...series.filter(x => !x.compare).map(x => measure(svg, fmt.short(x.values.at(-1) ?? 0), 'end')), 0, targetText ? measure(svg, targetText, 'axis') : 0);
    const x = scale(0, Math.max(1, labels.length - 1), left, width - right), y = scale(ys[0], ys.at(-1), height - bottom, top);
    ys.forEach(v => { el('line', {x1: left, x2: width - right, y1: y(v), y2: y(v), class: v === 0 ? 'zero' : 'grid'}, svg); text(svg, left - 8, y(v) + 4, fmt.short(v), {class: 'axis', 'text-anchor': 'end'}); });
    const shown = labelled(labels.length, Math.ceil(labels.length / Math.max(2, Math.floor((width - left - right) / 56))));
    labels.forEach((l, i) => { if (shown.has(i)) text(svg, x(i), height - ah * 0.3, l, {class: 'axis', 'text-anchor': i === 0 ? 'start' : i === labels.length - 1 ? 'end' : 'middle'}); });
    if (targetText) {
      el('line', {x1: left, x2: width - right + 4, y1: y(spec.target), y2: y(spec.target), class: 'target'}, svg);
    }
    const path = (values, from, to) => values.slice(from, to + 1).map((v, k) => v === null ? null : [x(from + k), y(v)]).filter(Boolean).map((p, k) => (k ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join('');
    // Main series take the data colours in order (s0 violet, s1 teal, s2 green); compare series are grey and dashed.
    const mains = series.filter(x => !x.compare), cls = x => x.compare ? 'series compare' : 'series s' + Math.min(mains.indexOf(x), 2);
    if (mains.length === 1) {   // one series: a faint area under it
      const v = mains[0].values, pts = v.map((y0, k) => y0 === null ? null : [x(k), y(y0)]).filter(Boolean);
      if (pts.length > 1) el('path', {d: 'M' + pts.map(q => q[0].toFixed(1) + ' ' + q[1].toFixed(1)).join('L') + `L${pts.at(-1)[0].toFixed(1)} ${y(Math.max(ys[0], 0))}L${pts[0][0].toFixed(1)} ${y(Math.max(ys[0], 0))}Z`, class: 'area'}, svg);
    }
    [...series].sort((a, b) => (b.compare ? 1 : 0) - (a.compare ? 1 : 0)).forEach(sr => {
      const last = sr.values.length - 1;
      if (spec.partial && !sr.compare && last > 0) {
        el('path', {d: path(sr.values, 0, last - 1), class: cls(sr)}, svg);
        el('path', {d: path(sr.values, last - 1, last), class: cls(sr) + ' partial'}, svg);
      } else el('path', {d: path(sr.values, 0, last), class: cls(sr)}, svg);
    });
    // The latest value of each main series, labelled at the end; labels that would collide are pushed apart.
    const ends = mains.map((sr, k) => ({k, i: sr.values.length - 1, v: sr.values.at(-1)})).filter(e => e.v !== null && e.v !== undefined).map(e => ({...e, y: y(e.v)}));
    ends.sort((a, b) => a.y - b.y).forEach((e, n, all) => { e.ly = n && e.y - all[n - 1].ly < 15 * u ? all[n - 1].ly + 15 * u : e.y; });
    ends.forEach(e => { el('circle', {cx: x(e.i), cy: e.y, r: 3.5 * u, class: 'dot s' + Math.min(e.k, 2)}, svg); text(svg, x(e.i) + 8 * u, e.ly + 4 * u, fmt.short(e.v), {class: 'end'}); });
    const main = mains[0];
    if (targetText) {
      // Both labels sit in the right margin: move the target's clear of the end value when they meet.
      const endY = main ? y(main.values.at(-1)) : -99, ty = y(spec.target);
      const labelY = Math.abs(ty - endY) >= 16 * u ? ty : ty <= endY ? endY - 16 * u : endY + 16 * u;
      text(svg, width - right + 8, labelY + 4, targetText, {class: 'axis target-label'});
    }
    // Hover: the values at the nearest point.
    const scrub = el('g', {class: 'scrub', visibility: 'hidden'}, svg), rule = el('line', {y1: top, y2: height - bottom, class: 'scrub-rule'}, scrub);
    const tip = el('text', {class: 'tip', y: top + 10}, scrub);
    svg.addEventListener('pointermove', e => {
      const box = svg.getBoundingClientRect(), i = Math.round(scale(left, width - right, 0, labels.length - 1)((e.clientX - box.left) * width / box.width));   // slides are scaled
      if (i < 0 || i >= labels.length) return scrub.setAttribute('visibility', 'hidden');
      scrub.setAttribute('visibility', 'visible'); rule.setAttribute('x1', x(i)); rule.setAttribute('x2', x(i));
      tip.textContent = labels[i] + '  ' + series.map(s => (series.length > 1 ? s.name + ' ' : '') + fmt.exact(s.values[i])).join('   ');
      const w = tip.getComputedTextLength();
      tip.setAttribute('x', Math.min(Math.max(x(i) - w / 2, left), width - right - w));
    });
    svg.addEventListener('pointerleave', () => scrub.setAttribute('visibility', 'hidden'));
    return series.length > 1 ? series.map(x => ({name: x.name, compare: x.compare, k: x.compare ? null : Math.min(mains.indexOf(x), 2)})) : [];
  }

  // Columns: a value per period, from zero. highlight: index of the one column to stand out; target: a level line.
  function columns(figure, spec, fmt) {
    const labels = spec.labels || [], values = spec.values || [];
    const ys = ticks(Math.min(0, ...values), Math.max(...values, spec.target ?? 0));
    const {svg, width, height} = frame(figure, plotHeight(figure));
    figure.appendChild(svg);
    const targetText = spec.target !== undefined ? (spec.targetLabel || 'Target') + ' ' + fmt.short(spec.target) : '';
    const left = Math.max(...ys.map(v => measure(svg, fmt.short(v), 'axis'))) + 10, top = 12, ah = axisHeight(svg), bottom = Math.round(ah + 13);
    const right = targetText ? measure(svg, targetText, 'axis') + 14 : 8;
    const y = scale(ys[0], ys.at(-1), height - bottom, top), band = (width - left - right) / values.length, gap = Math.min(8, band * 0.25);
    ys.forEach(v => { el('line', {x1: left, x2: width - right, y1: y(v), y2: y(v), class: v === 0 ? 'zero' : 'grid'}, svg); text(svg, left - 8, y(v) + 4, fmt.short(v), {class: 'axis', 'text-anchor': 'end'}); });
    const shown = labelled(values.length, Math.ceil(values.length / Math.max(2, Math.floor((width - left - right) / 44))));
    const u = unitOf(figure), marks = [];
    values.forEach((v, i) => {
      const x0 = left + i * band + gap / 2, h = Math.abs(y(v) - y(0)), w = band - gap;
      // flag: "above" or "below" marks the columns on the wrong side of the target, so the problem is what stands out.
      const flagged = spec.target !== undefined && ((spec.flag === 'above' && v > spec.target) || (spec.flag === 'below' && v < spec.target));
      // highlight: the one column that matters (this month, the selected one) is solid; the rest go quiet.
      const tone = flagged ? ' flagged' : spec.highlight === undefined ? '' : spec.highlight === i ? ' lit' : ' muted';
      const top = Math.min(y(v), y(0)), bar = el('rect', {x: x0, y: top, width: w, height: Math.max(1, h), rx: 2, class: 'col' + tone}, svg);
      if (!flagged && tone !== ' lit' && h > 4 * u && v >= 0) el('rect', {x: x0, y: top, width: w, height: 3 * u, rx: 1.5, class: 'cap' + tone}, svg);
      el('title', {}, bar).textContent = (labels[i] || '') + ' ' + fmt.exact(v);
      if (shown.has(i)) text(svg, x0 + w / 2, height - ah * 0.3, labels[i] || '', {class: 'axis', 'text-anchor': 'middle'});
      if (flagged || tone === ' lit') marks.push(i);
    });
    // Values: on the flagged or highlighted columns, else on the last; "show": "all" labels every column that has room.
    const labelled_ = spec.show === 'all' ? values.map((_, i) => i) : marks.length ? marks : [values.length - 1];
    labelled_.forEach(i => { const w = band - gap, t = fmt.short(values[i]); if (spec.show === 'all' && measure(svg, t, 'value') > w + 6) return;
      text(svg, left + i * band + gap / 2 + w / 2, Math.min(y(values[i]), y(0)) - 6 * u, t, {class: 'value', 'text-anchor': 'middle'}); });
    if (targetText) {
      el('line', {x1: left, x2: width - right + 4, y1: y(spec.target), y2: y(spec.target), class: 'target'}, svg);
      text(svg, width - right + 8, y(spec.target) + 4, targetText, {class: 'axis target-label'});
    }
    return [];
  }

  // Bars: categories ranked, longest first, value at the end. items: [[label, value], …], or [label, value, previous]
  // to pair each with an earlier value (a thin grey bar under it; name the two with "name" and "compareName").
  // highlight: the one category that matters (solid violet); flag: a label or list of labels that need attention (orange).
  // good: "up" or "down" colours the change from the previous value by meaning; without it the change stays grey.
  function bars(figure, spec, fmt) {
    const rows = (spec.items || []).map(([label, value, prev]) => ({label, value, prev}));
    if (spec.sort !== false) rows.sort((a, b) => b.value - a.value);
    const paired = rows.some(r => r.prev !== undefined && r.prev !== null), u = unitOf(figure);
    const rowH = (paired ? 36 : 30) * u, {svg, width} = frame(figure, rows.length * rowH + 4 * u);
    figure.appendChild(svg);
    const flags = [].concat(spec.flag ?? []);
    const change = r => paired && r.prev !== undefined && r.prev !== null ? r.value - r.prev : null;
    // change: "pts" writes a change between percentages as points (+2 pts), not as a percentage.
    const signedChange = d => spec.change === 'pts' ? (d < 0 ? '−' : d > 0 ? '+' : '') + Math.abs(+d.toFixed(spec.format?.decimals ?? 1)) + ' pts' : fmt.signed(d);
    const tail = r => fmt.short(r.value) + (change(r) === null ? '' : '  ' + signedChange(change(r)));
    const labelW = Math.min(width * 0.38, Math.max(...rows.map(r => measure(svg, r.label, 'label'))) + 12 * u);
    const valueW = Math.max(...rows.map(r => measure(svg, tail(r), 'value'))) + 10 * u;
    const max = Math.max(...rows.flatMap(r => [r.value, r.prev ?? 0]), spec.target ?? 0), x = scale(0, max || 1, labelW, width - valueW);
    rows.forEach((r, i) => {
      const yy = i * rowH + 2 * u, barH = 16 * u, mid = yy + 5 * u + barH / 2;
      const tone = flags.includes(r.label) ? ' flagged' : spec.highlight === undefined ? '' : spec.highlight === r.label ? ' lit' : ' muted';
      const label = text(svg, 0, mid + 4.5 * u, r.label, {class: 'label'});
      while (label.getComputedTextLength() > labelW - 12 * u && label.textContent.length > 4) label.textContent = label.textContent.slice(0, -2) + '…';
      const w = Math.max(1, x(r.value) - labelW);
      el('title', {}, el('rect', {x: labelW, y: yy + 5 * u, width: w, height: barH, rx: 2, class: 'col' + tone}, svg)).textContent = r.label + ' ' + fmt.exact(r.value);
      if (tone === '' || tone === ' muted') el('rect', {x: labelW + w - Math.min(3 * u, w), y: yy + 5 * u, width: Math.min(3 * u, w), height: barH, rx: 1.5, class: 'cap' + tone}, svg);
      if (paired && r.prev !== undefined && r.prev !== null) el('rect', {x: labelW, y: yy + 5 * u + barH + 3 * u, width: Math.max(1, x(r.prev) - labelW), height: 6 * u, rx: 1, class: 'col prev'}, svg);
      const t = text(svg, x(Math.max(r.value, r.prev ?? 0)) + 6 * u, mid + 4.5 * u, fmt.short(r.value), {class: 'value'});
      const d = change(r);
      if (d !== null) {
        const good = spec.good === undefined || d === 0 ? '' : (d > 0) === (spec.good !== 'down') ? ' good' : ' bad';
        const ts = el('tspan', {class: 'delta' + good, dx: 6 * u}, t); ts.textContent = signedChange(d);
      }
    });
    if (spec.target !== undefined) el('line', {x1: x(spec.target), x2: x(spec.target), y1: 0, y2: rows.length * rowH + 4 * u, class: 'target'}, svg);
    return paired ? [{name: spec.name || 'Now', bar: true}, {name: spec.compareName || 'Before', bar: true, prev: true}] : [];
  }

  // Bullet: value against a target, over quiet bands (e.g. [poor, fair] thresholds up to max).
  function bullet(figure, spec, fmt) {
    const rows = spec.items || [], u = unitOf(figure), rowH = 44 * u, {svg, width} = frame(figure, rows.length * rowH);
    figure.appendChild(svg);
    const labelW = Math.min(width * 0.38, Math.max(...rows.map(r => measure(svg, r.label, 'label'))) + 12);
    const valueW = Math.max(...rows.map(r => measure(svg, (r.format ? formatter(r.format) : fmt).short(r.value), 'value'))) + 10;
    rows.forEach((r, i) => {
      const f = r.format ? formatter(r.format) : fmt, max = r.max ?? Math.max(r.value, r.target ?? 0) * 1.15, x = scale(0, max, labelW, width - valueW), yy = i * rowH;
      text(svg, 0, yy + 20 * u, r.label, {class: 'label'});
      if (r.target !== undefined) text(svg, 0, yy + 36 * u, 'target ' + f.short(r.target), {class: 'axis'});
      const bands = [...(r.bands || []), max];
      bands.forEach((b, k) => el('rect', {x: x(k ? bands[k - 1] : 0), y: yy + 6 * u, width: Math.max(0, x(b) - x(k ? bands[k - 1] : 0)), height: 22 * u, class: 'band band-' + Math.min(k, 2)}, svg));
      el('rect', {x: labelW, y: yy + 13 * u, width: Math.max(1, x(Math.min(r.value, max)) - labelW), height: 8 * u, rx: 1, class: 'col'}, svg);
      if (r.target !== undefined) el('line', {x1: x(r.target), x2: x(r.target), y1: yy + 4 * u, y2: yy + 30 * u, class: 'tick'}, svg);
      text(svg, width - valueW + 10 * u, yy + 22 * u, f.short(r.value), {class: 'value'});
    });
    return [];
  }

  // Share: how a whole splits, as one bar per row (a pie's job, readably). parts: [[name, value], …], or rows:
  // [{label, parts}] to compare splits. Parts keep their order; the share labels sit above the segments that fit them.
  // highlight: the part that matters (violet); flag: a part, or list of parts, that needs attention (orange).
  // decimals: places in the shares (0 by default), so a share quoted elsewhere as 96.8% reads the same here.
  function share(figure, spec, fmt) {
    const rows = spec.rows || [{label: '', parts: spec.parts || []}], names = rows[0].parts.map(p => p[0]);
    const u = unitOf(figure), barH = (rows.length > 1 ? 28 : 40) * u, rowH = barH + 26 * u, {svg, width} = frame(figure, rows.length * rowH + 2);
    const flags = [].concat(spec.flag ?? []), toneOf = name => flags.includes(name) ? 'flagged' : spec.highlight === name ? 'lit' : '';
    figure.appendChild(svg);
    const labelW = rows.some(r => r.label) ? Math.min(width * 0.3, Math.max(...rows.map(r => measure(svg, r.label, 'label'))) + 12) : 0;
    // decimals: match a share quoted elsewhere. counts: true shows the counts instead, for small groups (3 of 8, not 38%).
    const pct = spec.counts ? null : v => (v * 100).toFixed(spec.decimals ?? 0) + '%';
    rows.forEach((r, i) => {
      const total = r.parts.reduce((t, p) => t + p[1], 0) || 1, x = scale(0, total, labelW, width), yy = i * rowH + 22 * u;
      if (r.label) text(svg, 0, yy + barH / 2 + 5 * u, r.label, {class: 'label'});
      let at = 0;
      r.parts.forEach(([name, v], k) => {
        const x0 = x(at), w = x(at + v) - x0, tone = toneOf(name) ? ' ' + toneOf(name) : '';
        const seg = el('rect', {x: x0, y: yy, width: Math.max(0, w - 2), height: barH, class: 'seg s' + Math.min(k, 4) + tone}, svg);
        const shown = pct ? pct(v / total) : fmt.short(v);
        el('title', {}, seg).textContent = name + ' ' + shown + (pct ? ' (' + fmt.exact(v) + ')' : '');
        if (w - 4 >= measure(svg, shown, 'value')) text(svg, x0, yy - 7 * u, shown, {class: 'value'});
        at += v;
      });
    });
    const legend = document.createElement('div');
    legend.className = 'chart-key parts';
    names.forEach((name, k) => {
      const s = document.createElement('span'); s.dataset.k = Math.min(k, 4);
      if (toneOf(name)) s.className = toneOf(name);
      const total = rows[0].parts.reduce((t, p) => t + p[1], 0) || 1;
      s.textContent = rows.length > 1 ? name : name + ' ' + (pct ? pct(rows[0].parts[k][1] / total) : fmt.short(rows[0].parts[k][1]));
      legend.appendChild(s);
    });
    figure.appendChild(legend);
    return [];
  }

  // Waterfall: from one total to another through the changes between. start: [label, value]; steps: [[label, change],
  // …]; end: the closing label. good: "up" (default) or "down" says which direction is good news, e.g. costs.
  function waterfall(figure, spec, fmt) {
    const [startLabel, startValue] = spec.start || ['Start', 0], steps = spec.steps || [];
    const rows = [{label: startLabel, from: 0, to: startValue, total: true}];
    let level = startValue;
    steps.forEach(([label, change]) => { rows.push({label, from: level, to: level + change, change}); level += change; });
    rows.push({label: spec.end || 'Total', from: 0, to: level, total: true});
    const u = unitOf(figure), rowH = 30 * u, {svg, width} = frame(figure, rows.length * rowH + 4 * u);
    figure.appendChild(svg);
    const valueOf = r => r.total ? fmt.short(r.to) : fmt.signed(r.change);
    const labelW = Math.min(width * 0.38, Math.max(...rows.map(r => measure(svg, r.label, 'label'))) + 12);
    const valueW = Math.max(...rows.map(r => measure(svg, valueOf(r), 'value'))) + 10;
    const levels = rows.flatMap(r => [r.from, r.to]), x = scale(Math.min(0, ...levels), Math.max(...levels) || 1, labelW, width - valueW);
    const goodUp = spec.good !== 'down';
    rows.forEach((r, i) => {
      const yy = i * rowH + 2 * u, a = Math.min(r.from, r.to), b = Math.max(r.from, r.to);
      text(svg, 0, yy + 19 * u, r.label, {class: 'label' + (r.total ? ' total' : '')});
      const tone = r.total ? ' total' : (r.change >= 0) === goodUp ? ' good' : ' bad';
      const bar = el('rect', {x: x(a), y: yy + 7 * u, width: Math.max(1, x(b) - x(a)), height: 16 * u, rx: 2, class: 'col' + tone}, svg);
      el('title', {}, bar).textContent = r.label + ' ' + (r.total ? fmt.exact(r.to) : (r.change < 0 ? '' : '+') + fmt.exact(r.change));
      text(svg, x(b) + 6 * u, yy + 19 * u, valueOf(r), {class: 'value'});
      if (i < rows.length - 1) el('line', {x1: x(r.to), x2: x(r.to), y1: yy + 23 * u, y2: yy + rowH + 7 * u, class: 'link'}, svg);
    });
    return [];
  }

  // Sparkline: a small trend with a faint area, no axes, and the latest point marked.
  function spark(node) {
    const values = (node.dataset.values || '').trim().split(/[\s,]+/).map(Number).filter(v => !Number.isNaN(v));
    node.querySelectorAll('svg').forEach(n => n.remove());
    if (values.length < 2) throw new Error('A sparkline needs at least two numbers in data-values.');
    const w = node.clientWidth || 80, h = node.clientHeight || 20, pad = 3;
    const lo = Math.min(...values), hi = Math.max(...values), x = scale(0, values.length - 1, pad, w - pad), y = scale(lo, hi === lo ? lo + 1 : hi, h - pad, pad);
    const svg = el('svg', {width: w, height: h, viewBox: `0 0 ${w} ${h}`, role: 'img', class: 'spark-svg', 'aria-label': node.getAttribute('aria-label') || 'Trend: ' + values.join(', ')}, node);
    const pts = values.map((v, i) => x(i).toFixed(1) + ' ' + y(v).toFixed(1));
    el('path', {d: 'M' + pts.join('L') + `L${x(values.length - 1).toFixed(1)} ${h}L${x(0).toFixed(1)} ${h}Z`, class: 'area'}, svg);
    el('path', {d: 'M' + pts.join('L'), class: 'line'}, svg);
    el('circle', {cx: x(values.length - 1), cy: y(values.at(-1)), r: 2.5, class: 'dot'}, svg);
  }

  // Dots: one dot per person (or item) for small counts, so "3 of 8" is seen, not computed. rows: [{label,
  // parts: [[name, count], …]}]; parts take the share colours in order; highlight / flag as in share. Up to about 40.
  function dots(figure, spec, fmt) {
    const rows = spec.rows || [], u0 = unitOf(figure), width0 = Math.max(240, figure.clientWidth);
    // Dots grow to use the width (up to 3×), leaving room for the counts after the longest row; text stays at type size.
    const most = Math.max(1, ...rows.map(row => row.parts.reduce((t, p) => t + p[1], 0)));
    const k = Math.max(1, Math.min(3, (width0 * 0.6) / (most * 22 * u0)));
    const r = 8 * u0 * k, step = 22 * u0 * k, perLine = Math.max(1, Math.floor((width0 - 8 * u0) / step)), top = 26 * u0;
    const totals = rows.map(row => row.parts.reduce((t, p) => t + p[1], 0));
    const besideOk = n => n % perLine && n % perLine < perLine - 6 / k;
    const heights = totals.map(n => top + Math.ceil(Math.max(n, 1) / perLine) * step + (besideOk(n) ? 0 : 22 * u0) + 12 * u0);
    const {svg, width} = frame(figure, heights.reduce((a, b) => a + b, 0));
    figure.appendChild(svg);
    const flags = [].concat(spec.flag ?? []), toneOf = name => flags.includes(name) ? ' flagged' : spec.highlight === name ? ' lit' : '';
    const names = [];
    let yy = 0;
    rows.forEach((row, i) => {
      text(svg, 0, yy + 16 * u0, row.label, {class: 'label'});
      let n = 0;
      row.parts.forEach(([name, count]) => {
        if (!names.includes(name)) names.push(name);
        for (let c = 0; c < count; c++, n++) {
          const dot = el('circle', {cx: r + (n % perLine) * step, cy: yy + top + r + Math.floor(n / perLine) * step, r, class: 'seg s' + Math.min(names.indexOf(name), 4) + toneOf(name)}, svg);
          el('title', {}, dot).textContent = name;
        }
      });
      const counts = row.parts.filter(p => p[1]).map(p => p[1] + ' ' + p[0].toLowerCase()).join(', ');
      const last = n % perLine, lines = Math.ceil(Math.max(n, 1) / perLine);
      const beside = besideOk(n) && last * step + 8 * u0 + measure(svg, counts, 'value') <= width;
      if (beside) text(svg, last * step + 8 * u0, yy + top + (lines - 1) * step + r + 4.5 * u0, counts, {class: 'value'});
      else text(svg, 0, yy + top + lines * step + 14 * u0, counts, {class: 'value'});
      yy += heights[i];
    });
    const legend = document.createElement('div');
    legend.className = 'chart-key parts';
    names.forEach((name, n) => { const s = document.createElement('span'); s.dataset.k = Math.min(n, 4); const t = toneOf(name).trim(); if (t) s.className = t; s.textContent = name; legend.appendChild(s); });
    figure.appendChild(legend);
    return [];
  }

  const TYPES = {line, columns, bars, bullet, share, waterfall, dots};

  function draw(figure) {
    const source = figure.querySelector('script[type="application/json"]');
    if (!source) return;
    let spec;
    try { spec = JSON.parse(source.textContent); } catch (e) { throw new Error('Chart data is not valid JSON: ' + e.message); }
    const kind = TYPES[spec.type];
    if (!kind) throw new Error('Unknown chart type "' + spec.type + '"; use line, columns, bars, bullet, share, waterfall or dots.');
    figure.querySelectorAll('.chart-svg, .chart-key').forEach(n => n.remove());
    const fmt = formatter(spec.format || {});
    const caption = figure.querySelector('figcaption');
    const key = kind(figure, spec, fmt);
    const svg = figure.querySelector('.chart-svg');
    svg.classList.add(spec.type);
    svg.setAttribute('aria-label', (caption ? caption.textContent.trim() + '. ' : '') + (spec.summary || ''));
    if (caption) figure.appendChild(caption);
    if (key.length) {
      const legend = document.createElement('div');
      legend.className = 'chart-key';
      key.forEach(k => { const s = document.createElement('span'); s.className = k.bar ? 'swatch' + (k.prev ? ' prev' : '') : k.compare ? 'compare' : 's' + (k.k ?? 0); s.textContent = k.name; legend.appendChild(s); });
      figure.insertBefore(legend, svg);
    }
  }

  const figures = [...document.querySelectorAll('figure.chart')];
  // A chart that can't be drawn says so in place, and the error still reaches the console and the checker.
  const drawAll = () => {
    figures.forEach(figure => {
      try { draw(figure); } catch (e) {
        figure.querySelectorAll('.chart-svg, .chart-key, .chart-error').forEach(n => n.remove());
        const note = document.createElement('p'); note.className = 'chart-error'; note.textContent = 'This chart could not be drawn. ' + e.message;
        figure.insertBefore(note, figure.querySelector('figcaption'));
        setTimeout(() => { throw e; });
      }
    });
    document.querySelectorAll('.spark').forEach(node => {
      try { spark(node); } catch (e) { node.classList.add('chart-error'); node.textContent = '—'; node.title = e.message; setTimeout(() => { throw e; }); }
    });
  };
  // Pages that change their data (sliders, toggles) rewrite the JSON and call AmbulandoCharts.draw(figure).
  window.AmbulandoCharts = {draw: figure => { if (figure && !figures.includes(figure)) figures.push(figure); drawAll(); }};   // sparks: draw()
  // Every redraw runs as its own task. Drawing changes the page's height, and a draw that lands while the
  // ResizeObserver is delivering (fonts.ready resolves as a microtask, which can run then) raises a loop error.
  // A timer, not requestAnimationFrame: frames off screen get no animation frames, so charts there never drew.
  let width = 0, pending = 0;
  const schedule = () => { pending ||= setTimeout(() => { pending = 0; width = document.body.clientWidth; drawAll(); }); };
  new ResizeObserver(() => { if (document.body.clientWidth !== width) schedule(); }).observe(document.body);   // width changes only
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(schedule);
})();
