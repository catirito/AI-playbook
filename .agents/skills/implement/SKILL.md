---
name: implement
description: Deliver a selected specification or execute ready work from a task plan, verifying each outcome and continuing as dependencies clear.
---

# Implement

Read the selected spec, the destination project's instructions, and the task plan if one was handed over. Follow the plan's source link to the actual spec. Identify the outcome, scope and acceptance checks before editing. For a small spec selected for direct delivery, work from its criteria without generating a task list.

Before editing, identify the destination repository and its intended main branch. Start a delivery branch from the current target base or resume the branch already holding this delivery. Record the base commit. Isolate the delivery from unrelated local commits and uncommitted work.

## Deliver one outcome

Choose the simplest solution that will remain easy to change. For a defect, fix the underlying cause. Before changing shared behaviour or stored data, identify what existing callers and users rely on. Preserve those outcomes unless the agreed scope explicitly changes them.

Before creating a function or component, look for relevant ones in the project. Reuse a suitable implementation to avoid duplicating the same business rule. Keep similar code separate when the resemblance is incidental or the rules evolve independently.

Use the agreed public interface. Keep local, reversible changes on the direct implementation path. When a concrete risk affects a choice within a component, briefly explain the deciding trade-off in the next progress update. Apply [Architect](../architect/SKILL.md) when the choice changes component responsibilities, shared contracts or a design decision that would be costly to reverse. Carry the chosen design into implementation. Ask about an unresolved choice only if it changes the promised outcome or prevents safe progress.

Apply [TDD](../tdd/SKILL.md) to features, bug fixes and changes in observable behaviour. Run focused tests and relevant type checks as the work progresses. For documentation or configuration changes, exercise the affected path or inspect the resulting artifact. Verify the acceptance criteria where the user or caller observes the outcome. At the end of the requested scope, run the project's relevant regression suite and report any checks that could not run. Follow the project's and user's Git instructions.

## Advance a task plan

- Read the current plan before selecting work. A task is ready when it is within the requested scope, unfinished, available to this agent, and every named prerequisite has a verified outcome. A material unresolved decision or missing external input blocks only the affected work.
- Start a ready task immediately. If several qualify, use plan order as a tie-breaker. If resuming interrupted work, inspect the existing changes and evidence before continuing. Leave work already owned by another agent with that owner.
- After verifying the task's acceptance checks, record completion and concise evidence against its existing ID. If a check fails, investigate and retry within scope. If progress is blocked, record the specific missing condition and keep the task open. Preserve other entries and user edits.
- Reread the plan after each completion or observed blocker change. Start the next ready task automatically in the same run, including tasks just unlocked by a prerequisite. Continue independent work around blockers. If all remaining work is blocked, report what would unblock it. On resumption, reread the plan and current evidence before choosing the next task.
- Finish by reporting the verified outcomes, their checks and any open work. A completed task stays completed on subsequent runs unless new evidence invalidates its result.

## Commit the completed work

Once the implementation is complete, make one local commit. A blocked task or a missing required check keeps the run open. Recheck completion when work resumes.

Review the diff and commit only changes that belong to this delivery, including its task status updates where applicable. Preserve unrelated changes in both the working tree and the index. If the delivery is already committed, verify the existing commit and reuse it. Record the commit hash and subject with the verification results.

## Review and publish

1. Apply [Code Review](../code-review/SKILL.md) to the full delivery from the recorded base through the committed head, with the spec and acceptance evidence. Implement owns the run until the review returns.
2. On **Request changes**, continue automatically on the same branch and address the review findings that prevent approval. Apply TDD to defects, rerun relevant checks and commit corrections separately. If only evidence was missing, collect it against the same revision. Send the full delivery back to Code Review in the same run, highlighting the corrections and their evidence. Optional suggestions alone do not reopen an approved delivery.
3. On **Approve**, confirm the delivery head matches the reviewed commit and fetch the current remote main. If the base has moved, incorporate it on the delivery branch, verify the result and have the updated revision reviewed.
4. Merge the reviewed delivery into main and push it to the remote.
5. Verify the delivery reached remote main. Report the reviewed and published commits.

Use the repository's existing integration rules, including its PR workflow where required. A concurrent update returns the run to the base check. Report any unresolved publication blocker with the approved commit and the remote's reason.
