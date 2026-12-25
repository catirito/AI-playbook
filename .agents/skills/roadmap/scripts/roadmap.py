"""Coordinate project priorities, goal execution and reviewable deliveries."""
import fcntl
import hashlib
import json
import os
import re
import runpy
import sys
import subprocess
import tempfile
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


CHECKER = Path(__file__).resolve().parents[2] / "execute-goal/scripts/check.py"
if not CHECKER.is_file() or CHECKER.resolve() != CHECKER:
    sys.exit("hold: missing trusted execution checker")
checker = runpy.run_path(str(CHECKER))
hold, unique_fields = checker["hold"], checker["unique_fields"]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def text(value):
    return isinstance(value, str) and value.strip()


def fields(record, required):
    return isinstance(record, dict) and set(record) == set(required.split())


def strings(items):
    return isinstance(items, list) and all(map(text, items)) and len(items) == len(set(items))


ROLES = {"coordinator", "developer"}


def risky(assessments):
    return any(impact == "risk" for impact, reason in assessments.values())


def proof(record, criteria, owners, scope=None):
    common = "revision review reviewer tested reviewed evidence "
    if scope:
        require(fields(record, common + "scope functional journey"), "invalid full review")
        require(record["scope"] == scope, "wrong review scope")
        require(record["functional"] == "approve", "functional approval required")
        require(text(record["journey"]), "missing observed journey")
    else:
        require(fields(record, common + "product_owner product_reviewed"), "invalid acceptance")
        require(record["product_owner"] == "approve", "need Product Owner approval")
        require(record["product_reviewed"] == record["revision"], "stale product review")
    require(text(record["reviewer"]) and record["reviewer"].strip() not in owners, "need independent reviewer")
    decision = {key: record[key] for key in ("revision", "tested", "reviewed", "review", "evidence")}
    reason = hold(dict(decision, mode="autonomous", approved=True, grants=[], action="local", criteria=criteria))
    require(not reason, reason)


def phases(plan):
    return plan.get("phases", plan.get("stages", []))


def validate_entry(entry, criteria, scope):
    require(isinstance(entry, dict) and strings(entry.get("risks")), "invalid risk record")
    if fields(entry, "status reason risks"):
        require(entry["status"] in ("blocked", "open") and text(entry["reason"]), "invalid reason")
        return
    required = "owner status assessments design acceptance snapshot risks"
    if "start_decision" in entry:
        required += " start_decision"
        require(text(entry["start_decision"]), "missing start decision")
    if "base" in entry:
        required += " base"
        require(text(entry["base"]), "invalid reservation base")
    require(fields(entry, required)
            and text(entry["snapshot"]) and text(entry["owner"]) and entry["owner"] == entry["owner"].strip()
            and entry["status"] in ("claimed", "started", "accepted"), "invalid claim")
    if entry["status"] == "accepted":
        proof(entry["acceptance"], criteria, {entry["owner"]}, scope)
    else:
        require(entry["acceptance"] is None, "unexpected acceptance")
    assessments, design = entry["assessments"], entry["design"]
    require(isinstance(assessments, dict) and assessments.keys() <= ROLES, "invalid assessor")
    for item in assessments.values():
        require(isinstance(item, list) and len(item) == 2 and item[0] in ("clear", "risk")
                and text(item[1]), "invalid assessment")
    require(not risky(assessments) or entry["risks"], "missing risk")
    require(isinstance(design, list), "invalid design")
    if design:
        require(len(design) == 3 and all(map(text, design))
                and design[0].strip() != design[1].strip(), "need distinct alternatives and rationale")
    if entry["status"] != "claimed":
        require(assessments.keys() == ROLES, "need both assessments")
        require(not entry["risks"] or design, "need Architect evaluation")


def validate_phases(plan, specs, graph):
    phases = plan.get("phases", plan.get("stages"))
    require(isinstance(phases, list) and (phases or "planning" in plan), "invalid phases")
    ids, membership = set(), {}
    for index, phase in enumerate(phases):
        require(fields(phase, "id outcome specs after") and text(phase["id"])
                and re.fullmatch(r"P[0-9]{3,}", phase["id"]) and text(phase["outcome"])
                and phase["specs"] and strings(phase["specs"])
                and phase["after"] in ("continue", "review", "authorize"), "invalid phase")
        require(phase["id"] not in ids, "duplicate phase")
        ids.add(phase["id"])
        for key in phase["specs"]:
            require(key in specs, "unknown phase spec")
            require(key not in membership, "duplicate phase membership")
            membership[key] = index
    releases = plan["releases"]
    require(isinstance(releases, dict) and releases.keys() <= ids
            and all(map(text, releases.values())), "invalid release decision")
    eligible = True
    for phase in phases:
        eligible = eligible and all(plan["work"].get(key, {}).get("status") == "accepted"
                                    for key in phase["specs"])
        if "phases" in plan and phase["after"] == "review":
            require(phase["id"] not in releases, "use explicit review feedback")
            continue
        if phase["id"] in releases:
            require(eligible and phase["after"] != "continue", "premature release")
        elif phase["after"] != "continue":
            eligible = False
    require(membership.keys() == specs.keys(), "missing spec from phases")
    for key, deps in graph.items():
        require(all(membership[dep] <= membership[key] for dep in deps),
                "dependency on a later phase")


