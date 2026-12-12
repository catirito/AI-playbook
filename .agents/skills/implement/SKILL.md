---
name: implement
description: Deliver a selected specification or execute ready work from a task plan, verifying each outcome and continuing as dependencies clear.
---

# Implement

Read the selected spec, project instructions and any associated task plan. Follow the plan's link to the spec. Identify the outcome, scope and acceptance criteria before editing. Follow the project's development, verification, security and delivery rules, using this skill's defaults where none are specified. For direct delivery, use the spec without creating tasks.

Before editing, confirm the repository and target branch. By default, start a delivery branch from the current target or resume this delivery's branch. Record the base commit and isolate the work from unrelated commits and uncommitted changes.

## Deliver one outcome

Choose the simplest maintainable solution. Fix defects at their cause. Before changing shared behaviour or stored data, identify and preserve existing user and caller expectations unless explicitly changed by the spec.

Use the agreed public interface. Check for reusable functions or components before creating new ones. Share business rules but keep incidental similarities and independently evolving rules separate.

Implement local, reversible choices directly. For concrete risks within a component, explain the deciding trade-off in the next update. Apply [Architect](../architect/SKILL.md) to changes in responsibilities, shared contracts or costly-to-reverse decisions. Implement the chosen design. Ask only about unresolved choices affecting the outcome or safe progress.

Apply [TDD](../tdd/SKILL.md) to features, fixes and observable behaviour changes. Run focused tests and relevant type checks throughout. For documentation or configuration, exercise the affected path or inspect the artifact. Verify acceptance where users or callers observe results. Finish with relevant project regression tests and report unrun checks. Follow user and project Git instructions.

## Advance a task plan

- Read the current plan. Immediately start the first unfinished, in-scope task available to you with all named prerequisites verified. Respect other agents' ownership. On resumption, inspect existing changes and evidence first.
- Verify acceptance before recording completion and concise evidence under the existing task ID. Preserve other entries and user edits. Reopen completed tasks only when new evidence invalidates them.
- Investigate failed checks and retry within scope. Leave blocked tasks open and record the missing condition. Unresolved material decisions or missing inputs block only affected work.
- Reread the plan after each completion or blocker change. Automatically continue newly ready and independent work in plan order during the same run. Report verified outcomes, checks, open work and what would unblock it.

## Commit the completed work

Blocked tasks or missing required checks keep the run open. Recheck completion on resumption.

Review the diff. Make one local commit covering only the completed delivery and its task updates. Preserve unrelated working tree and index changes. Verify and reuse an existing delivery commit. Record its hash and subject with verification results.

## Review and publish

1. Obtain independent [Code Review](../code-review/SKILL.md) of the full delivery from recorded base to committed head with the spec and acceptance evidence. Retain ownership and wait for the verdict.
2. On **Request changes**, automatically fix blockers on the same branch. Apply TDD to defects, rerun relevant checks and commit corrections separately. If only evidence is missing, collect it against the same revision. Resubmit the full delivery in the same run with corrections and evidence. Optional suggestions alone do not reopen an approved delivery.
3. On **Approve**, confirm the head matches the reviewed commit. Fetch the remote target where applicable and check the current base. If it moved, incorporate it into the delivery, verify and obtain fresh review. Repeat the base check after any concurrent update.
4. Follow the project's integration and publication rules, including restrictions, required pull requests and approvals. Technical approval cannot replace required human approval. If no integration or publication rules apply, automatically merge into main and push to the remote.
5. Verify delivery on the remote target when applicable. Report delivery state, reviewed and published commits, and remaining blockers. For blocked publication, include the approved commit and any reason the remote gave.
