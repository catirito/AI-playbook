---
name: bug-report
description: Investigate symptoms. Stop at diagnosis unless correction is requested.
---

# Bug Report

Reproduce the user's action at the failing interface. Compare actual and expected behaviour against the implementation and spec. Separate reproduced from supplied evidence and redact sensitive data. For intermittent faults vary one condition at a time. If blocked, request the smallest discriminating observation.

Trace the first divergence. Test competing causes. Keep uncertain diagnoses in chat with the evidence needed. Distinguish defects, misunderstood requirements and new requests. For ambiguity use [Refine](../refine/SKILL.md) with Product Owner within delegation or the user for reserved decisions. Resume from the restatement and record both interpretations. Report a new feature separately.

For chat-only requests return the diagnosis without writing files. Otherwise, once the cause and intended behaviour are clear, use the [template](assets/bug-report-template.md) in the project language. Keep the literal first line `Status: Reported`. Update the same incident or create `bugs/001-short-failure-name.md`. Preserve other reports. Read back and link.

Pass the exact report to [Bug Fix](../bug-fix/SKILL.md) only when correction is requested. Otherwise stop at diagnosis.
