import unittest,tempfile
from pathlib import Path
from aoc.core import Operations
class Tests(unittest.TestCase):
    def test_claim_and_evidence_distinct(self):
        with tempfile.TemporaryDirectory() as d:
            x=Operations(Path(d)/"a.db")
            x.create("a","t","Synthetic goal")
            self.assertTrue(x.record("a","t","1","claim","agent report"))
            self.assertFalse(x.record("a","t","1","claim","duplicate"))
            self.assertEqual(x.report("a","t"),[("1","claim","agent report")])
            self.assertEqual(x.report("b","t"),[])
            with self.assertRaises(ValueError): x.record("b","t","1","test_evidence","test")
    def test_unknown_mode(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError): Operations(Path(d)/"a.db").create("a","t","x","unrestricted")
