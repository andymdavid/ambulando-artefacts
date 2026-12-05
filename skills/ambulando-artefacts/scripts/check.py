#!/usr/bin/env python3
"""Check an assembled artefact before saving it.

    python3 scripts/check.py artefact.html [--shots DIR] [--json] [--static] [--engine webkit|chrome]

--shots DIR saves screenshots a screen at a time (the page at 980 and 420, light and dark; a deck slide by slide at
980, plus its reading view at 420). Look at them: the checks catch mistakes, not whether the page reads well.

Two kinds of finding:
  BLOCKING  the artefact would break in Ambulando (a resource it can't load, or too large). Fix, then save.
  WARNING   it works but falls short of the house style. Fix what you can, check again, and after two rounds save
            anyway and mention what is left. A warning never stops a save.

Quick text checks always run. The page is then rendered at 420px (the thread panel) and 980px, light and dark, under
the app's sandbox policy, in the first engine available:
  1. WebKit through Playwright (pip install playwright && python3 -m playwright install webkit). Ambulando shows
     artefacts in WebKit (WKWebView), so this is the closest to what people see.
  2. An installed Chrome, Chromium or Edge (the web app's most common engine).
Without either, the render checks are skipped and the report says so. Exit code 2 means blocking findings, otherwise
0. Standard library only; Playwright is optional.

What it checks. Text: size, anything loaded from a URL, network calls, storage, forms, the kit's presence, own CSS,
inline styles, title, language, viewport. Rendered: script errors, the font loading, sideways scrolling, clipped
boxes, text spilling out of tiles, panels, callouts, tags and slide blocks, content past a slide's edge, charts that
failed or never drew, contrast, text under 12px, heading order, line length, and the generated-page tells (a label
above a heading, side bars, gradient text, spaced capitals, emoji, dot-joined lines, fonts outside the kit).
Not checked: whether the right chart or template was chosen, whether numbers agree, whether the copy is good.
"""
import html as htmlmod
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WARN_BYTES = 1 * 1024 * 1024
BLOCK_BYTES = 5 * 1024 * 1024
WIDTHS = (420, 980)
THEMES = ('light', 'dark')

# The policy Ambulando puts on every HTML artefact (ToolboxViews.swift), so the render behaves as in the app.
CSP = ("default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src data: blob:; font-src data:; "
       "connect-src 'none'; media-src data: blob:; frame-src 'none'; child-src 'none'; object-src 'none'; "
       "form-action 'none'; base-uri 'none'")

INLINE = re.compile(r'^\s*(data:|blob:|#|$)', re.I)


def finding(level, rule, message, where=''):
    return {'level': level, 'rule': rule, 'message': message, 'where': where}


# ---------------------------------------------------------------------------------------------- static checks

