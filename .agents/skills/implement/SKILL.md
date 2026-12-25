---
name: implement
description: Deliver an authorised edit, brief or remaining tasks with independent review.
---

# Implement

Read applicable instructions, assigned brief, relevant code and tests. For delegated work follow only necessary links. Use wider plans for standalone planning or a specific gap. Confirm branch, base or snapshot, objective, scope, acceptance and stop conditions. Preserve unrelated work. Use an authorised delivery branch if applicable. Guided mode requires an explicit start. A small edit needs a minimal epic-owned [spec](../to-spec/SKILL.md). For tracked work require resolved [preflight](../execute-goal/goals.md) and a successful matching start before edits.

## Deliver

Resolve ambiguous product behaviour with Product Owner before encoding it in code, tests or content. Record the decision, example and reason. Escalate unresolved conflicts through the coordinator. Reopen reservations for contract changes.

For material risks to ownership, shared contracts, migration, concurrency, recovery, reversibility or scale, apply [Architect](../architect/SKILL.md) before risky edits. Pause and reassess emerging risks. Reuse settled decisions. Handle local reversible choices within scope and explain consequential trade-offs.

Apply [Code quality](quality.md) and [TDD](../tdd/SKILL.md). Fix causes, reuse existing rules and protect data and caller expectations. Work directly from a brief unless given tasks. For a plan, select the first unfinished in-scope task with verified prerequisites. Respect other owners. Record completion and evidence under its ID only after verification. Reopen invalidated work, reread the plan and continue ready independent tasks in the same run. Record blockers and missing decisions.

## Verify

Run focused checks, applicable types and regressions. Inspect changed documentation and exercise affected paths. Apply [Acceptance Test](../acceptance-test/SKILL.md) proportionately and [Security Review](../security-review/SKILL.md) for sensitive changes. Report omissions.

Developer requests both [Product Review](../product-review/SKILL.md) and independent [Code Review](../code-review/SKILL.md) of the exact candidate against the base, brief, evidence and prior verdicts. Never self-approve. Missing review stays pending. On Request changes fix blockers, rerun affected checks and request another review. For evidence-only gaps resubmit the unchanged candidate with evidence. On escalation pause corrections, reviews and delivery until the user decides.

Require passing checks and independent approval before integration or presentation for human validation. Honour required human review before integration. Developer records tracked evidence and both Reviewer verdicts directly in the ledger. Return only reviewed deliveries or exceptions. Reverify and obtain fresh approval after changes, including product fixes or base changes.

## Deliver within authority

Default to local changes. Brief approval grants no Git operations. Under coordination only full-delivery permits separately authorised operations on specified targets. Direct use requires explicit user or policy authority per operation and target. Include only scoped, reviewed content. Check the latest target base before integration and reverify any drift. Verify matching commits and any remote result. Report tests, decisions, remaining risks, next work and actual delivery state.
