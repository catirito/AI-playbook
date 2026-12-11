---
name: code-review
description: Review a working-tree snapshot, commit range or pull request against the specification and project standards, verify findings and return an independent verdict.
---

# Code Review

Identify the base commit, explicit delivery scope and applicable spec or task criteria. Review the change and its effects on existing callers.

- For a working-tree review, identify the exact scoped snapshot without requiring a commit. Include relevant staged, unstaged and untracked changes, including deletions. Exclude unrelated edits even within shared files. Use a reproducible identifier such as a digest of the scoped changes including new files.
- For a branch, commit range or pull request, resolve the exact base and head commits and review their diff.

Keep the review independent. Never approve your own implementation. Reviewer may run safe existing checks but must not edit files, apply fixes, commit, merge or push.

## Review two questions independently

**Spec.** What did the user agree to receive? For each applicable acceptance criterion, identify the observation that demonstrates it. Check for missing behaviour, incorrect results and additions outside the agreed scope.

**Standards.** Does the change respect the project's documented rules? Check the affected paths for regressions and material risks to security, maintainability or performance. Identify which existing behaviour is at risk and what evidence shows it still works. Even when tests pass, trace a credible failure or workload through the changed path if it could affect recovery or performance. A blocking risk needs evidence of the affected caller, data or workload and the resulting impact. For a maintainability finding, point to the affected code and the concrete cost. Treat preferences and improvements that depend only on hypothetical future needs as optional suggestions.

Give each question its own findings. When independent reviewers are available, they can examine the same revision in parallel. A single reviewer can make both passes separately.

## Establish the evidence

For a reported runtime defect, reproduce the behaviour on the reviewed revision. Give the triggering input or command, the expected result and the actual result. Rerun reproductions supplied by another reviewer before relying on them. For a documented-rule violation, cite the rule and the affected code. When a required check cannot run, record the criterion, what prevented verification and what evidence would settle it. An unverified criterion stays open.

## Decide and hand back

Report the base, scope, snapshot identifier or head commit, applicable criteria and findings under Spec and Standards. Give one verdict.

- **Approve** when relevant checks pass, the applicable acceptance criteria have sufficient evidence and no blocking finding remains. Optional suggestions may remain open.
- **Request changes** when a criterion fails, a material violation remains, the change demonstrably adds avoidable maintenance work, or required evidence is missing. For each one, describe the smallest observable condition that would close it.

## Return the verdict

- **Standalone review.** Return findings and the verdict to the requester and stop.
- **Under Orchestrator.** Return findings and the verdict to Orchestrator, including when it implemented the change itself. Orchestrator coordinates corrections, verification and independent re-review and owns authorized commits, integration and push.
- **Under [Implement](../implement/SKILL.md) without Orchestrator.** Return findings and the verdict to Implement. It retains its authorized correction, commit, review and publication workflow.

## Corrections and approval

On Request changes, the delivery owner arranges fixes using TDD for defects, reruns affected checks and supplies evidence for independent re-review. Verify each blocker and the effects of the fix against the original base. If only evidence was missing, review the same content with the new evidence. Report any remaining blocker and the decision or input needed.

Approval covers only the exact content reviewed. When committing a reviewed snapshot, the delivery owner verifies that the committed diff against the recorded base matches it. Before integration or presentation as a completed delivery for human validation, confirm that relevant checks passed and independent approval still applies. If the content changes, including when reconciling a moved base, rerun relevant checks and obtain independent review of the affected work.
