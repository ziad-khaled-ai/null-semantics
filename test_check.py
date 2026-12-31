import sqlite3
import unittest
from check import SAMPLES, compare


class NullSemantics(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)

    def test_counterexample(self):
        self.assertEqual(compare(self.db, None), ("[None]", None, "[None]"))

    def test_examples(self):
        for value in SAMPLES:
            with self.subTest(value=value):
                py, raw, fixed = compare(self.db, value)
                self.assertEqual(py, fixed)
                self.assertEqual(raw == py, value is not None)

    def test_explicit_domain(self):
        with self.assertRaises(TypeError):
            compare(self.db, 1)
