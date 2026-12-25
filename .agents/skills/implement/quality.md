# Code quality for authors and reviewers

Use these expectations on the paths you touch. Match repository conventions and apply checks proportionate to the actual risk. Explain exceptions with evidence. Avoid mechanical scoring.

1. Keep one coherent purpose per change. Preserve unrelated work and public behaviour outside the agreed scope.
2. Use domain names. Give each state change a clear owner. Make inputs, outputs, side effects and failure paths apparent to callers.
3. Choose the simplest design that solves today's problem. Reuse shared business rules. Keep independent concepts separate. Justify new abstractions or dependencies with a current need and their maintenance cost.
4. Write self-explanatory code. Code comments are prohibited without exception. Make intent clear through precise names, focused functions and simple control flow. Keep documentation in separate files.
5. Check existing callers, data formats and compatibility before changing shared contracts. Plan recovery for partial writes and interrupted migrations.
6. Handle errors explicitly. Release resources on every path. Bound retries and establish whether repeating a side effect is safe. Avoid silent fallback that hides data loss.
7. Validate data and authorisation at trust boundaries. Minimise privileges. Keep sensitive data out of source, examples, errors, traces and fixtures. Assess dependency provenance and risk.
8. Apply [TDD](../tdd/SKILL.md) for behaviour changes. Exercise public outcomes and credible failures. Preserve meaningful assertions. Control time, external state and randomness where they affect reproducibility.
9. Use existing formatting, lint, type and test tools. Avoid unrelated formatting changes. For performance claims compare the same workload and results before and after.
10. Report the exact candidate, observed results and unverified areas. Separate evidence from inference. Block on concrete risks or missing required evidence, and label optional improvements.

## Further reading

- [Google Engineering Practices on reviewing code](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
- [Google Engineering Practices on small changes](https://google.github.io/eng-practices/review/developer/small-cls.html)
- [Software Engineering at Google on unit testing](https://abseil.io/resources/swe-book/html/ch12.html)
- [OWASP Secure Code Review](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html)
