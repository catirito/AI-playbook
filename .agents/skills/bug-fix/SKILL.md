---
name: bug-fix
description: Resolve a numbered bug report through Implement and record verification of the original failure in the report.
---

# Bug Fix

Give [Implement](../implement/SKILL.md) the numbered report from [Bug Report](../bug-report/SKILL.md) or the user as the delivery brief. Use the evidence already in the report. If new evidence contradicts the diagnosis or the intended behaviour is unclear, return the same report to Bug Report for clarification.

Before review, run the report's acceptance check where the user encountered the failure. Record the result and regression evidence in the report. Once the check passes, set the first line to `Status: Fixed` and include the updated report in the changes submitted for review.

Reopen the same report if the failure returns or review invalidates the verification.
