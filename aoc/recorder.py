"""Local evidence history. No credentials, network, agent execution or release authority."""
from contextlib import closing
from hashlib import sha256
from pathlib import Path
import json
import re
import sqlite3
import stat

FORMAT = "adapt2us.artifact-observation.v1"
LIMIT = 256 * 1024 * 1024


def _digest(path):
    # Operator-selected file in a trusted, read-only directory, never a path from a receipt.
    path = Path(path)
    metadata = path.lstat()
    if not stat.S_ISREG(metadata.st_mode) or metadata.st_size > LIMIT:
        raise ValueError("Expected a regular local artifact up to 256 MiB")
    digest, total = sha256(), 0
    with path.open("rb") as file:
        for block in iter(lambda: file.read(65536), b""):
            total += len(block)
            if total > LIMIT:
                raise ValueError("Oversized artifact")
            digest.update(block)
    if total != metadata.st_size:
        raise ValueError("Artifact changed while reading")
    return digest.hexdigest()


def _task(db, scope, task):
    if not db.execute("SELECT 1 FROM tasks WHERE scope=? AND id=?", (scope, task)).fetchone():
        raise ValueError("Unknown task")


class Recorder:
    def __init__(self, path):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            db.execute("""CREATE TABLE IF NOT EXISTS flight_events (
                seq INTEGER PRIMARY KEY AUTOINCREMENT, scope TEXT NOT NULL, task TEXT NOT NULL,
                event TEXT NOT NULL, recorded TEXT, verdict TEXT, actual TEXT, expected TEXT,
                UNIQUE(scope,task,event))""")
            # Legacy rows retain insertion order. Do not invent a timestamp or a verification result.
            db.execute("""INSERT OR IGNORE INTO flight_events(scope,task,event)
                SELECT e.scope,e.task,e.id FROM events e WHERE NOT EXISTS
                (SELECT 1 FROM flight_events f WHERE (f.scope,f.task,f.event)=(e.scope,e.task,e.id))
                ORDER BY e.rowid""")
            db.execute("""CREATE TRIGGER IF NOT EXISTS record_flight AFTER INSERT ON events
                BEGIN INSERT INTO flight_events(scope,task,event,recorded)
                  VALUES(NEW.scope,NEW.task,NEW.id,strftime('%Y-%m-%dT%H:%M:%fZ','now')); END""")

    def check_artifact(self, scope, task, event, receipt, artifact, *, commit, subject, phase):
        """Compare local bytes with a Deploy observation, pinned to operator-supplied context."""
        if not isinstance(event, str) or not 0 < len(event.strip()) <= 200:
            raise ValueError("Invalid event")
        keys = {"format", "phase", "commit", "subject", "artifact", "releaseAuthorized", "executed"}
        if (not isinstance(receipt, dict) or set(receipt) != keys or receipt["format"] != FORMAT
                or receipt["releaseAuthorized"] is not False or receipt["executed"] is not False
                or phase not in ("stage", "promote") or receipt["phase"] != phase
                or commit != receipt["commit"] or subject != receipt["subject"]):
            raise ValueError("Unrecognized observation or different target")
        for value, size in ((commit, 40), (subject, 64), (receipt["artifact"], 64)):
            if not isinstance(value, str) or len(value) != size or not re.fullmatch("[0-9a-f]+", value):
                raise ValueError("Invalid digest")
        with closing(sqlite3.connect(self.path)) as db, db:
            _task(db, scope, task)
            actual = _digest(artifact)
            expected = receipt["artifact"]
            verdict = "match" if actual == expected else "mismatch"
            db.execute("BEGIN IMMEDIATE")
            _task(db, scope, task)
            db.execute("INSERT INTO events VALUES(?,?,?,?,?)",
                       (scope, task, event, "observation", json.dumps(receipt, sort_keys=True)))
            db.execute("""UPDATE flight_events SET verdict=?,actual=?,expected=?
                          WHERE scope=? AND task=? AND event=?""",
                       (verdict, actual, expected, scope, task, event))
            return verdict

    def passport(self, scope, task):
        """Share only evidence classes, dates and content fingerprints. Free text stays private."""
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("BEGIN")
            _task(db, scope, task)
            rows = db.execute("""SELECT e.kind,f.recorded,f.verdict,f.actual,f.expected
                FROM flight_events f JOIN events e
                ON (f.scope,f.task,f.event)=(e.scope,e.task,e.id)
                WHERE f.scope=? AND f.task=? ORDER BY f.seq""", (scope, task))
            history = []
            counts = {}
            for kind, when, verdict, actual, expected in rows:
                if kind not in ("claim", "observation", "test_evidence", "blocked", "review"):
                    kind = "unknown"
                entry = {"kind": kind, "recorded": when}
                if verdict:
                    entry.update(check=verdict, actual=actual, expected=expected)
                counts[kind] = counts.get(kind, 0) + 1
                history.append(entry)
        checks = [e["check"] for e in history if "check" in e]
        return {"format": "adapt2us.project-passport.v1", "events": history, "counts": counts,
                "matches": checks.count("match"), "mismatches": checks.count("mismatch"),
                "latestByteCheck": checks[-1] if checks else "unchecked",
                "needsReview": True, "releaseAuthorized": False, "executed": False}
