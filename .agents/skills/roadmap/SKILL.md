---
name: roadmap
description: Prioritise goals and epics, plan the next delivery or present the oldest pending version for feedback.
---

# Roadmap

## Review an existing delivery

Skip planning. For a summary use a single [CLI](scripts/roadmap.py) query: `docs/product/roadmap.json project` or `<goal-plan> status` for one goal without an index. Read the first `review_queue` entry. Report its version, path, trial steps and limits, or an empty queue. Consult other files only for missing or conflicting evidence. A summary records nothing.

Explain that the queue head blocks later approvals. A `preview_only` entry permits inspection until the original inputs and checks are revalidated. Recommend a disposable copy with isolated data for trials. For walkthroughs follow [session commands](session.md). Record presentation only after showing the version and feedback only on explicit response. Stop at the requested review.

## Choose a goal

Read the vision, approved scope, constraints, examples and [epics](../to-epics/SKILL.md) across the project. A proposal stops at order, rationale and open decisions.

Rank goals by value and feasibility. Reuse decisions. Consult Product Owner on unresolved priorities and Developer on uncertain constraints. IDs are stable labels. For multiple goals, link the human roadmap to `docs/product/roadmap.json`. Its `goals` array sets priority. Each entry has `id`, project-relative `path` to a goal plan, `reason` and prerequisite goal IDs in `depends_on`. Run `project` to select eligible work. Track consumer contracts and regression tests in its inputs. Dependencies use live results by default. For extensions sharing files, [pin the accepted archive](session.md#extend-a-delivered-goal) before editing. Reopen affected consumers on contract changes.

## Plan a goal

Follow the [coordinator workflow](../execute-goal/goals.md). Link one [plan](plan.json) beside each goal brief. Preserve existing paths and IDs. Use G, E, S and P with at least three digits for goals, epics, specs and phases. Include every epic once. Assign all criteria to epics and record priority and prerequisite IDs. Resolve cycles before execution.

For new plans use `planning: progressive`. Keep future epics with empty `specs`. Select the highest-priority feasible epic before [decomposition](../decompose-epic/SKILL.md). Use [To Spec](../to-spec/SKILL.md) for each selected brief. Register one demonstrable phase, including cross-epic dependencies where needed. Keep optional scope separate. See [progressive planning](session.md#progressive-planning).

Set `approved` from actual authority. Use `checkpoint: none` unless review of the plan is required, then `pending` until explicitly `approved`. Set `after` per phase.

- `continue` by default. Share every version and continue authorised work in this session.
- `review` to await user feedback before advancing.
- `authorize` to await a new grant.

Declare `inputs` covering product, tests, configuration, relevant references and each individual epic document. Exclude credentials, mutable ledgers, archived versions and caches. Declare trusted mandatory `checks`. Stop at planning when requested.

Use the [session commands](session.md) and [local CLI](scripts/roadmap.py) for transitions. Reconcile files, independent reviews and authority. The ledger cannot authenticate a person, detect undeclared changes or launch background workers.
