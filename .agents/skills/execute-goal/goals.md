# Coordinating a goal in an active session

The main agent coordinates scope, planning and exceptions. Developer owns execution and its records. Preserve authority, checkpoints, budget and rejection count. Use available authorised roles. Never impersonate an assessor. Missing independent evidence leaves its transition pending.

## Agreement

Use the approved goal, explicit corrections and the distinguishing example from [Challenge](../challenge/SKILL.md). Revisit [Define Goal](../define-goal/SKILL.md) only for missing or changed outcomes. Block disputed work before coding, then reopen and reconcile dependants when resolved. Keep proposed scope changes separate. Approval to develop may be in the request. Silence never grants it.

Map each requested outcome and [quality example](../define-project/quality.md) to a criterion and owning epic. Distinguish approved, pending and optional scope. Apply the [capability test](../to-epics/SKILL.md) even for a single delivery. Group the selected specs into demonstrable [phases](../roadmap/SKILL.md). A smaller first release changes sequence only. Show what remains and when. A reserved visual review uses `after: review` on the first usable slice. A suggestion alone creates no pause.

## Planning

For missing planning, reuse discovery decisions. Ask Product Owner only about unresolved product choices and Developer about uncertain feasibility. Apply [To Epics](../to-epics/SKILL.md) to map the full scope. As coordinator, use [Roadmap](../roadmap/SKILL.md) to prioritise goals and all epics before decomposition. Apply [Decompose Epic](../decompose-epic/SKILL.md) only to the selected epic and capabilities needed in the same delivery. Keep a stable ID for each item. Follow existing paths in established projects. For a new project use:

```text
docs/product/vision.md
docs/product/roadmap.md
docs/product/roadmap.json    (multiple planned goals)
docs/goals/G001-slug/goal.md
docs/goals/G001-slug/roadmap.json
docs/goals/G001-slug/epics/E001-slug/epic.md
docs/goals/G001-slug/epics/E001-slug/specs/S001-slug/spec.md
```

Link both ways. Keep a navigable summary and one execution ledger per goal with tracked inputs, dependencies and stable IDs. Document each prerequisite and reason. Verify live contracts on the actual base or pin a [closed archive](../roadmap/session.md#extend-a-delivered-goal). If added files are the only drift from an older closure, check [historical reconstruction](../roadmap/session.md#reconstruct-a-historical-baseline) before reopening its specs. Pin the verified historical dependency explicitly and regression-test inherited behaviour in the extension. Never infer a historical dependency from drift.

## Planning handoff

Formalise each selected spec with [To Spec](../to-spec/SKILL.md) in place, keeping the original example and a self-contained epic. Register the phase atomically. Prepare at most one phase ahead. Keep other epics at capability level. Challenge the premise and record its planning risk before release. Leave unresolved or unapproved work pending. Prefer fresh context after broad planning. The coordinator hands off once per authorised slice to the [development loop](#development-loop). No routine status updates or reassessment by the coordinator.

## Development loop

Use the [session commands](../roadmap/session.md). Give one implementation owner responsibility for the whole authorised slice. Read state on resume, reconcile evidence and prior effects. Use `--brief` on transitions and consume returned state. Select ready work only. After claiming, `handoff S001` gives the epic, brief and direct prerequisites. Never drop dependencies to advance.

Challenge new assumptions and assess risk independently of the planning finding. Either risk triggers [Architect](../architect/SKILL.md) before start. Reassess emerging risks. Ask Product Owner only about unresolved product choices. Pause affected work on conflict or missing authority. Apply [Implement](../implement/SKILL.md) with all mandatory checks. Obtain independent [Code Review](../code-review/SKILL.md) and [Product Review](../product-review/SKILL.md) from Reviewer. Require observed cross-spec journeys for phase and goal. Reuse an assessment only for scopes it explicitly covered on the identical base and revision. Recheck fixes and uncovered criteria. On the third consecutive rejection escalate. Never substitute simulation for required real checks.

Record scope, revision, evidence, decisions and pending checks. Save each demonstrable version with its walkthrough, notify the user and continue authorised work unless a stop applies. Keep unverified candidates clearly separate from approved deliveries. On a stop preserve the blocker and next action. On `needs_planning`, return the next epic and remaining criteria to the coordinator. Preserve prior evidence and continue within authority. No background scheduler is installed.
