---
name: architect
description: Compare two designs for a concrete change and decide how modules will share work, own state and recover from failures.
---

# Architect

Before writing the affected code, follow the operation from its caller through each system it touches. Find where the data is created, who can change it, and which decisions the project has already settled.

Sketch two viable ways to deliver the same behaviour. For each, show the relevant types, operation signatures and module responsibilities. Walk the same caller action through both sketches so the difference is visible.

Compare the consequences that distinguish the sketches. For example, trace recovery from a partial write, or estimate which callers would need to change to reverse a decision. Weigh added complexity and maintenance against current usage or growth supported by evidence.

Choose the design that gives each piece of state a clear owner, provides one path for each operation and asks the least of its callers. Return the recommended sketch and the deciding trade-off. For a design-only request, stop there. During implementation, revisit the design if the same workaround keeps recurring.
