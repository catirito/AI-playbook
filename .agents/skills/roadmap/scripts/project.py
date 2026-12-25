"""Prioritise local goal ledgers without duplicating their execution state."""
import fcntl
import hashlib
import json
import os
import re
import shutil
import tempfile
from heapq import merge
from pathlib import Path


ACTIONABLE = {"needs_planning", "ready", "active", "awaiting_acceptance", "awaiting_delivery", "needs_recheck"}
STATES = ACTIONABLE | {"complete", "blocked", "awaiting_approval", "awaiting_feedback",
                       "awaiting_checkpoint", "awaiting_authorization"}
GOAL = re.compile(r"G[0-9]{3,}")


def unique_fields(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise ValueError("duplicate key")
    return record


def local_path(path):
    if (not path.absolute().is_relative_to(Path.cwd()) or ".." in path.parts
            or ".git" in path.parts or path.is_symlink() or any(p.is_symlink() for p in path.parents)):
        raise ValueError("unsafe roadmap path")


def local_file(path):
    local_path(path)
    if not path.is_file():
        raise ValueError("unsafe or missing roadmap file")


def registrations(path):
    local_file(path)
    goals = parse_registrations(path, path.read_text())
    check_folders({goal["path"]: goal["id"] for goal in goals})
    return goals


def parse_registrations(path, document):
    plan = json.loads(document, object_pairs_hook=unique_fields)
    if (not isinstance(plan, dict) or set(plan) != {"goals"}
            or not isinstance(plan["goals"], list) or not plan["goals"]):
        raise ValueError("invalid project")
    ids, paths = set(), {}
    for item in plan["goals"]:
        if not isinstance(item, dict) or set(item) != {"id", "path", "reason", "depends_on"}:
            raise ValueError("invalid goal registration")
        key, name, reason, deps = (item[field] for field in ("id", "path", "reason", "depends_on"))
        if (not isinstance(key, str) or not GOAL.fullmatch(key) or key in ids
                or not isinstance(name, str) or not name or name in paths
                or not isinstance(reason, str) or not reason.strip()
                or not isinstance(deps, list) or not all(isinstance(dep, str) for dep in deps)
                or len(set(deps)) != len(deps)):
            raise ValueError("invalid or duplicate goal registration")
        file = Path(name)
        if file.is_absolute() or str(file) != name or file.absolute() == path.absolute():
            raise ValueError("unsafe goal path")
        local_file(file)
        ids.add(key)
        paths[name] = key
    for goal in plan["goals"]:
        if not set(goal["depends_on"]) <= ids:
            raise ValueError("unknown goal dependency")
    return plan["goals"]


def check_folders(paths):
    root = Path("docs/goals")
    if root.parent.is_symlink() or root.is_symlink():
        raise ValueError("unsafe goals directory")
    for folder in root.iterdir() if root.is_dir() else ():
        key = folder.name.split("-")[0]
        if not GOAL.fullmatch(key):
            continue
        entry = folder / "roadmap.json"
        if folder.is_symlink() or entry.is_symlink():
            raise ValueError("unsafe goal path")
        if entry.exists() and paths.get(str(entry)) != key:
            raise ValueError(f"unregistered or mismatched goal folder {key}")


def prioritise(goals):
    remaining = {goal["id"]: goal for goal in goals}
    while remaining:
        key = next((key for key, goal in remaining.items()
                    if remaining.keys().isdisjoint(goal["depends_on"])), None)
        if key is None:
            raise ValueError("goal dependency cycle")
        yield remaining.pop(key)


def history_directory(filename):
    return Path(filename).parent / "historical-baselines"


def receipt_id(record):
    return hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()


def addition_paths(names, index):
    if not isinstance(names, list) or not all(isinstance(name, str) for name in names):
        raise ValueError("invalid historical additions")
    additions = set()
    for name in names:
        path = Path(name)
        if str(path) != name or path == index or not path.parts:
            raise ValueError("invalid historical addition")
        local_file(path)
        if path.stat().st_nlink != 1 or path in additions:
            raise ValueError("invalid historical addition")
        additions.add(path)
    return additions


def history_records(goal, goals, inspect):
    """Verify the complete ancestor graph in prerequisite order."""
    by_id = {entry["id"]: entry for entry in goals}
    pending, needed = [goal], set()
    while pending:
        key = pending.pop()
        if key not in needed:
            needed.add(key)
            pending.extend(by_id[key]["depends_on"])
    records = {}
    for entry in prioritise([entry for entry in goals if entry["id"] in needed]):
        key, deps = entry["id"], entry["depends_on"]
        result = inspect(entry["path"])
        pins = result["baselines"]
        if (result["goal"] != key or not pins.keys() <= set(deps)
                or any(records[parent]["sealed"] != pin for parent, pin in pins.items())):
            raise ValueError(f"historical prerequisite differs: {key}")
        records[key] = result
    return records


def reconstruct(path, goals, read_goal, goal, document, names, receipts, mirrors):
    relative_index = path.absolute().relative_to(Path.cwd())
    additions = addition_paths(names, relative_index)
    if any(item.is_relative_to(root) for root in mirrors for item in additions | {relative_index}):
        raise ValueError("preserve original inputs separately from additions and the index")
    history = ((relative_index, document.encode("utf-8")), additions, receipts, mirrors)
    records = history_records(goal, goals, lambda filename: read_goal(filename, history))
    if {name for result in records.values() for name in result["omitted"]} != set(names):
        raise ValueError("each historical addition must be inside tracked inputs")
    if {name for result in records.values() for name in result["preserved"]} != set(map(str, mirrors)):
        raise ValueError("each preserved path must be inside tracked inputs")
    return records


def preserve_paths(names):
    if not isinstance(names, list) or not all(isinstance(name, str) for name in names):
        raise ValueError("invalid paths to preserve")
    paths = set()
    for name in names:
        path = Path(name)
        if (str(path) != name or path.is_absolute() or not path.parts
                or any(part.startswith(".") for part in path.parts)
                or any(path.is_relative_to(other) or other.is_relative_to(path) for other in paths)):
            raise ValueError("invalid paths to preserve")
        local_path(path)
        paths.add(path)
    return paths


def mirrors_in(directory, paths):
    copies = {root: directory / root for root in paths}
    for actual in copies.values():
        local_path(actual)
        if not (actual.is_file() or actual.is_dir()):
            raise ValueError("missing preserved input")
    return copies


def copy_inputs(directory, roots, manifest):
    for root in sorted(roots):
        manifest(root)
        destination = directory / root
        destination.parent.mkdir(parents=True, exist_ok=True)
        if root.is_dir():
            shutil.copytree(root, destination, symlinks=True)
        else:
            shutil.copy2(root, destination, follow_symlinks=False)


def pin_history(path, read_goal, save, manifest, args):
    goal, *names = args
    preserved = set()
    if "--preserve" in names:
        boundary = names.index("--preserve")
        preserved = preserve_paths(names[boundary + 1:])
        if not preserved:
            raise ValueError("name the original inputs to preserve")
        names = names[:boundary]
    local_file(path)
    document = path.read_bytes().decode("utf-8")
    goals = parse_registrations(path, document)
    check_folders({entry["path"]: entry["id"] for entry in goals})
    producer = next((entry["path"] for entry in goals if entry["id"] == goal), None)
    if producer is None:
        raise ValueError("unknown historical goal")
    directory = history_directory(producer)
    records = reconstruct(path, goals, read_goal, goal, document, names, directory,
                          {root: root for root in preserved})
    record = {"kind": "roadmap-history-v1", "goal": goal, "index": document,
              "additions": sorted(names), "preserve": sorted(map(str, preserved)), "records": records}
    identity = receipt_id(record)
    receipt = directory / (identity + ".json")
    local_path(receipt)
    directory.mkdir(exist_ok=True)
    lock = os.open(directory, os.O_RDONLY)
    try:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if receipt.exists():
            entry = next(entry for entry in goals if entry["id"] == goal)
            if pinned_history(path, goals, read_goal, entry, identity) != record:
                raise ValueError("historical receipt changed")
        else:
            if preserved:
                archive = receipt.with_suffix("")
                local_path(archive)

                def verify_copy(location):
                    verified = reconstruct(path, goals, read_goal, goal, document, names, directory,
                                           mirrors_in(location, preserved))
                    if verified != records:
                        raise ValueError("inputs changed while preserving history")

                if archive.exists():
                    verify_copy(archive)
                else:
                    with tempfile.TemporaryDirectory(dir=directory) as tmp:
                        stage = Path(tmp) / "inputs"
                        stage.mkdir()
                        copy_inputs(stage, preserved, manifest)
                        verify_copy(stage)
                        stage.rename(archive)
            save(receipt, record)
    finally:
        os.close(lock)
    return {"goal": goal, "historical_id": identity, "path": str(receipt),
            "ancestors": [key for key in records if key != goal]}


def pinned_history(path, goals, read_goal, producer, identity):
    try:
        receipt = history_directory(producer["path"]) / (identity + ".json")
        local_file(receipt)
        record = json.loads(receipt.read_text(), object_pairs_hook=unique_fields)
        key = producer["id"]
        if (not isinstance(record, dict)
                or record.keys() != {"kind", "goal", "index", "additions", "preserve", "records"}
                or record["kind"] != "roadmap-history-v1" or record["goal"] != key
                or not isinstance(record["index"], str) or receipt_id(record) != identity):
            return {}
        historical = parse_registrations(path, record["index"])
        if goals[:len(historical)] != historical or producer not in historical:
            return {}
        copies = mirrors_in(receipt.with_suffix(""), preserve_paths(record["preserve"]))
        verified = reconstruct(path, historical, read_goal, key, record["index"], record["additions"],
                               receipt.parent, copies)
        return record if verified == record["records"] else {}
    except (ValueError, OSError):
        return {}


def project_status(path, read_goal):
    goals = registrations(path)
    order = list(prioritise(goals))
    reports, blocked, completed, queues = [], {}, set(), []
    archives, pinned, live = {}, set(), set()
    historical_pins, verified_history, statuses = set(), {}, {}
    by_id = {entry["id"]: entry for entry in goals}

    def baseline(dep, identity, inputs):
        if archives.get(dep) == identity:
            return {dep}
        if (dep, identity) not in verified_history:
            verified_history[dep, identity] = pinned_history(path, goals, read_goal, by_id[dep], identity)
        receipt = verified_history[dep, identity]
        if receipt and all(any(Path(name).is_relative_to(item) for item in inputs)
                           for name in receipt["additions"] + receipt["preserve"]):
            return receipt["records"].keys()
        return set()

    for goal in order:
        key = goal["id"]
        status = read_goal(goal["path"])
        if (not isinstance(status, dict) or status.get("goal") != key
                or not isinstance(status.get("state"), str) or status["state"] not in STATES):
            raise ValueError(f"invalid status for {key}")
        pins = status.get("baselines", {})
        if not pins.keys() <= set(goal["depends_on"]):
            raise ValueError(f"unregistered baseline dependency for {key}")
        reports.append(dict(goal, state=status["state"], baselines=pins))
        if "next_epic" in status:
            reports[-1]["next_epic"] = status["next_epic"]
        statuses[key] = status
        inputs = list(map(Path, status.get("inputs", [])))
        used = {dep: baseline(dep, identity, inputs) for dep, identity in pins.items()}
        missing = [dep for dep in goal["depends_on"]
                   if (not used[dep] if dep in pins else dep not in completed)]
        if missing:
            blocked[key] = missing
            continue
        pinned.update(pins)
        for dep, verified in used.items():
            if archives.get(dep) != pins[dep]:
                historical_pins.update(verified)
        if status.get("archive_id"):
            archives[key] = status["archive_id"]
        if status["state"] == "complete" and status.get("verification") == "tracked":
            completed.add(key)

    # A caller that still needs a live goal also needs its live prerequisite chain.
    for report in reversed(reports):
        key = report["id"]
        if key not in historical_pins or key in live:
            live.update(set(report["depends_on"]) - report["baselines"].keys())
    historical = (pinned | historical_pins) - live
    for report in reports:
        key = report["id"]
        status = statuses[key]
        if key in historical and report["state"] == "needs_recheck":
            report["state"] = "archived"
            blocked.pop(key, None)
        if ((key not in blocked or key in historical_pins)
                and (status["state"] != "needs_recheck" or status.get("archive_revision"))):
            queue = status.get("review_queue", [])
            if not isinstance(queue, list) or not all(
                    isinstance(item, dict) and isinstance(item.get("created"), str) for item in queue):
                raise ValueError(f"invalid review queue for {key}")
            queues.append([dict(item, goal=key) for item in queue])
    next_goal = next((goal["id"] for goal in reports if goal["state"] in ACTIONABLE
                      and goal["id"] not in blocked), None)
    # Compare only the heads. Within a goal a corrected phase still precedes later phases.
    reviews = list(merge(*queues, key=lambda item: item["created"]))
    return {"goals": reports, "order": [goal["id"] for goal in reports],
            "next_goal": next_goal, "blocked": blocked, "review_queue": reviews}


def guard_goal(filename, read_goal, review=False):
    index = Path("docs/product/roadmap.json")
    if any(p.is_symlink() for p in index.parents):
        raise ValueError("unsafe project index")
    if not index.is_symlink() and not index.exists():
        return
    report = project_status(index, read_goal)
    for goal in report["goals"]:
        if Path(goal["path"]).absolute() == Path(filename).absolute():
            if goal["id"] in report["blocked"]:
                raise ValueError("waiting for " + ", ".join(report["blocked"][goal["id"]]))
            if review and report["review_queue"]:
                first = report["review_queue"][0]["goal"]
                if first != goal["id"]:
                    raise ValueError(f"next review is in {first}")
            return goal["baselines"]
    raise ValueError("unregistered goal")