def static_checks(text: str, size: int) -> list:
    out = []
    if size > BLOCK_BYTES:
        out.append(finding('block', 'too-large', f'{size / 1048576:.1f}MB; the limit is {BLOCK_BYTES // 1048576}MB. '
                           'Shrink or remove embedded images.'))
    elif size > WARN_BYTES:
        out.append(finding('warn', 'large', f'{size / 1048576:.1f}MB. Over 1MB is slow to open on a phone; '
                           'compress embedded images.'))

    # Anything loaded from a URL fails in the sandbox: resources must be inline (data: URLs) or not there.
    resource_attrs = [
        (r'<(?:img|script|iframe|video|audio|source|track|embed|input)\b[^>]*?\ssrc\s*=\s*["\']?([^"\'\s>]+)', 'src'),
        (r'<link\b[^>]*?\shref\s*=\s*["\']?([^"\'\s>]+)', 'link'),
        (r'\ssrcset\s*=\s*["\']([^"\']+)', 'srcset'),
        (r'<object\b[^>]*?\sdata\s*=\s*["\']?([^"\'\s>]+)', 'object'),
        (r'url\(\s*["\']?([^"\')\s]+)', 'url()'),
        (r'@import\s+(?:url\()?\s*["\']?([^"\');\s]+)', '@import'),
    ]
    for pattern, kind in resource_attrs:
        for match in re.finditer(pattern, text, re.I):
            value = match.group(1)
            if kind == 'srcset':
                if all(INLINE.match(part.strip()) for part in value.split(',')):
                    continue
            elif INLINE.match(value):
                continue
            out.append(finding('block', 'network-resource', f'{kind} loads "{value[:80]}", which the sandbox blocks. '
                               'Inline it as a data: URL or remove it.'))
    for api in ('fetch(', 'XMLHttpRequest', 'WebSocket', 'EventSource', 'navigator.sendBeacon'):
        if api in text:
            out.append(finding('warn', 'network-call', f'{api.rstrip("(")} is blocked in the sandbox; the page must work '
                               'with the data it carries.'))
    if re.search(r'\b(localStorage|sessionStorage|indexedDB)\b', text):
        out.append(finding('warn', 'storage', 'Browser storage is not kept between openings. Say "changes aren\'t saved" '
                           'in the page instead of relying on it.'))
    if re.search(r'<form\b', text, re.I):
        out.append(finding('warn', 'form', 'Form submission is blocked. Use inputs with script, outside a <form>.'))
    for match in re.finditer(r'<a\b[^>]*?\shref\s*=\s*["\'](https?:[^"\']+)', text, re.I):
        out.append(finding('warn', 'external-link', f'Links can\'t be followed from an artefact: {match.group(1)[:60]}. '
                           'Give the address as text, or list it under Sources.'))
        break

    if not re.search(r'/\*\s*Ambulando artefact kit \d', text):
        out.append(finding('warn', 'no-kit', 'The kit is missing. Write the draft with <style>/*@kit*/</style> and run '
                           'scripts/assemble.py.'))
    # Your own CSS and SVG are welcome; colours in them come from the kit's tokens, so they follow light and dark.
    own = [b for b in re.findall(r'<style\b[^>]*>(.*?)</style>', text, re.I | re.S) if 'Ambulando artefact kit' not in b]
    own += re.findall(r'\sstyle\s*=\s*"([^"]*)"', text, re.I) + re.findall(r"\sstyle\s*=\s*'([^']*)'", text, re.I)
    own += re.findall(r'\s(?:fill|stroke|stop-color|color)\s*=\s*["\']([^"\']*)["\']', re.sub(r'<script\b.*?</script>', '', text, flags=re.I | re.S), re.I)
    literal = re.compile(r'#[0-9a-f]{3,8}\b|\b(?:rgba?|hsla?|oklch|lab)\(', re.I)
    hard = sum(len(literal.findall(re.sub(r'var\([^()]*(?:\([^()]*\))?[^()]*\)', '', chunk))) for chunk in own)   # fallbacks inside var() are fine
    if hard:
        out.append(finding('warn', 'hard-coded-colour', f'{hard} colour(s) written as literals in your own CSS or SVG. Use the kit\'s '
                           'tokens (var(--data), var(--fg), …; see references/system.md) so they work in light and dark.'))
    if not re.search(r'<title>\s*\S', text, re.I):
        out.append(finding('warn', 'no-title', 'Add a <title>: it names the artefact in the app.'))
    if not re.search(r'<html\b[^>]*\slang\s*=', text, re.I):
        out.append(finding('warn', 'no-lang', 'Add lang="en" (or the page\'s language) to <html>.'))
    if not re.search(r'<meta\b[^>]*name\s*=\s*["\']viewport', text, re.I):
        out.append(finding('warn', 'no-viewport', 'Add <meta name="viewport" content="width=device-width,initial-scale=1">.'))
    return out


# ---------------------------------------------------------------------------------------------- render checks