def evidence_digest(name):
    item = Path(name)
    require(item.parts and not item.is_absolute() and ".." not in item.parts
            and ".git" not in item.parts and not item.is_symlink()
            and all(not p.is_symlink() for p in item.parents), "unsafe evidence path")
    value = digest(item)
    require(value, "missing or empty evidence")
    return value


def checked(plan, key, revision):
    runs = plan.get("runs", {}).get(key, {})
    if not plan.get("checks") or not isinstance(runs, dict) or runs.keys() != plan["checks"].keys():
        return False
    for run in runs.values():
        if not fields(run, "revision evidence") or run["revision"] != revision or not isinstance(run["evidence"], dict):
            return False
        try:
            if any(evidence_digest(f) != h for f, h in run["evidence"].items()):
                return False
        except (ValueError, OSError):
            return False
    return True


def run_check(path, plan, args, current, revision, directory):
    key, label, *values = args
    require(revision and label in plan.get("checks", {}), "declare tracked checks")
    boundary = values.index("--")
    files, command = values[:boundary], values[boundary + 1:]
    require(command == plan["checks"][label], "unexpected check command")
    require(current["active"].get(key, {}).get("status") == "started" or
            (current["state"] == "awaiting_delivery" and current["phase"]["id"] == key) or
            (key == plan["goal"] and current["state"] == "awaiting_acceptance"),
            "check requires active work or integrated acceptance")
    runs = plan.setdefault("runs", {}).setdefault(key, {})
    # Invalidate first. Interruption or a failing rerun must never leave a pass.
    runs[label] = {"pending": os.urandom(16).hex()}
    save(path, plan)
    fcntl.flock(directory, fcntl.LOCK_UN)
    try:
        # Only the operator's explicit argv can run. Never interpolate a manifest into a shell.
        result = subprocess.run(command, stdin=subprocess.DEVNULL, stdout=sys.stderr,
                                env=dict(os.environ, ROADMAP_SCOPE=key))
    finally:
        fcntl.flock(directory, fcntl.LOCK_EX)
    require(result.returncode == 0, "required check failed")
    require(json.loads(path.read_text(), object_pairs_hook=unique_fields) == plan,
            "plan changed during check")
    require(file_revision(path, plan)[0] == revision, "changed during check")
    runs[label] = {"revision": revision, "evidence": {f: evidence_digest(f) for f in files}}
    save(path, plan)
    return {"target": key, "check": label, "revision": revision}


def review_phase(plan, phase, record, revision):
    members = phase["specs"]
    owners = {plan["work"][key]["owner"] for key in members}
    criteria = {name for epic in plan["epics"] for spec in epic["specs"]
                if spec["id"] in members for name in spec["criteria"]}
    proof(record, sorted(criteria), owners, phase["id"])
    require(record["revision"] == revision, "stale phase review")


def dependencies(plan, specs):
    if "planning" in plan:
        return planning["dependencies"](plan)
    return {key: spec["depends_on"] for key, spec in specs.items()}


