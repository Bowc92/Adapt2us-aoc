"""Local operator command. Receipts cannot choose files, commands or policy."""
import argparse
import json
from pathlib import Path
import sqlite3

from .core import Operations

parser = argparse.ArgumentParser(description="ADAPT2US AOC local flight recorder")
parser.add_argument("database", type=Path)
parser.add_argument("scope")
parser.add_argument("task")
sub = parser.add_subparsers(dest="action", required=True)
sub.add_parser("create").add_argument("goal")
sub.add_parser("passport")
check = sub.add_parser("compare")
check.add_argument("event")
check.add_argument("report", type=Path)
check.add_argument("artifact", type=Path)
check.add_argument("commit")
check.add_argument("subject")
check.add_argument("phase", choices=["stage", "promote"])
args = parser.parse_args()
try:
    if args.action != "create" and not args.database.is_file():
        parser.error("Local database required")
    ops = Operations(args.database)
    status = 0
    if args.action == "create":
        ops.create(args.scope, args.task, args.goal)
    if args.action == "compare":
        if not args.report.is_file() or args.report.stat().st_size > 16384:
            parser.error("Expected a small Deploy review report")
        report = json.loads(args.report.read_text(encoding="utf-8-sig"))
        if (not isinstance(report, dict) or report.get("status") != "ready_for_independent_review"
                or report.get("artifactBytesVerified") is not True
                or report.get("evidenceBytesVerified") is not True
                or report.get("executed") is not False or report.get("releaseAuthorized") is not False
                or report.get("subject") != args.subject or report.get("phase") != args.phase):
            parser.error("Blocked or inconsistent Deploy report")
        result = ops.check_artifact(args.scope, args.task, args.event, report.get("receipt"),
                                    args.artifact, commit=args.commit, subject=args.subject, phase=args.phase)
        status = 0 if result == "match" else 1
    print(json.dumps(ops.passport(args.scope, args.task), indent=2))
    raise SystemExit(status)
except (OSError, sqlite3.Error, ValueError, RecursionError):
    parser.error("Check the database, task, unique event, trusted inputs and artifact")
