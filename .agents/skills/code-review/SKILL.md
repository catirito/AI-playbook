---
name: code-review
description: Review a committed delivery against its specification and the project's engineering standards, verify findings, and decide whether the change is ready.
---

# Code Review

Run after Implement commits the requested scope, or when the user requests a review. Use the delivery branch or commit range as the review input. If given an existing pull request, resolve its base and head and review the same committed diff. Record the base commit, the exact head revision and the applicable spec or task criteria. Keep these inputs with the report. Review the committed change and its effects on existing callers. Keep unrelated working-tree changes outside the review.

## Review two questions independently

**Spec.** What did the user agree to receive? For each applicable acceptance criterion, identify the observation that demonstrates it. Check for missing behaviour, incorrect results and additions outside the agreed scope.

**Standards.** Does the change respect the project's documented rules? Check the affected paths for regressions and material risks to security, maintainability or performance. Identify which existing behaviour is at risk and what evidence shows it still works. For a maintainability finding, point to the affected code and the concrete cost. Treat preferences and improvements that depend only on hypothetical future needs as optional suggestions.

Give each question its own findings. When independent reviewers are available, they can examine the same revision in parallel. A single reviewer can make both passes separately.

## Establish the evidence

For a reported runtime defect, reproduce the behaviour on the reviewed revision. Give the triggering input or command, the expected result and the actual result. Rerun reproductions supplied by another reviewer before relying on them. For a documented-rule violation, cite the rule and the affected code. When a required check cannot run, record the criterion, what prevented verification and what evidence would settle it. An unverified criterion stays open.

## Decide and hand back

Report the revision, findings under Spec and Standards, and one verdict:

- **Approve** when the applicable acceptance criteria have sufficient evidence and no blocking finding remains. Optional suggestions may remain open.
- **Request changes** when a criterion fails, a material violation remains, the change demonstrably adds avoidable maintenance work, or required evidence is missing. For each one, describe the smallest observable condition that would close it.

The reviewer reports findings. During an authorized implementation run, Implement owns the corrections: reproduce verified defects with TDD, supply missing evidence, rerun the affected checks, and commit any code changes separately. Code Review then checks the corrected revision against the original base, verifies each blocker and examines the effects of the fix. If verification was the only issue, the same revision can be reviewed with the new evidence.

In a standalone review, return the verdict to the requester. If progress requires a product decision, an external prerequisite, or a new approach after the same fix fails again, report the remaining blocker and the decision or input needed. An approval identifies the reviewed base and head commits.

## Return to Implement

Return the verdict to the caller. In an implementation run, [Implement](../implement/SKILL.md) owns the correction loop, integration and publication.
