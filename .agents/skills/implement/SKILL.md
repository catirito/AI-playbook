---
name: implement
description: Deliver a selected specification or execute ready work from a task plan, verifying each outcome and continuing as dependencies clear.
---

# Implement

Read the delivery brief, project instructions and any associated task plan. Follow the plan's link to the spec. Identify the outcome, scope and acceptance criteria before editing. Follow the project's development, verification, security and delivery rules, using this skill's defaults where none are specified. For direct delivery, work directly from the brief without creating tasks.

Record the base commit or a snapshot of the relevant files. In a repository, confirm the target branch. When authorised, start a delivery branch from the current target or resume this delivery's branch. Preserve unrelated commits, staged changes and local edits.

## Deliver one outcome

Choose the simplest maintainable solution. Fix defects at their cause. Before changing shared behaviour or stored data, identify and preserve existing user and caller expectations unless explicitly changed by the spec.

Use the agreed public interface. Check for reusable functions or components before creating new ones. Share business rules but keep incidental similarities and independently evolving rules separate.

Implement local, reversible choices directly. For concrete risks within a component, explain the deciding trade-off in the next update. Apply the [Architect](../architect/SKILL.md) skill before irreversible migrations or high-risk decisions about component responsibilities, shared contracts, data ownership, recovery, concurrency or scaling. Reuse settled decisions. Ask only about unresolved choices affecting the outcome or safe progress.

Apply [TDD](../tdd/SKILL.md) to features, fixes and observable behaviour changes. Run focused tests and relevant type checks throughout. For documentation or configuration, exercise the affected path or inspect the artifact. Verify acceptance where users or callers observe results. Finish with relevant project regression tests and report unrun checks. Follow user and project Git instructions.

## Advance a task plan

- Read the current plan. Immediately start the first unfinished, in-scope task available to you with all named prerequisites verified. Leave work assigned to others untouched. On resumption, inspect existing changes and evidence first.
- Verify acceptance before recording completion and concise evidence under the existing task ID. Preserve other entries and user edits. Reopen completed tasks only when new evidence invalidates them.
- Investigate failed checks and retry within scope. Leave blocked tasks open and record the missing condition. Unresolved material decisions or missing inputs block only affected work.
- Reread the plan after each completion or blocker change. Automatically continue newly ready and independent work in plan order during the same run. Report verified outcomes, checks, open work and what would unblock it.

## Verify the delivery

Request an independent [Code Review](../code-review/SKILL.md) of the exact working tree or committed changes against the recorded base. Include the brief, acceptance evidence and prior verdicts. If independent review is unavailable, report it as pending. Never approve your own work.

If a review escalates a decision, pause corrections, further reviews and delivery. Give the user the blockers and evidence, then wait for their decision. Otherwise, on **Request changes**, fix the blockers, rerun affected checks and request another review. If only evidence was missing, supply it for the same revision.

Require passing checks and independent approval of the final changes before integration or presentation for human validation. If human review is required, pause for it before integrating.

## Deliver within scope

By default, approval of the specification authorises the full delivery. Once all required checks and approvals pass, commit, merge and push the reviewed changes. Respect narrower user instructions, including local-only work, and follow repository rules.

Include only the scoped changes and their task updates. Reuse a matching commit or verify the new commit against the reviewed snapshot. Follow the required branch or pull request workflow. Check the latest target before integration. If the content or base changes, rerun affected checks and obtain fresh independent approval. Never publish unrelated commits.

Report verification results, any reviewed and published commits, and remaining blockers. Verify the remote result before reporting publication.