def validate(plan):
    require(isinstance(plan, dict), "invalid goal")
    work = plan.setdefault("work", {})
    closure = plan.setdefault("closure", None)
    required = "goal approved checkpoint criteria epics work closure"
    flow = "workflow" in plan
    if flow:
        require(plan["workflow"] == "F" and "phases" in plan and
                plan.get("mode") in ("guided", "autonomous", "checkpoints"), "invalid F plan")
        required += " workflow mode"
    progressive = "planning" in plan
    if progressive:
        require(flow and plan["planning"] == "progressive", "invalid planning mode")
        required += " planning"
    if "phases" in plan or "stages" in plan:
        require(not ("stages" in plan and "phases" in plan), "mixed phase formats")
        if "phases" in plan:
            require("inputs" in plan and "checks" in plan, "phases need inputs and checks")
            required += " phases deliveries releases"
            if "archive_id" in plan:
                require(closure is not None and text(plan["archive_id"]), "invalid archive")
                required += " archive_id"
            plan.setdefault("deliveries", {})
        else:
            required += " stages releases"
        plan.setdefault("releases", {})
    if "baselines" in plan:
        pins = plan["baselines"]
        require("phases" in plan and isinstance(pins, dict) and pins and all(
            re.fullmatch(r"G[0-9]{3,}", key) and key != plan.get("goal") and text(value)
            and re.fullmatch(r"[a-f0-9]{64}", value) for key, value in pins.items()),
            "invalid baseline dependency")
        required += " baselines"
    if "inputs" in plan:
        required += " inputs verified"
        require(plan["inputs"] and strings(plan["inputs"]), "invalid inputs")
        plan.setdefault("verified", None)
    if "checks" in plan:
        required += " checks runs"
        checks = plan["checks"]
        require("inputs" in plan and isinstance(checks, dict) and checks and all(
            text(label) and isinstance(argv, list) and argv and all(map(text, argv))
            for label, argv in checks.items()), "invalid checks")
        require(isinstance(plan.setdefault("runs", {}), dict), "invalid check records")
    require(fields(plan, required)
            and text(plan["goal"]) and re.fullmatch(r"G[0-9]{3,}", plan["goal"])
            and type(plan["approved"]) is bool
            and plan["checkpoint"] in ("none", "pending", "approved")
            and isinstance(plan["epics"], list) and plan["epics"], "invalid goal")
    require(plan["criteria"] and strings(plan["criteria"]), "invalid goal criteria")
    epics, specs, paths = set(), {}, set()
    for epic in plan["epics"]:
        schema = "id specs priority criteria depends_on" if progressive else "id specs"
        require(fields(epic, schema) and text(epic["id"]) and re.fullmatch(r"E[0-9]{3,}", epic["id"])
                and isinstance(epic["specs"], list) and (progressive or epic["specs"]), "invalid epic")
        require(epic["id"] not in epics, "duplicate epic")
        epics.add(epic["id"])
        for spec in epic["specs"]:
            schema = "id path depends_on criteria"
            if flow:
                schema += " challenge"
                finding = spec.get("challenge")
                require(isinstance(finding, list) and len(finding) == 2 and
                        finding[0] in ("clear", "risk") and text(finding[1]), "missing planning challenge")
            require(fields(spec, schema) and text(spec["id"])
                    and re.fullmatch(r"S[0-9]{3,}", spec["id"]) and text(spec["path"]), "invalid spec")
            require(spec["id"] not in specs, "duplicate spec")
            require(strings(spec["depends_on"]), "invalid or duplicate dependency")
            require(spec["criteria"] and strings(spec["criteria"]), "invalid spec criteria")
            path = Path(spec["path"])
            require(not path.is_absolute() and ".." not in path.parts
                    and path.resolve().is_relative_to(Path.cwd())
                    and path.resolve() not in paths, "unsafe or duplicate spec path")
            paths.add(path.resolve())
            specs[spec["id"]] = spec
    if progressive:
        planning["validate"](plan)
        for epic in plan["epics"]:
            missing = planning["missing"](epic)
            require(not closure or not missing, "unfinished epic")
    graph = dependencies(plan, specs)
    for key, prerequisites in graph.items():
        require(set(prerequisites) <= specs.keys(), f"unknown dependency in {key}")
    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as exc:
        raise ValueError("dependency cycle: " + " -> ".join(exc.args[1])) from exc
    require(isinstance(work, dict) and work.keys() <= specs.keys(), "invalid work")
    for key, entry in work.items():
        if isinstance(entry, dict) and "phase" in entry and "status" not in entry:
            entry["status"] = entry.pop("phase")
        validate_entry(entry, specs[key]["criteria"], key if flow else None)
        if flow and "owner" in entry:
            require(entry["assessments"].get("coordinator") == specs[key]["challenge"],
                    "planning challenge changed, restore it before reopening")
        if plan.get("mode") == "guided" and "owner" in entry:
            require(text(entry.get("start_decision")), "need explicit start")
    if "phases" in plan or "stages" in plan:
        validate_phases(plan, specs, graph)
        if "phases" in plan:
            deliveries["validate"](plan)
            if flow:
                for phase in plan["phases"]:
                    item = deliveries["current"](plan, phase["id"])
                    if item:
                        require(all(work.get(key, {}).get("status") == "accepted" for key in phase["specs"]),
                                "phase missing accepted work")
                        review_phase(plan, phase, item["assessment"], item["revision"])
    covered = {item for spec in specs.values() for item in spec["criteria"]}
    require(covered <= set(plan["criteria"]), "unknown goal criteria")
    if not progressive or closure is not None:
        require(covered >= set(plan["criteria"]), "uncovered goal criteria")
    if "inputs" in plan:
        accepted = [item["acceptance"]["revision"] for item in work.values() if item["status"] == "accepted"]
        require((not accepted and plan["verified"] is None) or (accepted and text(plan["verified"])),
                "missing verified revision")
        require(sum(item["status"] in ("claimed", "started") for item in work.values()) <= 1,
                "multiple tracked reservations")
        if closure is not None:
            require(isinstance(closure, dict) and closure.get("revision") == plan["verified"],
                    "stale closure")
    if closure is not None:
        require(len(work) == len(specs) and all(item["status"] == "accepted" for item in work.values()),
                "unfinished goal")
        proof(closure, plan["criteria"], {item["owner"] for item in work.values()},
              plan["goal"] if flow else None)
    return specs, order


