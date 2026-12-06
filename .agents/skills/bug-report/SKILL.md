---
name: bug-report
description: Investigate a reported defect, establish its cause, clarify misunderstood requirements with the user, and hand a numbered bug report to Bug Fix.
---

# Bug Report

Start with the user's account. Establish the triggering action, what happened and what they expected. Check the relevant implementation and any agreed spec. Reproduce the symptom through the interface where the user encountered it. If that is unavailable, ask for the smallest piece of evidence that would distinguish the remaining explanations. For intermittent faults, compare inputs, timing, environment or prior state one condition at a time. Identify which observations you reproduced and which the user supplied. Redact sensitive data from evidence.

## Establish the cause

Trace the first point where behaviour diverges from the intended outcome. Test the competing explanations with an observation that would distinguish them. A screenshot can establish a symptom while leaving its cause open. While the cause is uncertain, keep the investigation in the conversation and say what evidence would resolve it.

Distinguish an implementation defect from a misunderstood specification. Both can contribute. For a misunderstood or ambiguous requirement, use the interview and restatement from [Refine](../refine/SKILL.md) to clarify the disputed flow. Ask about cases that yield different outcomes. After showing the restatement, resume the investigation here. The numbered report documents the clarification in place of the standalone offer to write a spec. Record which interpretation produced the observed result and which behaviour the user intended. If the discussion establishes a new feature request, return that conclusion to the user.

## Save and hand off

Create the report only once the symptom is evidenced, the cause is established, the intended behaviour is clear, and any required refinement is complete. Fill in the [bug report template](assets/bug-report-template.md) in the destination project's language. Keep the status values in English.

Save it under the destination project root as `bugs/001-short-failure-name.md`. Use a lowercase hyphenated symptom for the name. Resume an existing report for the same incident. Preserve existing reports.

Read back the report, link it for the user, and hand the exact file to [Bug Fix](../bug-fix/SKILL.md) for correction. Honour a report-only request by stopping after the link.
