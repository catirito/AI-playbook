---
name: tdd
description: Drive a feature or fix through one failing example at a time.
---

# Test-Driven Development

Choose one observable promise from the agreed brief. Follow an existing caller to the public interface, project conventions and test command. Derive the expected outcome independently of production logic. Use inputs that distinguish correct behaviour from a plausible mistake. Identify meaningful edge cases.

## One vertical slice at a time

1. **Red**. Add or select one focused test. Reproduce defects where they surface. Run before production edits. Confirm that it ran and failed for the intended difference. Investigate skips, setup failures and unexpected passes.
2. **Green**. Make the smallest change that satisfies the promise. Keep inputs and expectation intact. Rerun the same test and retain it for regression.
3. **Simplify**. Once green, improve local design where useful. Rerun the focused test and affected neighbours. Restore green before the next case. Keep later cases as notes until then.

## Test the boundary

A harmless redesign should leave the test passing. Avoid private state and prescribed internal calls. Stub outside conditions only. Never let a double decide the result being tested. Distinguish what was observed from what remains unproven, such as a send request versus actual receipt.

See [revealing examples](tests.md) for case selection and [external conditions](mocking.md) for isolation. Broaden checks according to impact. Report commands, observed failure, passing result, cleanup reruns and verification limits. If blocked, try another feasible path and state what remains unverified.
