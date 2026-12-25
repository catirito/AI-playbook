"""Check a proposed delivery decision on stdin without performing it."""
import json
import sys


OPERATIONS = ("commit", "merge", "push")


def unique_fields(pairs):
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate key")
    return fields


def complete(criteria, evidence):
    if (not isinstance(criteria, list) or not criteria or
            not all(isinstance(key, str) and key.strip() for key in criteria) or
            not isinstance(evidence, dict) or len(criteria) != len(evidence) or
            set(criteria) != set(evidence)):
        return False
    return all(isinstance(item, list) and len(item) == 2 and item[0] == "pass"
               and isinstance(item[1], str) and item[1].strip()
               for item in evidence.values())


def hold(record):
    if (not isinstance(record, dict) or
            set(record) != {"mode", "approved", "grants", "action", "review",
                            "revision", "reviewed", "tested", "criteria", "evidence"} or
            type(record["approved"]) is not bool or
            not isinstance(record["grants"], list) or
            any(item not in OPERATIONS for item in record["grants"]) or
            record["action"] not in ("local", *OPERATIONS)):
        return "invalid record"
    if record["action"] != "local" and record["mode"] != "full-delivery":
        return "local only"

    if record["action"] != "local" and record["action"] not in record["grants"]:
        return "missing grant"
    if record["mode"] not in ("guided", "autonomous", "full-delivery"):
        return "unknown mode"
    if record["mode"] == "guided" and record["approved"] is not True:
        return "await brief approval"
    if record["review"] != "approve":
        return "await independent review"

    if not isinstance(record["revision"], str) or not record["revision"].strip():
        return "missing revision"
    if record["reviewed"] != record["revision"]:
        return "stale review"
    if record["tested"] != record["revision"]:
        return "stale evidence"

    if not complete(record["criteria"], record["evidence"]):
        return "incomplete acceptance"


if __name__ == "__main__":
    try:
        reason = hold(json.load(sys.stdin, object_pairs_hook=unique_fields))
    except (ValueError, RecursionError):
        reason = "invalid record"
    print("hold: " + reason if reason else "consistent")
    sys.exit(1 if reason else 0)
