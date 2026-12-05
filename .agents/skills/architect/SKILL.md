---
name: architect
description: Compare two designs for a concrete change and choose how modules will share work and own state. Use when explicitly requested or directed here by Implement.
---

# Architect

Before writing the affected code, follow the operation from its caller through each system it touches. Find where the data is created, who can change it, and which decisions the project has already settled.

Sketch two viable ways to deliver the same behaviour. For each, show the relevant types, operation signatures and module responsibilities. Walk the same caller action through both sketches so the difference is visible.

Choose the design that gives each piece of state a clear owner, provides one path for each operation and asks the least of its callers. State the choice and the trade-off that decided it. Carry that sketch into implementation. If the same workaround keeps appearing as the code takes shape, revisit the design before adding another patch.
