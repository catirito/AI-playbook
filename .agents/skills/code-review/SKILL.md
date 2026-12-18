---
name: code-review
description: Review a working-tree snapshot, commit range or pull request against the specification and project standards, verify findings and return an independent verdict.
---

# Code Review

Identify the base commit or supplied baseline, explicit delivery scope and applicable spec or task criteria. Review the change and its effects on existing callers.

- For a working-tree review, identify the exact scoped snapshot without requiring a commit. Include relevant staged, unstaged and untracked changes, including deletions. Exclude unrelated edits even within shared files. Use a reproducible identifier such as a digest of the scoped changes including new files.
- For a branch, commit range or pull request, resolve the exact base and head commits and review their diff.

Keep the review read-only. Run existing checks only when they cannot write files or change external state. Never edit, commit, merge or push during a review. If you contributed to the implementation, report your findings and leave approval to an independent review.

## Review two questions independently

**Spec.** What did the user agree to receive? For each applicable acceptance criterion, identify the observation that demonstrates it. Check for missing behaviour, incorrect results and additions outside the agreed scope.

**Standards.** Does the change respect the project's documented rules? Check the affected paths for regressions and material risks to security, maintainability or performance. Identify which existing behaviour is at risk and what evidence shows it still works. Even when tests pass, trace a credible failure or workload through the changed path if it could affect recovery or performance. A blocking risk needs evidence of the affected caller, data or workload and the resulting impact. For a maintainability finding, point to the affected code and the concrete cost. Treat preferences and improvements that depend only on hypothetical future needs as optional suggestions.

Report findings for each question separately, using the same revision for both.

## Establish the evidence

For a reported runtime defect, reproduce the behaviour on the reviewed revision, including when reproduction steps were supplied. Give the triggering input or command, the expected result and the actual result. For a documented-rule violation, cite the rule and the affected code. When a required check cannot run, record the criterion, what prevented verification and what evidence would settle it. An unverified criterion stays open.

## Decide and hand back

Return the base, scope, snapshot identifier or head commit, applicable criteria and findings to the requester. For an independent review, include one verdict.

- **Approve** when relevant checks pass, the applicable acceptance criteria have sufficient evidence and no blocking finding remains. Optional suggestions may remain open.
- **Request changes** when a criterion fails, a material violation remains, the change demonstrably adds avoidable maintenance work, or required evidence is missing. For each one, describe the smallest observable condition that would close it.

Stop after returning the review. Approval covers only the exact content reviewed.

On a follow-up review, check each blocker and the effects of the fix against the original base. If only evidence was missing, assess the new evidence against the same revision.
