"""Local, versioned review packages. No code in a package is executed here."""
import hashlib
import json
import os
import shutil
import stat
import tempfile
from datetime import datetime, timezone
from pathlib import Path


def require(condition, reason="invalid delivery"):
    if not condition:
        raise ValueError(reason)


def relative(name):
    item = Path(name)
    require(item.parts and not item.is_absolute() and all(not part.startswith(".") for part in item.parts))
    require(not item.is_symlink() and all(not p.is_symlink() for p in item.parents))
    return item


def manifest(source):
    files = {}

    def add(path, name):
        require(not path.is_symlink() and not path.name.startswith(".")
                and path.suffix.lower() not in {".pem", ".key", ".p12", ".pfx", ".env"}
                and path.name.lower() not in {"credentials.json", "secrets.json"}, "unsafe delivery file")
        if path.is_dir():
            for child in sorted(path.iterdir()):
                add(child, name / child.name)
        else:
            require(path.is_file() and path.stat().st_nlink == 1, "unsafe delivery file")
            h = hashlib.sha256()
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(65536), b""):
                    h.update(block)
            files[str(name)] = [h.hexdigest(), path.stat().st_mode & stat.S_IXUSR]

    add(source, Path() if source.is_dir() else Path(source.name))
    require(files, "empty delivery")
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def folder(path, phase_id, version):
    return relative(str(path.resolve().parent.relative_to(Path.cwd()) / "deliveries" / phase_id / f"v{version}"))


def verified_entry(path, item):
    try:
        root = folder(path, item["id"], item["version"])
        entry = root / item["entry"]
        if (root.is_dir() and entry.is_relative_to(root) and ".." not in entry.parts
                and manifest(root) == item["digest"] and entry.is_file()):
            return entry
    except (ValueError, OSError):
        return None


def publish(path, plan, phase, revision, request):
    require(isinstance(request, dict) and request.keys() == {"source", "entry", "summary", "try"}
            and all(isinstance(s, str) and s.strip() for s in request.values()))
    source = relative(request["source"])
    require(any(source.is_relative_to(Path(name)) for name in plan["inputs"]), "untracked delivery")
    entry = request["entry"]
    require(not Path(entry).is_absolute() and ".." not in Path(entry).parts)
    if source.is_file():
        require(source.name == entry)
    actual = source / entry if source.is_dir() else source
    fingerprint = manifest(source)
    require(actual.is_file() and actual.stat().st_size, "missing entry")
    key = phase["id"]
    versions = plan["deliveries"].setdefault(key, [])
    brief = [plan["work"][spec]["snapshot"] for spec in phase["specs"]]
    previous = versions[-1] if versions else None
    if (previous and previous["superseded"] and previous["review"] in ("pending", "presented")
            and previous.get("brief") == brief and previous["digest"] == fingerprint
            and all(previous[k] == request[k] for k in request) and verified_entry(path, previous)):
        previous["prior_revisions"].append(previous["revision"])
        previous.update(revision=revision, superseded=False)
        return
    number = 1 + max((v["version"] for v in versions), default=0)
    destination = folder(path, key, number)
    while destination.exists():
        number += 1
        destination = folder(path, key, number)
    require(not any(destination.is_relative_to(Path(name)) for name in plan["inputs"]),
            "keep archives outside inputs")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        package = Path(tmp) / "bundle"
        if source.is_file():
            package.mkdir()
            shutil.copy2(source, package / entry)
        else:
            shutil.copytree(source, package, symlinks=True)
        require(manifest(package) == fingerprint, "delivery changed while copying")
        os.rename(package, destination)
    versions.append({"id": key, "version": number, "revision": revision, "digest": fingerprint,
                     "brief": brief, "prior_revisions": [],
                     "source": str(source), "entry": entry, "summary": request["summary"], "try": request["try"],
                     "created": datetime.now(timezone.utc).isoformat(timespec="microseconds"),
                     "review": "pending", "decision": None, "superseded": False})


