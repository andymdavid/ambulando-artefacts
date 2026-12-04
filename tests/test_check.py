"""The checker finds what it should on a generic page and nothing on the examples.

    python3 -m unittest discover tests      (rebuild the examples first: .venv/bin/python kit/build.py)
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

RENDERS = check.find_browser() is not None


def run(path):
    result = subprocess.run([sys.executable, str(CHECK), str(path), '--json'], capture_output=True, text=True, timeout=120)
    return result.returncode, json.loads(result.stdout)


class StockAIPage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.code, cls.report = run(ROOT / 'tests' / 'fixtures' / 'stock-ai.html')
        cls.blocking = {f['rule'] for f in cls.report['blocking']}
        cls.warnings = {f['rule'] for f in cls.report['warnings']}

    def test_network_resources_block(self):
        self.assertEqual(self.code, 2)
        self.assertEqual(self.blocking, {'network-resource'})
        self.assertEqual(len(self.report['blocking']), 2)

    def test_static_warnings(self):
        self.assertLessEqual({'network-call', 'no-kit', 'no-title', 'no-lang', 'no-viewport'}, self.warnings)

    @unittest.skipUnless(RENDERS, 'no browser to render with')
    def test_render_warnings(self):
        self.assertLessEqual({'overflow', 'low-contrast', 'tiny-text', 'tracked-caps', 'emoji', 'dot-joined',
                              'label-above-heading', 'off-kit-font', 'gradient-text', 'side-bar', 'headings'}, self.warnings)


class Examples(unittest.TestCase):
    def test_examples_are_clean(self):
        for name in ('report', 'presentation', 'cost-model'):
            with self.subTest(name):
                code, report = run(ROOT / 'examples' / f'{name}.html')
                self.assertEqual(code, 0)
                self.assertEqual(report['warnings'], [], report['warnings'])
                self.assertEqual(report['rendered'], RENDERS)


if __name__ == '__main__':
    unittest.main()