GOAL_FOLDER = re.compile(r"(G[0-9]{3,})(?:-.+)?")
EPIC_FOLDER = re.compile(r"(E[0-9]{3,})(?:-.+)?")


def check_epic_documents(path, plan):
    root = path.resolve().parent / "epics"
    require(not root.is_symlink(), "unsafe epics directory")
    if "planning" in plan:
        require(digest(path.with_name("goal.md")), "missing goal brief")
    planned = {epic["id"] for epic in plan["epics"]}
    seen = {}
    for folder in sorted(root.iterdir()) if root.is_dir() else ():
        match = EPIC_FOLDER.fullmatch(folder.name)
        if not match:
            continue
        require(not folder.is_symlink(), "unsafe epic directory")
        document = folder / "epic.md"
        require(not document.is_symlink(), "unsafe epic document")
        if document.is_file():
            key = match[1]
            require(key not in seen, f"duplicate epic document {key}")
            require(key in planned, f"unplanned epic {key}")
            seen[key] = document.relative_to(Path.cwd())
    for epic in plan["epics"]:
        if plan.get("workflow") == "F":
            doc = seen.get(epic["id"])
            require(doc and digest(doc) and any(doc.is_relative_to(Path(i)) for i in plan["inputs"]),
                    "missing tracked epic")
        for spec in epic["specs"]:
            location = Path(spec["path"]).resolve()
            for parent in location.parents:
                if parent.name == "epics" and GOAL_FOLDER.fullmatch(parent.parent.name):
                    require(parent == root, f"wrong goal for {spec['id']}")
                    break
            if plan.get("workflow") == "F":
                require(location.is_relative_to(doc.resolve().parent / "specs"), "wrong epic for " + spec["id"])
            if location.is_relative_to(root):
                name = location.relative_to(root).parts
                match = EPIC_FOLDER.fullmatch(name[0]) if name else None
                require(not match or match[1] == epic["id"], f"wrong epic for {spec['id']}")

    return seen


def handoff(plan, documents, specs, current, key):
    require(key in current["active"], "no active reservation")
    epic = next(e["id"] for e in plan["epics"] if specs[key] in e["specs"])
    path = documents.get(epic)
    require(path and digest(path), "missing epic context")
    require(any(path.is_relative_to(Path(name)) for name in plan.get("inputs", [])), "track the epic in inputs")
    return {"goal": plan["goal"], "epic": {"id": epic, "path": str(path)}, "spec": specs[key],
            "prerequisites": {dep: specs[dep]["path"] for dep in dependencies(plan, specs)[key]},
            "reservation": current["active"][key], "risks": plan["work"][key]["risks"]}


def approval(plan):
    if not plan["approved"]:
        return "awaiting_approval"
    if plan["checkpoint"] == "pending":
        return "awaiting_checkpoint"


def digest(path):
    if path.is_file() and path.resolve().is_relative_to(Path.cwd()):
        data = path.read_bytes()
        if data.strip():
            return hashlib.sha256(data).hexdigest()


def snapshots(path, plan, specs):
    goal = digest(path.with_name("goal.md"))
    result = {}
    if "planning" in plan:
        # Keep changing priorities and future phase registrations out of prior approvals.
        scope = sorted((e["id"], e["criteria"], e["depends_on"]) for e in plan["epics"])
        graph = dependencies(plan, specs)
    for key, spec in specs.items():
        doc = digest(Path(spec["path"]))
        if goal and doc:
            data = [plan["goal"], plan["criteria"], goal, spec, doc]
            if "phases" in plan or "stages" in plan:
                data.append(next(phase for phase in phases(plan) if key in phase["specs"]))
            if "planning" in plan:
                data.extend([scope, graph[key]])
            result[key] = hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()
    return result


