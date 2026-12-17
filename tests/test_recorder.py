from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

from aoc.core import Operations


class HistoryTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.db = root / "a.db"
        self.file = root / "artifact"
        self.file.write_bytes(b"demo")
        self.ops = Operations(self.db)
        self.ops.create("first", "work", "private goal")
        self.ops.create("second", "work", "other goal")
        self.pins = dict(phase="stage", commit="a"*40, subject="b"*64)
        self.receipt = dict(self.pins, format="adapt2us.artifact-observation.v1",
                            artifact=hashlib.sha256(b"demo").hexdigest(),
                            executed=False, releaseAuthorized=False)

    def compare(self, key, **changes):
        return self.ops.check_artifact("first", "work", key, {**self.receipt, **changes},
                                       self.file, **self.pins)

    def test_history_privacy_and_scope(self):
        self.ops.record("first", "work", "z", "claim", "private claim")
        self.ops.record("first", "work", "a", "test_evidence", "private path")
        self.ops.record("first", "work", "p", "observation", json.dumps(self.receipt))
        report = self.ops.passport("first", "work")
        self.assertEqual(report["latestByteCheck"], "unchecked")
        self.assertEqual([e["kind"] for e in report["events"]], ["claim", "test_evidence", "observation"])
        self.assertTrue(all(e["recorded"].endswith("Z") for e in report["events"]))
        self.assertNotIn("private", json.dumps(report))
        self.assertEqual(self.ops.passport("second", "work")["events"], [])
        with self.assertRaises(ValueError):
            self.ops.passport("other", "work")

    def test_byte_check_and_restart(self):
        self.assertEqual(self.compare("1"), "match")
        self.file.write_bytes(b"changed")
        self.assertEqual(self.compare("2"), "mismatch")
        with self.assertRaises(sqlite3.IntegrityError):
            self.compare("1")
        report = Operations(self.db).passport("first", "work")
        self.assertEqual((report["matches"], report["mismatches"]), (1, 1))
        self.assertEqual(report["latestByteCheck"], "mismatch")
        self.assertTrue(report["needsReview"])
        self.assertFalse(report["releaseAuthorized"])
        self.assertNotIn(str(self.file), json.dumps(report))

    def test_invalid_context_never_records_a_match(self):
        for change in [dict(phase="promote"), dict(subject="f"*64), dict(commit="c"*40),
                       dict(artifact="g"*64), dict(executed=True), dict(releaseAuthorized=True),
                       dict(path="other"), dict(format="v0")]:
            with self.assertRaises(ValueError):
                self.compare("bad", **change)
        self.assertEqual(self.ops.passport("first", "work")["events"], [])

    def test_keep_legacy_rows_without_fabricating_times(self):
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute("DROP TRIGGER record_flight")
            db.execute("DROP TABLE flight_events")
            db.execute("INSERT INTO events VALUES('first','work','old','review','private')")
        ops = Operations(self.db)
        self.assertEqual(ops.passport("first", "work")["events"], [{"kind":"review","recorded":None}])
        self.assertEqual(ops.report("first", "work"), [("old", "review", "private")])
