"""Planning contracts for goals whose later phases are still open."""
from graphlib import CycleError, TopologicalSorter


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def validate(plan):
    epics = plan["epics"]
    ids = {e["id"] for e in epics}
    assigned = set()
    for epic in epics:
        criteria = epic["criteria"]
        require(type(epic["priority"]) is int and epic["priority"] > 0, "invalid epic priority")
        require(isinstance(criteria, list) and criteria and all(isinstance(c, str) for c in criteria)
                and len(set(criteria)) == len(criteria), "invalid epic criteria")
        assigned.update(criteria)
        deps = epic["depends_on"]
        require(isinstance(deps, list) and all(isinstance(d, str) for d in deps)
                and len(set(deps)) == len(deps) and set(deps) <= ids, "invalid epic dependency")
    require(assigned == set(plan["criteria"]), "incomplete epic coverage")
    try:
        TopologicalSorter({e["id"]: e["depends_on"] for e in epics}).prepare()
    except CycleError as exc:
        raise ValueError("epic dependency cycle: " + " -> ".join(exc.args[1])) from exc


def missing(epic):
    covered = {c for spec in epic["specs"] for c in spec["criteria"]}
    require(covered <= set(epic["criteria"]), "spec outside epic criteria")
    return [c for c in epic["criteria"] if c not in covered]


def dependencies(plan):
    """Expand epic prerequisites at read time and keep the original spec records."""
    by_id = {e["id"]: e for e in plan["epics"]}
    edges = {}
    for epic in plan["epics"]:
        prerequisites = []
        if epic["specs"]:
            for key in epic["depends_on"]:
                prior = by_id[key]
                require(not missing(prior), "unplanned epic prerequisite " + key)
                prerequisites.extend(spec["id"] for spec in prior["specs"])
        for spec in epic["specs"]:
            edges[spec["id"]] = list(dict.fromkeys(spec["depends_on"] + prerequisites))
    return edges


def may_plan(plan):
    pending = sum(not plan["deliveries"].get(p["id"]) or plan["deliveries"][p["id"]][-1]["superseded"]
                  for p in plan["phases"])
    return pending < 2


def register_phase(plan, request):
    require(isinstance(request, dict) and request.keys() == {"id", "after", "outcome", "specs"}
            and isinstance(request["specs"], list) and request["specs"], "invalid phase request")
    epics = {e["id"]: e for e in plan["epics"]}
    keys, owners = [], set()
    for item in request["specs"]:
        require(isinstance(item, dict) and isinstance(item.get("epic"), str)
                and item["epic"] in epics and isinstance(item.get("id"), str), "unknown epic or spec")
        owner = item.pop("epic")
        owners.add(owner)
        epics[owner]["specs"].append(item)
        keys.append(item["id"])
    plan["phases"].append(dict(request, specs=keys))
    return keys, owners


def report(plan, result):
    ordered = sorted(plan["epics"], key=lambda e: (e["priority"], e["id"]))
    ready = set(result["ready"])
    result["ready"] = [s["id"] for e in ordered for s in e["specs"] if s["id"] in ready]
    accepted = set(result["accepted"])
    finished = {e["id"] for e in ordered if not missing(e)
                and all(s["id"] in accepted for s in e["specs"])}
    scheduled = {e["id"] for e in ordered if not missing(e)}
    result["epics"] = []
    result["next_epic"] = None
    for epic in ordered:
        key = epic["id"]
        ids = [s["id"] for s in epic["specs"]]
        remaining = missing(epic)
        if key in finished:
            state = "completed"
        elif not set(epic["depends_on"]) <= finished or result["state"] in (
                "needs_recheck", "awaiting_approval", "awaiting_checkpoint"):
            state = "blocked"
        elif accepted.intersection(ids) or set(result["active"]).intersection(ids):
            state = "in_progress"
        elif set(result["ready"]).intersection(ids):
            state = "ready"
        elif ids:
            state = "blocked"
        else:
            state = "planned"
        if remaining and set(epic["depends_on"]) <= scheduled and not result["next_epic"]:
            result["next_epic"] = key
        result["epics"].append(dict(id=key, priority=epic["priority"], state=state,
                                    depends_on=epic["depends_on"], criteria=epic["criteria"],
                                    specs=ids, unplanned_criteria=remaining))
    if result["state"] == "awaiting_acceptance" and len(finished) != len(ordered):
        result["state"] = "needs_planning" if result["next_epic"] else "blocked"
    if result["state"] not in ("ready", "active", "needs_planning") or not may_plan(plan):
        result["next_epic"] = None
