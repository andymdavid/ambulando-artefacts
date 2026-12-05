#!/usr/bin/env python3
"""Put the Ambulando kit into an artefact, so it is never pasted by hand.

Write the page with an empty kit block in <head>:

    <style>/*@kit*/</style>          Geist and the components (most artefacts)
    <style>/*@kit-mono*/</style>     also Geist Mono, for code, IDs and keys

then run:

    python3 scripts/assemble.py draft.html artefact.html

Charts (<figure class="chart"> with its data in a <script type="application/json">) and sparklines
(<span class="spark" data-values="…">) get the kit's chart script added before </body>. The output is the self-contained artefact to check and save. Standard library only.
"""
import re
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent / 'kit'
MARKERS = {'/*@kit-mono*/': 'kit-mono.css', '/*@kit*/': 'kit.css'}


def assemble(html: str) -> str:
    if re.search(r'/\*\s*Ambulando artefact kit \d', html):
        raise SystemExit('This page already contains the kit. Assemble from the draft, not from an assembled artefact.')
    found = [m for m in MARKERS if m in html]
    if not found:
        raise SystemExit('No kit block found. Add <style>/*@kit*/</style> (or /*@kit-mono*/) inside <head>.')
    if len(found) > 1 or html.count(found[0]) > 1:
        raise SystemExit('Use exactly one kit block: /*@kit*/ or /*@kit-mono*/, once.')
    marker = found[0]
    has_charts = re.search(r'<(figure|span)\b[^>]*class\s*=\s*["\'][^"\']*\b(chart|spark)\b', html, re.I)   # in the draft, not the kit
    html = html.replace(marker, (KIT / MARKERS[marker]).read_text(encoding='utf-8'), 1)
    if has_charts:
        script = '<script>\n' + (KIT / 'charts.js').read_text(encoding='utf-8') + '</script>\n'
        html = re.sub(r'</body>', lambda m: script + m.group(0), html, count=1, flags=re.I) if re.search(r'</body>', html, re.I) else html + script
    return html


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    out = assemble(source.read_text(encoding='utf-8'))
    target.write_text(out, encoding='utf-8')
    print(f'{target}: {len(out.encode()) / 1024:.0f}KB')


if __name__ == '__main__':
    main()