def file_revision(path, plan, index=None, additions=frozenset(), skipped=None, preserved=None):
    if "inputs" not in plan:
        return None, False
    present = False
    h = hashlib.sha256()
    h.update(json.dumps([plan["goal"], plan["criteria"], sorted(plan["inputs"]),
                         digest(path.with_name("goal.md"))]).encode())

    if "checks" in plan:
        h.update(json.dumps(plan["checks"], sort_keys=True).encode())

    if "baselines" in plan:
        h.update(json.dumps(plan["baselines"], sort_keys=True).encode())

    preserved = preserved or {}

    def include(item, actual):
        nonlocal present
        actual = preserved.get(item, actual)
        require(not actual.is_symlink() and actual.resolve().is_relative_to(Path.cwd()), "unsafe input path")
        require(actual.resolve() != path.resolve() and ".git" not in item.parts, "unsafe input path")
        h.update(str(item).encode() + b"\0")
        if actual.is_dir():
            h.update(b"directory")
            children = {item / child.name for child in actual.iterdir()}
            children.update(root for root in preserved if root.parent == item)
            for child in sorted(children):
                if child in additions:
                    skipped.add(child)
                else:
                    include(child, actual / child.name)
        elif actual.is_file():
            present = True
            content = hashlib.sha256()
            if index and item == index[0]:
                content.update(index[1])
            else:
                with actual.open("rb") as source:
                    for chunk in iter(lambda: source.read(65536), b""):
                        content.update(chunk)
            h.update(b"file" + content.digest())
        else:
            require(not actual.exists(), "unsafe input type")
            h.update(b"absent")

    for name in sorted(plan["inputs"]):
        item = Path(name)
        require(item.parts and not item.is_absolute() and ".." not in item.parts
                and all(not parent.is_symlink() for parent in item.parents), "unsafe input path")
        actual = next((base / item.relative_to(root) for root, base in preserved.items()
                       if item.is_relative_to(root)), item)
        include(item, actual)
    return h.hexdigest(), present


def status(path, plan, specs, order, versions, revision):
    gate = approval(plan)
    ready, blocked, active, accepted = [], {}, {}, set()
    graph = dependencies(plan, specs)
    for key in order:
        entry = plan["work"].get(key)
        missing = [dep for dep in graph[key] if dep not in accepted]
        if gate:
            blocked[key] = gate
        elif key not in versions:
            blocked[key] = "document unavailable"
        elif missing:
            blocked[key] = "waiting for " + ", ".join(missing)
        elif entry and entry["status"] == "blocked":
            blocked[key] = entry["reason"]
        elif not entry or entry["status"] == "open":
            ready.append(key)
        elif entry["snapshot"] != versions[key]:
            blocked[key] = "brief changed, reopen"
        elif entry["status"] == "accepted":
            accepted.add(key)
        else:
            active[key] = {"owner": entry["owner"], "status": entry["status"]}
    if len(accepted) == len(specs):
        state = "complete" if plan["closure"] else "awaiting_acceptance"
    else:
        state = gate or ("ready" if ready else "active" if active else "blocked")
    result = {"goal": plan["goal"], "state": state, "ready": [key for key in specs if key in ready],
              "blocked": blocked, "active": active, "accepted": [key for key in specs if key in accepted]}
    if gate and not specs:
        result["state"] = gate
    if phases(plan):
        limit_to_phase(plan, result)
    result["verification"] = "manual" if revision is None else "tracked"
    if "baselines" in plan:
        result["baselines"] = plan["baselines"]
    if plan["closure"] and (not revision or "stages" in plan):
        result.update(ready=[], active={}, accepted=[], state="needs_recheck")
    closed_specs = result["accepted"] if result["state"] == "complete" else []
    if revision and not gate:
        check_handoff(plan, result, revision)
        stale = [k for k, entry in plan["work"].items() if entry["status"] == "accepted"
                 and not checked(plan, k, entry["acceptance"]["revision"])]
        if plan["closure"] and not checked(plan, plan["goal"], plan["verified"]):
            stale.append(plan["goal"])
        if stale:
            result.update(ready=[], active={}, accepted=[], state="needs_recheck",
                          missing_checks=stale)
    if "phases" in plan:
        deliveries["review_status"](path, plan, result, checked, closed_specs, revision)
    if "planning" in plan:
        planning["report"](plan, result)
    return result


def check_handoff(plan, result, revision):
    work = plan["work"]
    reserved = [key for key, entry in work.items() if entry["status"] in ("claimed", "started")]
    drift = plan["verified"] and revision != plan["verified"]
    if reserved:
        key = reserved[0]
        if work[key]["status"] == "claimed" and work[key].get("base") != revision:
            result["active"].pop(key, None)
            result["blocked"][key] = "files changed before start, reopen"
        for other in result["ready"]:
            result["blocked"][other] = "reserved workspace"
        result.update(ready=[], state="active" if result["active"] else "blocked")
    elif drift:
        # No per-file provenance after unowned edits. Reopening a consumer cannot
        # validate the producer, even when both previously passed together.
        for key in result["ready"] + result["accepted"]:
            result["blocked"][key] = "changed inputs, recheck verified work"
        result.update(ready=[], state="needs_recheck", accepted=[])


