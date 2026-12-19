"""Append a sourced answer or list the current answers for one candidate."""
import argparse
from datetime import date, datetime, timezone
from pathlib import Path
import json
import os
import uuid

FIELDS = "candidate_id key scope claim status source_type source_ref".split()
STATUSES = {"confirmed", "estimate", "unavailable", "denied", "disputed", "unknown"}
SOURCES = {"user", "source_document", "public_record", "calculation"}


def validate(row):
    if any(not isinstance(row.get(k), str) or not row[k].strip() for k in FIELDS):
        raise ValueError("Required text fields are " + ", ".join(FIELDS))
    if row["status"] not in STATUSES or row["source_type"] not in SOURCES:
        raise ValueError("Invalid status or source type")
    if "value" not in row or (row["status"] in {"confirmed", "estimate"}
                              and row["value"] in (None, "", [], {})):
        raise ValueError("Supply a value. Use null only for an unanswered or negative fact.")
    if row["status"] == "estimate" and not row.get("notes"):
        raise ValueError("Explain the basis of the estimate in notes")
    if row.get("revalidate_after"):
        date.fromisoformat(row["revalidate_after"])


def identity(row):
    return tuple(row[k].strip().casefold() for k in ("scope", "key"))


def current(store, candidate_id):
    active, seen = {}, set()
    if not store.exists():
        return active
    with store.open(encoding="utf-8-sig") as stream:
        for line in stream:
            row = json.loads(line)
            validate(row)
            if row["candidate_id"] != candidate_id:
                raise ValueError("Candidate mismatch. Select the correct profile.")
            if not row["id"] or row["id"] in seen:
                raise ValueError("Missing or duplicate fact ID")
            seen.add(row["id"])
            key = identity(row)
            old = active.get(key, {}).get("id")
            if row.get("supersedes") != old:
                raise ValueError("Conflicting history. Resolve the active record for " + str(key))
            active[key] = row
    return active


def add(store, row):
    validate(row)
    store.parent.mkdir(parents=True, exist_ok=True)
    lock = store.with_suffix(store.suffix + ".lock")
    with lock.open("x"):
        pass
    try:
        prior = current(store, row["candidate_id"]).get(identity(row))
        if prior and all(row.get(k) == prior.get(k) for k in
                         ("status", "value", "claim", "notes", "revalidate_after")):
            return prior
        if row.get("supersedes") != (prior and prior["id"]):
            raise ValueError("Correction must supersede the exact current ID for this key and scope")
        saved = {k: row[k] for k in FIELDS + ["value", "notes", "revalidate_after"] if k in row}
        saved.update(id=uuid.uuid4().hex, recorded_at=datetime.now(timezone.utc).isoformat(),
                     supersedes=row.get("supersedes"))
        with store.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(saved, ensure_ascii=False, allow_nan=False) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        return saved
    finally:
        lock.unlink()


def lookup(store, candidate_id, query=""):
    for row in current(store, candidate_id).values():
        if query.casefold() not in json.dumps(row, ensure_ascii=False).casefold():
            continue
        expired = bool(row.get("revalidate_after") and
                       date.fromisoformat(row["revalidate_after"]) <= date.today())
        yield dict(row, expired=expired,
                   settled=not expired and row["status"] in {"confirmed", "estimate", "denied", "unavailable"},
                   affirmative=not expired and row["status"] in {"confirmed", "estimate"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    put = commands.add_parser("add")
    put.add_argument("--record", type=Path, required=True)
    read = commands.add_parser("list")
    read.add_argument("--candidate-id", required=True)
    read.add_argument("--query", default="")
    for cmd in (put, read):
        cmd.add_argument("--store", type=Path, required=True)
    args = parser.parse_args()
    try:
        if args.command == "add":
            result = add(args.store, json.loads(args.record.read_text(encoding="utf-8-sig")))
        else:
            result = list(lookup(args.store, args.candidate_id, args.query))
        print(json.dumps(result, indent=2))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