# Runs in the harness page against each frame's document. Returns findings as {rule, message, where}.
FRAME_CHECKS = r"""
function frameChecks(w, d) {
  const out = [], seen = {};
  const add = (rule, message, el) => {
    const key = rule + '|' + message;
    seen[key] = (seen[key] || 0) + 1;
    if (seen[key] === 1) out.push({rule, message, where: el ? describe(el) : ''});
  };
  const describe = el => {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    else if (typeof el.className === 'string' && el.className.trim()) s += '.' + el.className.trim().split(/\s+/).join('.');
    const t = (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    return t ? s + ' "' + t + '"' : s;
  };
  const cs = el => w.getComputedStyle(el);
  const px = v => parseFloat(v) || 0;
  const visible = el => { const r = el.getBoundingClientRect(); const s = cs(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && px(s.opacity) > 0.05; };
  const inSlide = el => !!el.closest('.slide');

  (w.__errs || []).forEach(m => add('script-error', 'Script error: ' + m));
  if (!d.fonts.check('16px Geist')) add('font', 'Geist did not load; text is falling back to the system font.');

  // Horizontal overflow outside a scroll container.
  const vw = d.documentElement.clientWidth;
  if (d.documentElement.scrollWidth > vw + 1) {
    const clips = el => { for (let a = el.parentElement; a && a !== d.body; a = a.parentElement) { if (/(auto|scroll|hidden|clip)/.test(cs(a).overflowX)) return true; } return false; };
    const wide = [...d.body.querySelectorAll('*')].filter(el => el.getBoundingClientRect().right > vw + 1 && !clips(el));
    const outer = wide.filter(el => !wide.includes(el.parentElement));
    outer.slice(0, 3).forEach(el => add('overflow', 'Wider than the window (' + Math.round(el.getBoundingClientRect().right) + 'px of ' + vw + 'px); it scrolls sideways or is cut off. Wrap tables in .table-wrap, let text wrap.', el));
  }

  // Charts that did not draw (bad data, unknown type, or no chart script).
  d.querySelectorAll('figure.chart').forEach(f => {
    const error = f.querySelector('.chart-error');
    if (error) add('chart-failed', error.textContent, f);
    else if (!f.querySelector('svg')) add('chart-failed', 'This chart did not draw. Assemble the draft with scripts/assemble.py so the chart script is included.', f);
  });
  // Chart labels the chart had to shorten ("Joined or created …"): shorten them yourself, or give the chart room.
  d.querySelectorAll('.chart-svg text').forEach(t => { if (t.textContent.endsWith('…')) add('label-cut', 'A chart label is cut short: "' + t.textContent + '". Use a shorter label.', t); });
  d.querySelectorAll('.spark').forEach(n => {
    if (n.classList.contains('chart-error')) add('chart-failed', 'Sparkline: ' + (n.title || 'could not be drawn.'), n);
    else if (!n.querySelector('svg')) add('chart-failed', 'This sparkline did not draw. Assemble the draft with scripts/assemble.py so the chart script is included.', n);
  });

  // Text that spills out of its box (a tile, panel, callout, tag or proportional block), on the page or a slide.
  d.querySelectorAll('.versus .block, .stat, .panel, .callout, .tag').forEach(box => {
    const br = box.getBoundingClientRect();
    if (!br.width) return;
    const spill = [...box.querySelectorAll('*')].find(el => !(el.closest('.table-wrap, pre') && box.contains(el.closest('.table-wrap, pre'))) && el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim()) &&
      (r => r.width && (r.right > br.right + 1 || r.bottom > br.bottom + 1 || r.left < br.left - 1))(el.getBoundingClientRect()));
    if (spill) add('text-spill', 'Text runs out of its box. Shorten it, or give it room (on a slide, .short sets a value beside its block).', spill);
  });

  // Slides: content must stay inside the 1920x1080 stage.
  d.querySelectorAll('.slide').forEach((slide, i) => {
    const sr = slide.getBoundingClientRect();
    const over = [...slide.querySelectorAll('*')].find(el => { const r = el.getBoundingClientRect(); return r.width && (r.bottom > sr.bottom + 1 || r.right > sr.right + 1); });
    if (over) add('slide-overflow', 'Slide ' + (i + 1) + ' has content past its edge. Split it into two slides.', over);
    else if (slide.offsetWidth === 1920) {   // on the stage: content stays inside the slide's padding
      const k = sr.width / 1920, ps = cs(slide), right = sr.right - px(ps.paddingRight) * k + 2, bottom = sr.bottom - px(ps.paddingBottom) * k + 2;
      const intoMargin = [...slide.querySelectorAll('*')].find(el => !el.closest('.notes') && (r => r.width && (r.right > right || r.bottom > bottom))(el.getBoundingClientRect()));
      if (intoMargin) add('slide-margin', 'Slide ' + (i + 1) + ' has content running into its margin. Make it smaller or split the slide.', intoMargin);
    }
  });

  // Clipped boxes (text cut off by overflow: hidden).
  d.body.querySelectorAll('*').forEach(el => {
    if (el.matches('.bar, .slide, .stage, .deck') || el.closest('.slide')) return;
    const s = cs(el);
    if (/(hidden|clip)/.test(s.overflowX + s.overflowY) && s.textOverflow !== 'ellipsis' &&
        (el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 2) && el.textContent.trim()) add('clipped', 'Content is cut off inside this box.', el);
  });

  // Text: contrast, size, and the generated-UI tells.
  const parse = c => {
    let m = c.match(/rgba?\(([^)]+)\)/);
    if (m) { const p = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; }
    m = c.match(/color\(srgb\s+([^)]+)\)/);
    if (m) { const p = m[1].split(/[\s\/]+/).filter(Boolean).map(Number); return [p[0] * 255, p[1] * 255, p[2] * 255, p.length > 3 ? p[3] : 1]; }
    return null;
  };
  const blend = (top, under) => { const a = top[3]; return [0, 1, 2].map(i => top[i] * a + under[i] * (1 - a)).concat(1); };
  const background = el => {
    const layers = [];
    for (let a = el; a; a = a.parentElement) {
      const s = cs(a);
      if (s.backgroundImage && s.backgroundImage !== 'none') return null;
      const c = parse(s.backgroundColor);
      if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) break; }
    }
    let base = [255, 255, 255, 1];
    for (let i = layers.length - 1; i >= 0; i--) base = blend(layers[i], base);
    return base;
  };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const hex = c => '#' + c.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('').toUpperCase();

  // Name colours by the kit token that produces them, so a warning says which token to change.
  const tokenNames = {};
  ['--bg','--surface','--fill','--raised','--fg','--fg-2','--muted','--faint','--border','--border-strong','--primary','--link','--accent-bg','--accent-fg',
   '--ok','--ok-bg','--warn','--warn-bg','--attn','--risk','--risk-bg','--info','--info-bg','--data','--data-soft','--data-line','--line-2','--line-3',
   '--quiet','--field','--ink','--on-ink','--on-ink-2','--block','--on-block','--on-block-2'].forEach(t => {
    const probe = d.createElement('i'); probe.style.color = 'var(' + t + ')'; d.body.appendChild(probe);
    const c = parse(cs(probe).color); probe.remove(); if (c) tokenNames[hex(c)] ??= t;
  });
  const named = h => tokenNames[h] ? h + ' ' + tokenNames[h] : h;
  const walker = d.createTreeWalker(d.body, NodeFilter.SHOW_TEXT, {acceptNode: n => n.textContent.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT});
  const checked = new Set();
  let dotted = 0;
  for (let n; (n = walker.nextNode());) {
    const el = n.parentElement;
    if (!el || checked.has(el) || el.closest('script, style, [hidden], :disabled') || !visible(el)) continue;
    checked.add(el);
    const s = cs(el), size = px(s.fontSize), weight = parseInt(s.fontWeight) || 400;
    const fg = parse(s.color), bg = background(el);
    if (fg && bg) {
      const r = ratio(blend(fg, bg), bg), large = size >= 24 || (size >= 18.66 && weight >= 700);
      if (r < (large ? 3 : 4.5)) add('low-contrast', r.toFixed(1) + ':1 for ' + Math.round(size) + 'px text (' + named(hex(blend(fg, bg))) + ' on ' + named(hex(bg)) + '); needs ' + (large ? '3' : '4.5') + ':1.', el);
    }
    if (!inSlide(el) && size < 12) add('tiny-text', Math.round(size) + 'px text; 12px is the smallest the kit uses.', el);
    if (s.textTransform === 'uppercase' && px(s.letterSpacing) > 0.05 * size && n.textContent.trim().length < 40) add('tracked-caps', 'Small spaced capitals as a label are a generated-page tell. Use sentence case.', el);
    if (/\p{Extended_Pictographic}/u.test(n.textContent)) add('emoji', 'Emoji used in the page. Use words, or the kit\'s tags.', el);
    if ((n.textContent.match(/ · /g) || []).length >= 2) dotted++;
  }
  if (dotted) add('dot-joined', dotted + ' line(s) of items joined with " · ". Use a labelled list (<dl class="meta">) or separate lines.');

  // A small label sitting directly above a heading.
  d.querySelectorAll('h1, h2').forEach(h => {
    const prev = h.previousElementSibling;
    if (prev && visible(prev) && !prev.matches('.run') && prev.textContent.trim().length < 60 && px(cs(prev).fontSize) <= 0.6 * px(cs(h).fontSize) && !/^(H\d|UL|OL|TABLE|FIGURE|IMG|SVG)$/.test(prev.tagName)) add('label-above-heading', 'A small label directly above a heading. Let the heading stand alone; put context in the meta line under it.', prev);
  });

  // Boxes with a bar down one side; gradient text; fonts outside the kit.
  d.body.querySelectorAll('*').forEach(el => {
    const s = cs(el);
    const sides = [px(s.borderTopWidth), px(s.borderRightWidth), px(s.borderBottomWidth), px(s.borderLeftWidth)];
    const thick = sides.filter(v => v >= 2).length, thin = sides.filter(v => v > 0 && v < 2).length;
    if (thick === 1 && thin === 0 && (sides[1] >= 2 || sides[3] >= 2) && el.textContent.trim()) add('side-bar', 'A bar down one side of a box. Use .callout (a full tint) instead.', el);
    if ((s.backgroundClip === 'text' || s.webkitBackgroundClip === 'text')) add('gradient-text', 'Gradient text. Use weight or size for emphasis.', el);
    const family = s.fontFamily.split(',')[0].replace(/["']/g, '').trim();
    if (el.childNodes.length && [...el.childNodes].some(c => c.nodeType === 3 && c.textContent.trim()) && !/^(Geist|Geist Mono)$/.test(family)) add('off-kit-font', 'Text set in ' + family + ', not Geist.', el);
  });

  // Heading order.
  let last = 0;
  const hs = [...d.querySelectorAll('h1, h2, h3, h4')];
  if (d.querySelectorAll('h1').length > 1 && !d.querySelector('.slide')) add('headings', 'More than one h1. A page has one title.');
  hs.forEach(h => { const level = +h.tagName[1]; if (last && level > last + 1) add('headings', 'Heading skips from h' + last + ' to h' + level + '.', h); last = level; });

  // Measure: body text much wider than ~80 characters is hard to read.
  d.querySelectorAll('p, li').forEach(p => {
    if (inSlide(p) || !visible(p) || p.textContent.length < 120) return;
    const chars = p.clientWidth / (px(cs(p).fontSize) * 0.5);
    if (chars > 95) add('line-length', 'Lines run to about ' + Math.round(chars) + ' characters; keep body text under ~80.', p);
  });
  return out;
}
"""