def validate(plan):
    history = plan["deliveries"]
    require(isinstance(history, dict) and history.keys() <= {p["id"] for p in plan["phases"]})
    for key, versions in history.items():
        require(isinstance(versions, list) and versions)
        last = 0
        for item in versions:
            strings = "id revision digest source entry summary try created review".split()
            keys = set(strings + ["version", "decision", "superseded"])
            if plan.get("workflow") == "F":
                keys.add("assessment")
            if isinstance(item, dict) and "brief" in item:
                keys.update(("brief", "prior_revisions"))
                require(item["brief"] and all(isinstance(item.get(k), list) and all(
                    isinstance(value, str) and value.strip() for value in item[k])
                    for k in ("brief", "prior_revisions")))
            require(isinstance(item, dict) and item.keys() == keys
                    and all(isinstance(item[k], str) and item[k].strip() for k in strings)
                    and item["id"] == key and type(item["version"]) is int and item["version"] > last
                    and type(item["superseded"]) is bool and (item is versions[-1] or item["superseded"])
                    and item["review"] in ("pending", "presented", "approved", "changes")
                    and (item["review"] != "changes" or item["superseded"]))
            if item["review"] in ("approved", "changes"):
                require(isinstance(item["decision"], str) and item["decision"].strip())
            else:
                require(item["decision"] is None)
            last = item["version"]


def current(plan, key):
    versions = plan["deliveries"].get(key)
    if versions and not versions[-1]["superseded"]:
        return versions[-1]


def archive_id(plan):
    """Bind the closed contract, check records and packages, excluding later user votes."""
    record = {k: v for k, v in plan.items() if k not in ("archive_id", "deliveries")}
    record["deliveries"] = {
        key: [{k: v for k, v in item.items() if k not in ("review", "decision")} for item in versions]
        for key, versions in plan["deliveries"].items()
    }
    return hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()


def review_status(path, plan, result, checked, closed_specs, revision):
    if "archive_id" in plan and plan["archive_id"] != archive_id(plan):
        result.update(ready=[], active={}, accepted=[], state="needs_recheck",
                      invalid_archive=True, review_queue=[])
        return
    archived = closed_specs and not result.get("missing_checks")
    eligible = closed_specs if archived else result["accepted"]
    result["review_queue"] = queue(path, plan, result, checked, set(eligible))
    if archived and "invalid_delivery" not in result:
        result["archive_revision"] = plan["verified"]
        if "archive_id" in plan:
            result["archive_id"] = plan["archive_id"]
        elif revision != plan["verified"]:
            for item in result["review_queue"]:
                item["preview_only"] = True


def queue(path, plan, result, checked, eligible):
    ready = []
    waiting = False
    for phase in plan["phases"]:
        key = phase["id"]
        item = current(plan, key)
        if not item or not set(phase["specs"]) <= eligible:
            waiting = True
        if not item:
            continue
        entry = verified_entry(path, item)
        if not entry or not checked(plan, key, item["revision"]):
            result.update(state="needs_recheck", ready=[], accepted=[], active={}, invalid_delivery=key)
            return []
        if not waiting and item["review"] != "approved":
            ready.append({k: item[k] for k in ("id", "version", "created", "summary", "try", "review")})
            ready[-1].update(path=str(entry), outcome=phase["outcome"])
    return ready


def review(plan, report, action, args):
    key, version, *values = args
    queue = report.get("review_queue")
    require(queue and key == queue[0]["id"] and version == str(queue[0]["version"]), "not the next review")
    require(not queue[0].get("preview_only"), "unsealed archive: revalidate before review")
    item = current(plan, key)
    if action == "present":
        require(not values)
        item["review"] = "presented"
        return
    require(item["review"] == "presented", "present this version first")
    verdict, reason = values
    require(verdict in ("approve", "changes") and reason.strip(), "missing decision")
    item.update(review="approved" if verdict == "approve" else "changes", decision=reason)
    if verdict == "changes":
        return next(phase["specs"] for phase in plan["phases"] if phase["id"] == key)


def invalidate(plan, graph, order, key):
    """Keep distinct packages. Recheck later bundles that include changed material."""
    affected = {key}
    sources = []
    for phase in plan["phases"]:
        item = current(plan, phase["id"])
        source = Path(item["source"]) if item else None
        if source and any(source.is_relative_to(old) or old.is_relative_to(source) for old in sources):
            affected.update(phase["specs"])
        for child in order:
            if child in phase["specs"] and affected.intersection(graph[child]):
                affected.add(child)
        if affected.intersection(phase["specs"]):
            if item:
                item["superseded"] = True
                sources.append(source)
            plan["runs"].pop(phase["id"], None)
    return affected
