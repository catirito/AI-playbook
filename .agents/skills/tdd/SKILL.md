---
name: tdd
description: Drive a feature, bug fix, or change in behaviour with an executable example before changing production code.
---

# Test-Driven Development

TDD uses a red-to-green loop to develop one observable behaviour at a time. Before each cycle, choose the behaviour to demonstrate and the public interface through which to observe it. During the cycle, check that the test fails for the intended reason and can still pass after an internal redesign that preserves the behaviour. Use the three sections below to guide each cycle from the start.

## What is a good test?

Start with a promise in the accepted brief. Describe what the caller does and the result they should see. Work out the expected answer from the rule, then choose inputs for which a plausible mistake would give a different answer. A test name should tell a maintainer which promise to investigate when it fails. See [Choosing a revealing example](tests.md).

A vertical slice follows one behaviour end to end, from a caller’s action to the result they can observe. Start with a test that fails because that result is missing or wrong. Make the smallest change that makes the same test pass, then use what you learned to choose the next case within the agreed scope.

Use the agreed public interface and the project's domain language. Follow an existing caller from input to result and look at nearby tests to find a suitable fixture and the repository's test command. Be clear about the reach of this check: observing a request to send a notice establishes that the request was made, while receipt by the player needs separate evidence. To control time or another external condition, see [Supply the outside condition](mocking.md).

Carry forward the agreed interface and acceptance criteria. Consult project decisions when details are unclear. Ask the user only when a remaining choice would materially change the promised outcome or scope.

## Anti-patterns

An anti-pattern is a recurring practice that looks like a useful way to solve a problem.
In testing, it can give the same misleading signal whenever the practice is repeated.
Watch for a test that passes when the behaviour is broken or fails after a harmless internal change.
Choose an input that exposes the fault and check the caller’s result against an expectation drawn from the requirement.

Avoid these when writing tests:

- **Testing the implementation.** An assertion reads private state or prescribes a sequence of internal calls. A harmless redesign can break it while a defect visible to the caller goes undetected. Exercise the public operation and assert the outcome the caller sees.
- **Letting the code supply its own answer.** The test calculates its expectation with the production logic, or a double makes the decision being tested. A wrong decision can then pass. Work out the expected result from the agreed rule and use doubles only for inputs or dependencies outside that decision.
- **Writing the whole suite, then the whole implementation.** Later tests encode assumptions about the interface and its behaviour before the first case has put them to the test. Keep candidate cases as notes until a completed cycle gives you evidence for the next one.

## Implementation process

Apply this workflow by default to features, code fixes and changes in behaviour. For a documentation-only edit, verify the affected material directly.

1. **Establish red.** Add one focused test or select one that already captures the case. Several assertions can describe the same outcome. For a regression, reproduce the reported symptom through the agreed interface. Run the test before editing production code. Check that it ran and that the actual and expected results differ for the intended reason. Investigate an unexpected pass, a skipped case or a setup failure before proceeding.
2. **Establish green.** Make the smallest production change that delivers the behaviour. Rerun the same test with its inputs and expectation intact. Observe it pass and keep the regression coverage.
3. **Simplify if useful.** Once green, a small local refactor may make the rule easier to read. Preserve the contract and the test, then rerun the focused test and affected neighbours. Restore green before starting the next behaviour. Reserve broader restructuring for review.

Match further checks to the paths affected. Report the commands, the observed failure, the passing result and any rerun after cleanup. If a check is blocked, investigate and try another feasible way to exercise the same promise. State which result remains unverified.
