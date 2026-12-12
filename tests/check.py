"""Offline checks for documentation and small mathematical fixtures. Python 3.9+."""
import itertools as it
import re
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'math-research-lab'
PROJECT = ROOT / 'project'


class Package(unittest.TestCase):
    def test_links(self):
        for file in ROOT.rglob("*.md"):
            for url in re.findall(r"\]\(([^)]+)\)", file.read_text(encoding="utf8")):
                if not url.startswith(("http:", "https:", "#")):
                    self.assertTrue((file.parent / url).exists(), (file.name, url))

    def test_modules(self):
        manual = (PROJECT / '实验室手册.md').read_text(encoding="utf8")
        entry = (SKILL / 'SKILL.md').read_text(encoding="utf8")
        for mod in ['workflow', 'review', 'sources', 'record']:
            rel = 'references/' + mod + '.md'
            self.assertIn(rel, entry)
            self.assertIn((SKILL / rel).read_text(encoding="utf8").strip(), manual)
        self.assertNotIn('](references/', manual)
        self.assertIn((PROJECT/'实验记录.md').read_text(encoding="utf8").strip(), manual)
        for token in ['L0', 'L1', 'L2', 'L3', 'L4', '已知结论', '独立重证', '待核验猜想',
                      '已证明命题', '已否定命题', '待查新问题', 'MRL/1', '精确匹配',
                      '高度相关', '间接相关', '暂未发现']:
            self.assertIn(token, manual)

    def test_cases(self):
        doc = (ROOT/'tests/cases.md').read_text(encoding="utf8")
        self.assertEqual(re.findall(r'^\|(T\d+)\|', doc, re.M),
                         [f'T{n:02}' for n in range(1, 33)])


class Fixtures(unittest.TestCase):
    def test_finite_injection(self):
        # All 3413 self maps on labelled sets of cardinality 1 to 5.
        count = 0
        for n in range(1, 6):
            for images in it.product(range(n), repeat=n):
                count += 1
                injective = all(images[i] != images[j] for i, j in it.combinations(range(n), 2))
                if injective:
                    self.assertEqual(set(images), set(range(n)))
        self.assertEqual(count, 3413)

    def test_bad_witness(self):
        self.assertNotIn(1-1, range(1, 10))
        self.assertFalse(1-1 > 0)

    def test_quantifier(self):
        for values in it.product((False, True), repeat=4):
            matrix = (values[:2], values[2:])
            self.assertEqual(not all(any(row) for row in matrix),
                             any(all(not p for p in row) for row in matrix))
        self.assertTrue(all(any(row) for row in ((0, 1), (1, 0))))

    def test_zero_distance(self):
        def d(x, y):
            return 0
        for x, y, z in it.product(range(2), repeat=3):
            self.assertGreaterEqual(d(x, y), 0)
            self.assertEqual(d(x, x), 0)
            self.assertEqual(d(x, y), d(y, x))
            self.assertLessEqual(d(x, z), d(x, y)+d(y, z))
        self.assertEqual(d(0, 1), 0)

    def test_implication(self):
        # H suffices for C even though it is not necessary.
        rows = [(True, True), (False, True), (False, False)]
        self.assertTrue(all(not h or c for h, c in rows))
        self.assertFalse(all(not c or h for h, c in rows))

    def test_unique(self):
        for mask in it.product((False, True), repeat=3):
            n = sum(mask)
            self.assertEqual(not (n == 1), n == 0 or n >= 2)

    def test_uniform_witness(self):
        sets = [{1}, {2}]
        self.assertTrue(all(sets))
        self.assertFalse(set.intersection(*sets))


if __name__ == '__main__':
    unittest.main(verbosity=2)