def limit_to_phase(plan, result):
    phases = plan.get("phases", plan.get("stages"))
    accepted = set(result["accepted"])
    waiting = None
    for index, phase in enumerate(phases):
        if not accepted.issuperset(phase["specs"]):
            break
        if "phases" in plan and not deliveries["current"](plan, phase["id"]):
            waiting = "awaiting_delivery"
            break
        if "phases" in plan and phase["after"] == "review":
            if deliveries["current"](plan, phase["id"])["review"] == "approved":
                continue
        if phase["after"] != "continue" and phase["id"] not in plan["releases"]:
            waiting = "awaiting_feedback" if phase["after"] == "review" else "awaiting_authorization"
            break
    result["phase"] = phase
    result["next"] = phases[index + 1] if index + 1 < len(phases) else None
    if approval(plan):
        return
    for later in phases[index + 1:]:
        for key in later["specs"]:
            if key in result["ready"]:
                result["ready"].remove(key)
            result["active"].pop(key, None)
            if key not in accepted:
                previous = result["blocked"].get(key)
                wait = "waiting for " + phase["id"]
                result["blocked"][key] = f"{wait} ({previous})" if previous else wait
    if waiting:
        result["state"] = waiting
    elif result["state"] in ("ready", "active", "blocked"):
        result["state"] = "ready" if result["ready"] else "active" if result["active"] else "blocked"


def change(plan, specs, order, versions, current, action, args, revision):
    if action in ("present", "feedback"):
        reopen = deliveries["review"](plan, current, action, args)
        for key in reopen or ():
            change(plan, specs, order, versions, current, "reopen", [key, args[-1]], revision)
        return
    if action == "resume":
        require("phases" not in plan or current["state"] != "awaiting_feedback", "record version feedback")
        phase_id, decision = args
        require(current["state"] in ("awaiting_feedback", "awaiting_authorization")
                and current["phase"]["id"] == phase_id, "no matching pending phase")
        require(text(decision), "missing user decision")
        plan["releases"][phase_id] = decision
        return
    if action == "close":
        require(not args, "unexpected arguments")
        require(current["state"] != "complete", "goal complete")
        require(current["state"] == "awaiting_acceptance", "unfinished goal")
        plan["closure"] = json.load(sys.stdin, object_pairs_hook=unique_fields)
        require(plan["closure"] is not None, "missing acceptance")
        return
    key, *values = args
    work = plan["work"]
    risks = work.get(key, {}).get("risks", [])
    if action in ("reopen", "block"):
        reason, = values
        require(text(reason), "missing reason")
        if action == "block":
            require(key in current["ready"] or key in current["active"], "not ready or active")
            work[key] = {"status": "blocked", "reason": reason, "risks": risks}
        else:
            require(key in work, "unknown work")
            work[key] = {"status": "open", "reason": reason, "risks": risks}
            graph = dependencies(plan, specs)
            affected = deliveries["invalidate"](plan, graph, order, key) if "phases" in plan else {key}
            for child in order:
                if child != key and (child in affected or affected.intersection(graph[child])):
                    affected.add(child)
                    if child in work and work[child]["status"] != "blocked":
                        work[child] = {"status": "open", "reason": f"reopened {key}",
                                       "risks": work[child]["risks"]}
            invalidate = False
            for phase in phases(plan):
                if invalidate:
                    for later in phase["specs"]:
                        item = work.get(later)
                        if item and item["status"] in ("claimed", "started"):
                            work[later] = {"status": "open", "reason": f"paused for {key}",
                                           "risks": item["risks"]}
                if key in phase["specs"]:
                    invalidate = True
                if invalidate:
                    plan["releases"].pop(phase["id"], None)
            if "inputs" in plan and not any(item["status"] == "accepted" for item in work.values()):
                plan["verified"] = None
            plan["closure"] = None
            plan.pop("archive_id", None)
        return
    if action == "claim":
        if plan.get("mode") == "guided":
            require(len(values) == 3 and values[1] == "--go" and text(values[2]), "need explicit start")
            owner = values[0]
        else:
            owner, = values
        require(key in current["ready"], "not ready")
        require(text(owner), "missing owner")
        work[key] = {"owner": owner, "status": "claimed", "assessments": {}, "design": [],
                     "acceptance": None, "snapshot": versions[key], "risks": risks}
        if plan.get("workflow") == "F":
            finding = specs[key]["challenge"]
            work[key]["assessments"]["coordinator"] = finding
            if finding[0] == "risk" and finding[1] not in risks:
                risks.append(finding[1])
        if plan.get("mode") == "guided":
            work[key]["start_decision"] = values[2]
        if revision:
            work[key]["base"] = revision
        return
    require(key in current["active"], "no active reservation")
    entry = work[key]
    assessments = entry["assessments"]
    if action == "assess":
        role, impact, reason = values
        require("workflow" not in plan or role == "developer", "planning challenge is immutable")
        require(impact == "risk" or assessments.get(role, [None])[0] != "risk", "risk already recorded")
        require(impact == "risk" or entry["status"] == "claimed", "already started")
        assessments[role] = [impact, reason]
        if revision and entry["status"] == "started":
            entry["base"] = revision
        if impact == "risk" and reason not in risks:
            risks.append(reason)
        entry.update(status="claimed", design=[])
    elif action == "design":
        require(entry["status"] == "claimed" and risks, "no pending risk")
        require(assessments.keys() == ROLES, "need both assessments")
        require(values, "missing design")
        entry["design"] = values
    elif action == "start":
        owner, = values
        require(owner == entry["owner"], "wrong owner")
        require(entry["status"] == "claimed", "already started")
        entry["status"] = "started"
    elif action == "accept":
        require(not values, "unexpected arguments")
        require(entry["status"] == "started", "not started")
        entry.update(status="accepted", acceptance=json.load(sys.stdin, object_pairs_hook=unique_fields))
    else:
        raise ValueError("unknown command")