HARNESS = """<!doctype html><html><head><meta charset="utf-8"></head><body><pre id="result"></pre>
<script>
const SOURCE = __SOURCE__, FRAMES = __FRAMES__, CSP = __CSP__;
__CHECKS__
const results = [];
let pending = FRAMES.length;
function done() { document.getElementById('result').textContent = JSON.stringify(results); }
FRAMES.forEach(([width, theme]) => {
  const f = document.createElement('iframe');
  f.style.cssText = 'width:' + width + 'px;height:900px;border:0;display:block';
  let src = SOURCE.replace(/<html\\b/i, '<html data-theme="' + theme + '"');
  const head = '<meta http-equiv="Content-Security-Policy" content="' + CSP + '"><script>window.__errs=[];addEventListener("error",e=>__errs.push(e.message))<\\/script>';
  src = /<head[^>]*>/i.test(src) ? src.replace(/<head[^>]*>/i, m => m + head) : head + src;
  f.addEventListener('load', () => {
    const w = f.contentWindow, d = f.contentDocument;
    d.fonts.ready.then(() => setTimeout(() => {
      let found;
      try { found = frameChecks(w, d); } catch (e) { found = [{rule: 'checker', message: 'The render check failed: ' + e.message, where: ''}]; }
      results.push({width, theme, findings: found});
      if (--pending === 0) done();
    }, 300));
  });
  f.srcdoc = src;
  document.body.appendChild(f);
});
</script></body></html>"""


