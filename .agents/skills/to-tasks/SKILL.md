---
name: to-tasks
description: Turn an existing project specification into a local Markdown task list with verifiable outcomes and dependencies, then hand ready tasks to Implement unless the user requests planning only.
---

# Plan the work from a specification

Open the specification the user named or the one already established in the conversation. If several files could be the source, resolve the ambiguity before writing. Read the destination project's instructions and the whole specification, including exclusions and open decisions. Keep the specification unchanged.

## Find useful units of delivery

Start from what someone should be able to observe when the work is done. Keep one task if one demonstration covers the change. Split when a smaller outcome can be delivered and verified on its own. For each task, give it a stable identifier, name the outcome, and state how to check it. Cite the relevant criterion, section or phrase from the spec. Use its actual wording or identifiers when precision matters.

Record a dependency only when another task produces something this task needs. Name the prerequisite by ID and say what it supplies. A preferred sequence alone does not create a dependency. Check that every referenced task exists, that the dependencies have no cycles, and that the tasks together cover the agreed outcomes. Keep material unknowns separate and indicate which task they affect. Ask only when a missing decision prevents a useful breakdown.

## Save the local plan

Follow the project's conventions for format, language and location. By default, write `tasks.md` beside the source `spec.md` and include a relative link to the actual specification. Use the user's language if the project has no language convention.

Read any existing task list before editing. If it belongs to this spec, match entries by outcome, reuse their IDs and preserve progress, notes and user edits. Add only missing work. Leave a current list untouched. If new wording conflicts with recorded work or the target belongs to another spec, resolve the conflict with the user before replacing anything.

Read back the saved plan, verify the source link, acceptance checks and dependencies, and share a link to it. Keep the plan local unless the user requested a tracker.

## Start ready work

Once the plan is verified, apply [Implement](../implement/SKILL.md) to the saved plan in the same run. It selects ready tasks, records verified outcomes and rechecks dependencies after each completion. Use this handoff for both new and existing plans. If the user requested planning only, stop after sharing the plan. If they limited execution to particular tasks, pass that scope along.
