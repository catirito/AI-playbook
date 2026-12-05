---
name: implement
description: Deliver a selected specification or execute ready work from a task plan, verifying each outcome and continuing as dependencies clear.
---

# Implement

Read the selected spec, the destination project's instructions, and the task plan if one was handed over. Follow the plan's source link to the actual spec. Identify the outcome, scope and acceptance checks before editing. For a small spec selected for direct delivery, work from its criteria without generating a task list.

## Deliver one outcome

Use the agreed public interface. When a material design choice spans components or changes their responsibilities, read and apply [Architect](../architect/SKILL.md) before writing the affected code. Carry the chosen design into the next TDD cycle. Ask about an unresolved choice only if it changes the promised outcome or prevents safe progress.

Apply [TDD](../tdd/SKILL.md) to features, bug fixes and changes in observable behaviour. Run focused tests and relevant type checks as the work progresses. For documentation or configuration changes, exercise the affected path or inspect the resulting artifact. Verify the acceptance criteria where the user or caller observes the outcome. At the end of the requested scope, run the project's relevant regression suite and report any checks that could not run. Follow the project's and user's Git instructions.

## Advance a task plan

- Read the current plan before selecting work. A task is ready when it is within the requested scope, unfinished, available to this agent, and every named prerequisite has a verified outcome. A material unresolved decision or missing external input blocks only the affected work.
- Start a ready task immediately. If several qualify, use plan order as a tie-breaker. If resuming interrupted work, inspect the existing changes and evidence before continuing. Leave work already owned by another agent with that owner.
- After verifying the task's acceptance checks, record completion and concise evidence against its existing ID. If a check fails, investigate and retry within scope. If progress is blocked, record the specific missing condition and keep the task open. Preserve other entries and user edits.
- Reread the plan after each completion or observed blocker change. Start the next ready task automatically in the same run, including tasks just unlocked by a prerequisite. Continue independent work around blockers. If all remaining work is blocked, report what would unblock it. On resumption, reread the plan and current evidence before choosing the next task.
- Finish by reporting the verified outcomes, their checks and any open work. A completed task stays completed on subsequent runs unless new evidence invalidates its result.

## Commit the completed work

Once the implementation is complete, make one local commit. A blocked task or a missing required check keeps the run open. Recheck completion when work resumes.

Review the diff and commit only changes that belong to this delivery, including its task status updates where applicable. Preserve unrelated changes in both the working tree and the index. If the delivery is already committed, verify the existing commit and reuse it. Report the commit hash and subject with the verification results. Pushing requires a separate request.