def find_browser():
    candidates = [os.environ.get('CHROME_PATH', ''),
                  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
                  '/Applications/Chromium.app/Contents/MacOS/Chromium',
                  '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge']
    candidates += [shutil.which(n) or '' for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge')]
    return next((c for c in candidates if c and Path(c).exists()), None)


def harness_page(text: str) -> str:
    frames = [[w, t] for w in WIDTHS for t in THEMES]
    return (HARNESS.replace('__SOURCE__', json.dumps(text).replace('</', '<\\/')).replace('__FRAMES__', json.dumps(frames))
            .replace('__CSP__', json.dumps(CSP)).replace('__CHECKS__', FRAME_CHECKS))


def webkit_available() -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return False
    try:
        with sync_playwright() as pw:
            return Path(pw.webkit.executable_path).exists()
    except Exception:
        return False


def run_webkit(page: str):
    """The harness's result JSON, rendered in Playwright's WebKit; None if it produced none."""
    from playwright.sync_api import sync_playwright
    with tempfile.TemporaryDirectory() as tmp:
        harness = Path(tmp) / 'harness.html'
        harness.write_text(page, encoding='utf-8')
        with sync_playwright() as pw:
            browser = pw.webkit.launch()
            try:
                tab = browser.new_page(viewport={'width': 1500, 'height': 1000})
                tab.goto(harness.as_uri())
                tab.wait_for_function("document.getElementById('result').textContent.length > 0", timeout=30000)
                return tab.text_content('#result')
            except Exception:
                return None
            finally:
                browser.close()


def run_chrome(page: str, browser: str):
    """The harness's result JSON, rendered in headless Chrome; None if it produced none."""
    with tempfile.TemporaryDirectory() as tmp:
        harness = Path(tmp) / 'harness.html'
        harness.write_text(page, encoding='utf-8')
        command = [browser, '--headless=new', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
                   f'--user-data-dir={tmp}/profile', '--window-size=1500,1000', '--virtual-time-budget=10000',
                   '--dump-dom', harness.as_uri()]
        try:
            dom = subprocess.run(command, capture_output=True, text=True, timeout=60).stdout
        except subprocess.TimeoutExpired:
            return None
    match = re.search(r'<pre id="result">(.*?)</pre>', dom, re.S)
    return htmlmod.unescape(match.group(1)) if match and match.group(1).strip() else None


def choose_engine(preferred: str = ''):
    """('webkit', None), ('chrome', path) or (None, None)."""
    chrome = find_browser()
    if preferred == 'chrome':
        return ('chrome', chrome) if chrome else (None, None)
    if webkit_available():
        return 'webkit', None
    if preferred == 'webkit':
        return None, None
    return ('chrome', chrome) if chrome else (None, None)


def render_checks(text: str, engine: str, browser: str = None) -> list:
    page = harness_page(text)
    result = run_webkit(page) if engine == 'webkit' else run_chrome(page, browser)
    if not result:
        return [finding('warn', 'render-skipped', f'{engine} returned no result; render checks skipped.')]
    out = []
    for frame in json.loads(result):
        for f in frame['findings']:
            out.append(finding('warn', f['rule'], f['message'], f['where']) | {'frame': f"{frame['width']} {frame['theme']}"})
    return merge_frames(out)


def merge_frames(findings: list) -> list:
    """The same finding in several frames is reported once, naming the frames."""
    merged = {}
    for f in findings:
        key = (f['rule'], f['message'], f['where'])
        if key in merged:
            merged[key]['frame'] += ', ' + f['frame']
        else:
            merged[key] = dict(f)
    out = list(merged.values())
    every = {f'{w} {t}' for w in WIDTHS for t in THEMES}
    for f in out:
        if set(f['frame'].split(', ')) == every:
            f['frame'] = 'all'
    return out


def screenshots(path: Path, out: Path) -> list:
    """PNG files of the artefact as people see it, a screen at a time so each is readable: the page at 980 and 420, light
    and dark (a deck slide by slide at 980, and its reading view at 420). WebKit through Playwright only."""
    from playwright.sync_api import sync_playwright
    out.mkdir(parents=True, exist_ok=True)
    saved = []
    with sync_playwright() as pw:
        browser = pw.webkit.launch()
        try:
            for width, height, scheme in [(980, 800, 'light'), (980, 800, 'dark'), (420, 860, 'light'), (420, 860, 'dark')]:
                tab = browser.new_page(viewport={'width': width, 'height': height}, color_scheme=scheme)
                tab.goto(path.resolve().as_uri())
                tab.wait_for_timeout(600)
                slides = tab.evaluate("document.querySelectorAll('.deck .slide').length")
                if slides and width > 640:
                    for i in range(slides):
                        f = out / f'{path.stem}-{width}-{scheme}-slide{i + 1}.png'
                        tab.screenshot(path=str(f)); saved.append(f)
                        tab.keyboard.press('ArrowRight'); tab.wait_for_timeout(250)
                else:
                    total = tab.evaluate('document.documentElement.scrollHeight')
                    for n, top in enumerate(range(0, total, height - 60), 1):   # screens overlap a little
                        f = out / f'{path.stem}-{width}-{scheme}-{n}.png'
                        tab.screenshot(path=str(f), clip={'x': 0, 'y': top, 'width': width, 'height': min(height, total - top)}, full_page=True)
                        saved.append(f)
                tab.close()
        finally:
            browser.close()
    return saved


def main() -> None:
    args = [a for i, a in enumerate(sys.argv[1:], 1) if not a.startswith('--') and sys.argv[i - 1] not in ('--engine', '--shots')]
    if len(args) != 1:
        raise SystemExit(__doc__)
    path = Path(args[0])
    data = path.read_bytes()
    text = data.decode('utf-8', errors='replace')
    findings = static_checks(text, len(data))
    preferred = sys.argv[sys.argv.index('--engine') + 1] if '--engine' in sys.argv[:-1] else ''
    engine, browser = (None, None) if '--static' in sys.argv else choose_engine(preferred)
    rendered = False
    if engine:   # render even with blocking findings, so one round can fix everything
        findings += render_checks(text, engine, browser)
        rendered = not any(f['rule'] == 'render-skipped' for f in findings)
    blocking = [f for f in findings if f['level'] == 'block']
    warnings = [f for f in findings if f['level'] == 'warn']

    shots = []
    if '--shots' in sys.argv[:-1]:
        try:
            shots = screenshots(path, Path(sys.argv[sys.argv.index('--shots') + 1]))
        except Exception as e:   # no Playwright WebKit: say so, never fail the check
            findings.append(finding('warn', 'shots-skipped', f'Screenshots need Playwright WebKit ({type(e).__name__}).'))
            warnings = [f for f in findings if f['level'] == 'warn']

    if '--json' in sys.argv:
        print(json.dumps({'file': str(path), 'bytes': len(data), 'rendered': rendered, 'engine': engine if rendered else None,
                          'blocking': blocking, 'warnings': warnings, 'screenshots': [str(f) for f in shots]}, indent=2))
    else:
        print(f'{path}  {len(data) / 1024:.0f}KB')
        if blocking:
            print('\nBLOCKING: fix these before saving')
            for f in blocking:
                print(f"  {f['rule']}: {f['message']}")
        if warnings:
            print('\nWARNINGS: fix what you can; after two rounds, save anyway')
            for f in warnings:
                where = f" [{f['frame']}]" if f.get('frame') else ''
                print(f"  {f['rule']}{where}: {f['message']}" + (f"\n      at {f['where']}" if f['where'] else ''))
        if not blocking and not warnings:
            print('No findings.')
        if shots:
            print(f'\nScreenshots ({len(shots)}): look at each before saving.\n  ' + '\n  '.join(map(str, shots)))
        if rendered:
            name = 'WebKit (Playwright)' if engine == 'webkit' else 'Chrome'
            print(f'\nRendered in {name} at {" and ".join(map(str, WIDTHS))}px, light and dark.')
        else:
            reason = '' if engine or '--static' in sys.argv else ': no Playwright WebKit and no Chrome, Chromium or Edge found'
            print('\nRender checks skipped' + reason + '. Text checks only.')
    sys.exit(2 if blocking else 0)


if __name__ == '__main__':
    main()