def save(path, plan):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as out:
        temporary = Path(out.name)
        try:
            json.dump(plan, out, indent=2)
            out.write("\n")
            out.flush()
            os.fsync(out.fileno())
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)


def helper(name):
    file = Path(__file__).resolve().with_name(name)
    require(file.is_file() and not file.is_symlink(), "missing trusted roadmap helper")
    return runpy.run_path(str(file))


deliveries = helper("versions.py")
planning = helper("planning.py")


def historical_goal(path, plan, specs, order, versions, history):
    index, additions, receipts, mirrors = history
    require(plan["closure"] and "phases" in plan, f"need a closed goal: {plan['goal']}")
    inputs = list(map(Path, plan["inputs"]))
    require(not any(receipts.is_relative_to(item) or item.is_relative_to(receipts) for item in inputs),
            "keep historical receipts outside inputs")
    require(additions.isdisjoint(inputs), "cannot omit an explicit input")
    require(not any(root.is_relative_to(path.parent) or path.parent.is_relative_to(root) for root in mirrors),
            "keep producer briefs, ledgers and packages live")
    skipped = set()
    revision, present = file_revision(path, plan, index, additions, skipped, mirrors)
    require(present and revision == plan["verified"], f"historical revision differs: {plan['goal']}")
    restored = status(path, plan, specs, order, versions, revision)
    require(restored["state"] == "complete" and restored.get("archive_revision") == revision,
            f"historical closure or evidence is invalid: {plan['goal']}")
    evidence = {Path(name) for runs in plan["runs"].values() if isinstance(runs, dict)
                for run in runs.values() if isinstance(run, dict) and isinstance(run.get("evidence"), dict)
                for name in run["evidence"]}
    require(not any(item.is_relative_to(root) for root in mirrors for item in evidence),
            "keep referenced evidence live")
    require(all(deliveries["verified_entry"](path, item)
                for packages in plan["deliveries"].values() for item in packages[:-1]),
            f"historical package is invalid: {plan['goal']}")
    return {"goal": plan["goal"], "archive": deliveries["archive_id"](plan),
            "sealed": restored.get("archive_id"), "baselines": plan.get("baselines", {}),
            "omitted": sorted(map(str, skipped)),
            "preserved": sorted(str(root) for root in mirrors if any(root.is_relative_to(item) for item in inputs))}


def read_goal(filename, history=None):
    return run(filename, "status", [], history, project_read=True)


