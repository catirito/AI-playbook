---
name: mutation-test
description: Inject a fault in a disposable copy to test coverage. Report findings without repairs.
---

# Mutation Test

Run directly without a spec or for a selected acceptance criterion. Identify the candidate, observable rule, distinguishing input and expected assertion. Start with one consequential fault within budget.

Use trusted local commands and disposable copies with synthetic data. Exclude secrets, shared storage, external services and live actions. If isolation is uncertain, stop. Never edit the original, its tests or evidence.

1. Run the relevant tests on a clean copy. Require a stable pass.
2. In a separate copy change one production behaviour. Keep tests and inputs identical. Verify the mutated code loaded and rerun the same command.
3. Recheck the clean copy, discard temporary changes and report the command, mutation, observations and verdict.

- **Detected** if the expected assertion fails for the predicted reason.
- **Survived** if the behaviour demonstrably differs and the tests still pass. Propose a focused regression test.
- **Inconclusive** for equivalent or uncertain behaviour, skipped tests, unrelated failures, instability or an invalid baseline. Explain what would resolve it.

Return findings to the caller. A probe grants no repair authority and establishes only the tested case.
