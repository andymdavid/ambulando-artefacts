"""The checker finds what it should on a generic page and nothing on the examples, in each engine it can find.

    .venv/bin/python -m unittest discover tests      (rebuild the examples first: .venv/bin/python kit/build.py)
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECK = ROOT / 'skills' / 'ambulando-artefacts' / 'scripts' / 'check.py'
sys.path.insert(0, str(CHECK.parent))
import check  # noqa: E402

ENGINES = [e for e in ('webkit', 'chrome') if check.choose_engine(e)[0] == e]
RENDER_RULES = {'overflow', 'low-contrast', 'tiny-text', 'tracked-caps', 'emoji', 'dot-joined', 'label-above-heading',
                'off-kit-font', 'gradient-text', 'side-bar', 'headings'}


def run(path, *flags):
    result = subprocess.run([sys.executable, str(CHECK), str(path), '--json', *flags], capture_output=True, text=True, timeout=120)
    return result.returncode, json.loads(result.stdout)


class StockAIPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.code, cls.report = run(ROOT / 'tests' / 'fixtures' / 'stock-ai.html', '--static')
        cls.blocking = {f['rule'] for f in cls.report['blocking']}
        cls.warnings = {f['rule'] for f in cls.report['warnings']}

    def test_network_resources_block(self):
        self.assertEqual(self.code, 2)
        self.assertEqual(self.blocking, {'network-resource'})
        self.assertEqual(len(self.report['blocking']), 2)

    def test_static_warnings(self):
        self.assertLessEqual({'network-call', 'no-kit', 'no-title', 'no-lang', 'no-viewport'}, self.warnings)

    @unittest.skipUnless(ENGINES, 'no engine to render with')
    def test_render_warnings(self):
        for engine in ENGINES:
            with self.subTest(engine):
                code, report = run(ROOT / 'tests' / 'fixtures' / 'stock-ai.html', '--engine', engine)
                self.assertEqual(report['engine'], engine)
                self.assertLessEqual(RENDER_RULES, {f['rule'] for f in report['warnings']})


class BrokenChart(unittest.TestCase):
    @unittest.skipUnless(ENGINES, 'no engine to render with')
    def test_failed_charts_are_reported(self):
        sys.path.insert(0, str(CHECK.parent))
        import assemble
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / 'broken.html'
            page.write_text(assemble.assemble((ROOT / 'tests' / 'fixtures' / 'broken-chart.src.html').read_text()))
            code, report = run(page)
        failed = [f for f in report['warnings'] if f['rule'] == 'chart-failed']
        self.assertEqual(code, 0)
        self.assertEqual(len(failed), 2, report['warnings'])
        self.assertTrue(any('Unknown chart type' in f['message'] for f in failed))



class Spill(unittest.TestCase):
    @unittest.skipUnless(ENGINES, 'no engine to render with')
    def test_text_out_of_its_block_is_reported(self):
        sys.path.insert(0, str(CHECK.parent))
        import assemble
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / 'spill.html'
            page.write_text(assemble.assemble((ROOT / 'tests' / 'fixtures' / 'deck-spill.src.html').read_text()))
            code, report = run(page)
        rules = {f['rule'] for f in report['warnings']}
        self.assertIn('text-spill', rules, report['warnings'])

class Examples(unittest.TestCase):
    def test_examples_are_clean(self):
        for engine in ENGINES or ['']:
            for name in sorted(p.stem for p in (ROOT / 'examples').glob('*.html')):   # every example
                with self.subTest(engine=engine, example=name):
                    code, report = run(ROOT / 'examples' / f'{name}.html', *(['--engine', engine] if engine else ['--static']))
                    self.assertEqual(code, 0)
                    self.assertEqual(report['warnings'], [], report['warnings'])


if __name__ == '__main__':
    unittest.main()
