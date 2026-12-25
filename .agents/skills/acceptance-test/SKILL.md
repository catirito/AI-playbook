---
name: acceptance-test
description: Test outcomes, recovery and data integrity through the actual UI, API or artifact.
---

# Acceptance Test

Before inspecting implementation, derive stable checks from the brief, exclusions and project rules. For each ID specify initial state, action, expected result and a plausible regression. Exercise real interactions and visual states or the API caller boundary. Replay original journeys and recovery across specs on the integrated goal.

For fidelity or compatibility, derive a distinguishing expectation from an independent source. Record its origin and a failing alternative. Check confirmed exceptions and limits separately. Route discrepancies through [Challenge](../challenge/SKILL.md) before changing tests. Missing references leave claims unverified.

Choose a revealing case for each material risk. Skip irrelevant cases.

- Identity and transfer: use similar valid IDs with different values. Compare exact associations and multiplicity in the actual download or migrated data, even when counts and totals agree. Check the round trip when supported. See [pair comparison](pairs.py).
- Replacement: submit well-formed but impossible data. Verify rejection before overwrite and reload to confirm the previous state survives.
- Concurrent changes: retry a stale action after another writer replaces or retires the target. Check the surviving identity and side effects.
- Interaction: try cancellation, keyboard focus recovery and the smallest supported view. For terminal states attempt one more action.

Use authorised tools and isolated sample data. Protect user data. Never exercise live purchases, messages or destructive actions. Make checks repeatable without altering the candidate. Seek independent observation of the highest-risk journey. Read-only reviewers can assess isolated evidence supplied by the implementer.

After passing checks, optionally use [Mutation Test](../mutation-test/SKILL.md) when a plausible high-impact fault could escape them. Skip cosmetic changes. Report coverage gaps separately from product defects.

Report candidate, steps, expected and actual observations, pass, fail or skip with reason per ID. Distinguish direct and supplied evidence. A critical failure blocks acceptance regardless of aggregate score. Keep unverified criteria open. Return failures to Implement, unresolved requirements to the coordinator and evidence to Code Review. Never approve your own work.