def run(filename, action, args, history=None, project_read=False):
    path = Path(filename)
    require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(Path.cwd()),
            "invalid manifest path")
    if action == "project":
        require(not args, "unexpected arguments")
        return helper("project.py")["project_status"](path, read_goal)
    if action == "pin-history":
        return helper("project.py")["pin_history"](path, read_goal, save, deliveries["manifest"], args)
    review = action == "present" or (action == "feedback" and args[2:3] == ["approve"])
    guarded = review or action in ("handoff", "claim", "start", "accept", "deliver", "close", "check", "resume")
    if guarded:
        registered = helper("project.py")["guard_goal"](path, read_goal, review=review)
    # Lock the directory: replacing the JSON file changes its inode.
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        plan = json.loads(path.read_text(), object_pairs_hook=unique_fields)
        specs, order = validate(plan)
        if guarded and "baselines" in plan:
            require(registered == plan["baselines"], "verify baseline dependencies in project index")
        documents = check_epic_documents(path, plan)
        versions = snapshots(path, plan, specs)
        if history is not None:
            return historical_goal(path, plan, specs, order, versions, history)
        revision, present = file_revision(path, plan)
        if revision and action in ("revision", "accept", "close"):
            require(present, "no deliverable files")
        if action == "revision":
            require(not args and revision, "declare inputs for revision tracking")
            return {"revision": revision}
        current = status(path, plan, specs, order, versions, revision)
        if action == "status":
            require(not args, "unexpected arguments")
            if project_read:
                current["inputs"] = plan.get("inputs", [])
            return current
        if action == "handoff":
            key, = args
            return handoff(plan, documents, specs, current, key)
        if action == "check":
            require(present, "no deliverable files")
            return run_check(path, plan, args, current, revision, directory)
        if action in ("register", "register-phase"):
            require(plan.get("workflow") == "F" and not plan["closure"], "need an open F plan")
            if "planning" in plan:
                require(current["state"] != "needs_recheck", "resolve drift before planning")
                require(current["state"] != "awaiting_delivery", "record pending delivery before planning")
                require(current["state"] in ("ready", "active", "needs_planning", "awaiting_acceptance"),
                        "need planning authority or resolve blocker")
                require(planning["may_plan"](plan), "planning horizon reached")
            request = json.load(sys.stdin, object_pairs_hook=unique_fields)
            if action == "register-phase":
                require("planning" in plan and not args, "need an open progressive plan")
                keys, owners = planning["register_phase"](plan, request)
            else:
                epic_id, phase_id, outcome = args
                epic = next((e for e in plan["epics"] if e["id"] == epic_id), None)
                require(epic, "unknown epic")
                require(isinstance(request, dict) and text(request.get("id")), "invalid spec")
                keys = [request["id"]]
                epic["specs"].append(request)
                plan["phases"].append(dict(id=phase_id, outcome=outcome, specs=keys, after="continue"))
            specs, order = validate(plan)
            if action == "register-phase" and current["next_epic"]:
                require(current["next_epic"] in owners, f"include next epic {current['next_epic']}")
            check_epic_documents(path, plan)
            versions = snapshots(path, plan, specs)
            require(all(key in versions for key in keys), "missing brief")
        elif action == "deliver":
            key, = args
            require(current["state"] == "awaiting_delivery" and current["phase"]["id"] == key,
                    "no matching delivery")
            require(checked(plan, key, revision), "missing or stale required checks")
            request = json.load(sys.stdin, object_pairs_hook=unique_fields)
            if plan.get("workflow") == "F":
                require(isinstance(request, dict), "expected phase package")
                assessment = request.pop("assessment", None)
                review_phase(plan, current["phase"], assessment, revision)
            deliveries["publish"](path, plan, current["phase"], revision, request)
            if plan.get("workflow") == "F":
                deliveries["current"](plan, key)["assessment"] = assessment
            require(file_revision(path, plan)[0] == revision, "changed during delivery")
        else:
            change(plan, specs, order, versions, current, action, args, revision)
        if "runs" in plan and (action in ("reopen", "claim", "block", "assess") or
                               (action == "feedback" and args[2] == "changes")):
            for name in list(plan["runs"]):
                if not name.startswith("P") and plan["work"].get(name, {}).get("status") != "accepted":
                    plan["runs"].pop(name)
        if revision and action in ("accept", "close"):
            record = plan["closure"] if action == "close" else plan["work"][args[0]]["acceptance"]
            require(isinstance(record, dict) and record.get("revision") == revision, "stale files")
            key = args[0] if action == "accept" else plan["goal"]
            require(checked(plan, key, revision), "missing or stale required checks")
            plan["verified"] = revision
        validate(plan)
        if action == "close":
            require(revision and "checks" in plan, "migrate to tracked checks before closing")
            require("stages" not in plan, "migrate legacy stages to reviewable phases")
            if "phases" in plan:
                plan["archive_id"] = deliveries["archive_id"](plan)
        result = status(path, plan, specs, order, versions, revision)
        save(path, plan)
        return result
    finally:
        os.close(directory)


def brief(report):
    """Shorten the coordinator's view only after all guards and writes."""
    result = report.copy()
    if "review_queue" in result:
        queue = result.pop("review_queue")
        result["reviews"] = len(queue)
        if queue:
            result["head"] = {k: queue[0][k] for k in ("goal", "id", "version", "review", "preview_only") if k in queue[0]}
    if "goals" in result:
        result["goals"] = {g["id"]: g["state"] for g in result["goals"]}
    for key in ("phase", "next"):
        if result.get(key):
            result[key] = result[key]["id"]
    return result


if __name__ == "__main__":
    try:
        filename, action, *args = sys.argv[1:]
        compact = action == "--brief"
        if compact:
            action, *args = args
        report = run(filename, action, args)
        print(json.dumps(brief(report) if compact else report))
    except (ValueError, RuntimeError, OSError) as exc:
        sys.exit(f"hold: {exc}")
