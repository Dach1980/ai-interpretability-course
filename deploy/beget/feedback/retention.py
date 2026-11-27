#!/usr/bin/env python3
"""Local-only feedback retention utility. Dry-run by default; no public endpoint."""
import argparse
import datetime as dt
import sqlite3
import uuid
from pathlib import Path

DB = Path("/var/lib/dchai-feedback/feedback.db")
UTC = dt.timezone.utc

def iso(value):
    return value.isoformat(timespec="milliseconds").replace("+00:00", "Z")

def initialize(db):
    columns = {row[1] for row in db.execute("PRAGMA table_info(feedback)")}
    if not {"closed_at", "consent_at", "consent_version"} <= columns:
        raise RuntimeError("Consent migration required")
    if "legal_hold" not in columns:
        db.execute("ALTER TABLE feedback ADD COLUMN legal_hold INTEGER NOT NULL DEFAULT 0 CHECK (legal_hold IN (0,1))")

def run(db, action, identifier=None, apply=False, now=None):
    now = now or dt.datetime.now(UTC)
    db.execute("BEGIN IMMEDIATE")
    try:
        initialize(db)
        if action == "close":
            identifier = str(uuid.UUID(identifier))
            result = db.execute("""UPDATE feedback SET status='closed', closed_at=?
                WHERE id=? AND status <> 'closed' AND closed_at IS NULL
                AND mail_status='sent' AND legal_hold=0""", (iso(now), identifier))
            count = result.rowcount
        elif action in ("hold", "release-hold"):
            identifier = str(uuid.UUID(identifier))
            count = db.execute("UPDATE feedback SET legal_hold=? WHERE id=?",
                               (int(action == "hold"), identifier)).rowcount
        elif action == "purge":
            cutoff = iso(now - dt.timedelta(days=90))
            ids = [row[0] for row in db.execute("""SELECT id FROM feedback
                WHERE status='closed' AND mail_status='sent' AND legal_hold=0
                AND closed_at IS NOT NULL AND julianday(closed_at) IS NOT NULL
                AND julianday(closed_at) <= julianday(?)
                ORDER BY closed_at LIMIT 100""", (cutoff,))]
            count = len(ids)
            if apply:
                db.executemany("DELETE FROM feedback WHERE id=?", [(i,) for i in ids])
        else:
            raise ValueError("Unsupported action")
        if apply:
            db.commit()
        else:
            db.rollback()
        return count
    except BaseException:
        db.rollback()
        raise

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["close", "hold", "release-hold", "purge"])
    parser.add_argument("id", nargs="?")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    if (args.action == "purge") != (args.id is None):
        parser.error("ID required except for purge")
    if not DB.is_file() or DB.is_symlink():
        raise SystemExit("Expected database missing or unsafe")
    db = sqlite3.connect(f"file:{DB}?mode=rw", uri=True, timeout=15)
    try:
        db.execute("PRAGMA secure_delete=ON")
        count = run(db, args.action, args.id, args.apply)
        print(f"action={args.action} mode={'apply' if args.apply else 'dry-run'} affected={count}")
        if args.apply and args.action == "purge":
            busy, _, _ = db.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
            print(f"checkpoint_busy={busy}")
    finally:
        db.close()

if __name__ == "__main__":
    main()
