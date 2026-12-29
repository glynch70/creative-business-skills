"""Offline tests for the cut list and training example. No extra packages."""
import io
import runpy
import unittest
from decimal import Decimal
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOLS = runpy.run_path(str(ROOT / 'skills/content-from-one/scripts/check_edit.py'))
HEADER = 'clip,available,start,end\n'


def run(rows, target=15):
    return TOOLS['check'](io.StringIO(HEADER + rows), Decimal(target))


class EditTests(unittest.TestCase):
    def test_example(self):
        with (ROOT / 'examples/cuts.csv').open(encoding='utf8') as f:
            lines, total, delta = TOOLS['check'](f, Decimal(15))
        self.assertEqual((len(lines), total, delta), (4, 15, 0))

    def test_short_or_long(self):
        self.assertEqual(run('A,10,0,10')[2], -5)
        self.assertEqual(run('A,20,1,17')[2], 1)

    def test_decimal_cuts(self):
        self.assertEqual(run('A,0.3,0,0.1\nB,0.2,0,0.2', '0.3')[2], 0)

    def test_overlap_and_adjacent(self):
        lines, _, _ = run('A,10,0,3\nA,10,3,5\nA,10,2,4')
        self.assertNotIn('reused', lines[1])
        self.assertIn('reused', lines[2])

    def test_bad_cuts(self):
        for data in ['', 'A,5,0,6', 'A,4,2,2', 'B,2,-1,1', 'B,2,1,0',
                     'B,2,0,NaN', 'A,4,0,1\nA,3,0,2', 'A,3,2', ',4,0,1']:
            with self.subTest(data=data), self.assertRaises(ValueError):
                run(data)

    def test_bad_header_and_target(self):
        with self.assertRaises(ValueError):
            TOOLS['check'](io.StringIO('id,start,end\n'), Decimal(10))
        with self.assertRaises(ValueError):
            run('A,4,0,1', 0)


class Workshop(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []
        self.feed((ROOT / 'skills/ai-demo-builder/assets/workshop.html').read_text(encoding='utf8'))

    def handle_starttag(self, tag, attrs):
        self.items.append((tag, dict(attrs)))


class WorkshopTests(unittest.TestCase):
    def test_controls_and_cases(self):
        items = Workshop().items
        inputs = [a for t, a in items if t == 'input']
        self.assertEqual(len(inputs), 2)
        self.assertEqual(len({a['name'] for a in inputs}), 1)
        self.assertTrue(all(a['type']=='radio' for a in inputs))
        self.assertEqual(sum('checked' in a for a in inputs), 1)
        self.assertEqual([a['id'] for a in inputs], [a['for'] for t,a in items if t=='label'])
        self.assertEqual([a['id']+'-case' for a in inputs], [a['id'] for t,a in items if t=='section'])
        self.assertEqual(sum(t=='details' for t,a in items), 2)

    def test_no_external_elements_or_data_entry(self):
        for tag, attrs in Workshop().items:
            self.assertNotIn(tag, ('script','form','textarea','iframe','object','embed','link'))
            self.assertFalse({'src','href','action','srcset'} & attrs.keys())
            self.assertFalse(any(key.startswith('on') for key in attrs))
