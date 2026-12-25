---
name: code-review
description: Review a diff, branch or PR against requirements. Give a read-only technical verdict.
---

# Code Review

Identify scope, spec, base and candidate. For branches or pull requests resolve base and head. For working changes use a reproducible snapshot including scoped staged, unstaged, new and deleted content. Exclude unrelated edits even within shared files.

Stay read-only. Run only checks that cannot write files or affect external state. Never edit, commit, merge or push. Contributors may report findings but cannot independently approve.

## Assess both questions on one candidate

- **Spec**. Trace [Acceptance Test](../acceptance-test/SKILL.md) evidence to each agreed outcome. Check omissions, unintended additions and a plausible failure. Separate direct checks from supplied observations. Reproduce reported defects on this revision and give trigger, expected and actual behaviour.
- **Standards**. Apply [Code quality](../implement/quality.md) and project rules. Check affected callers, regressions, security, cost and recovery. Trace a credible failure or workload for material risks even with passing tests. Cite concrete impact and evidence. Distinguish hypothetical preferences from blockers.

For tracked work independently recompute the revision and verify input coverage, both preflight assessments and decision timing. Require reassessment for new risks or missing analysis. Product acceptance cannot replace independent technical review.

## Return and stop

Identify base, scope, revision and findings for each question. Cite affected code and rule for violations. For missing checks state what prevented them and what would settle the criterion.

Independent verdicts:
- **Approve** when applicable criteria and checks have sufficient evidence and no blocker remains. Approval covers this content only.
- **Request changes** for failed criteria, material violations, demonstrated avoidable maintenance costs or missing required evidence. State the smallest observable fix for each.

Track consecutive rejections per brief across reviewers, revisions and sessions. Approval resets the count. At three escalate blockers and attempted fixes to the user and pause corrections, review and delivery. On follow-up verify fixes and impacts against the original base, or assess new evidence for unchanged content.
