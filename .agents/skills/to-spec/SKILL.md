---
name: to-spec
description: Write a local Markdown specification when the user asks to document a brief. Clarify decisions that affect the delivery before saving it.
---

# Document the agreed brief

Start with the request, any existing restatement, and the user's latest corrections. If the outcome, scope, and acceptance criteria are clear, write the spec directly. If a decision would change what gets delivered or how success is judged, use [Refine](../refine/SKILL.md) for that open decision. Once the interview returns the clarified brief, save the requested spec. The original request is sufficient authorisation to write it.

Write for an agent who has not seen the conversation. Explain the problem and intended result, identify what the delivery covers and any relevant exclusions, and give observable acceptance criteria. Preserve agreed terms, thresholds and constraints. Use a few paragraphs or bullets for a small change. Omit the interview history and empty sections.

Include only settled decisions as requirements. Record deliberately deferred decisions as open, with the affected scope. Leave an unspecified threshold open rather than choosing one to make a criterion look testable.

## Save the specification

Use the destination project's instructions and existing specifications to choose the location, name, format and language. If there is no convention or requested path, use `docs/specs/<000-short-descriptive-slug>/spec.md` under the project root and write in the user's language. Create any missing parent directories. Update an existing specification only when the request identifies it for revision. Otherwise create a new file without replacing existing work; if the name is taken, use the next available numeric suffix such as `-2.md`.

Read back the saved Markdown and compare its scope and criteria with the latest agreement. Return a link to the actual local file, with any material open question noted briefly.

## Offer the next step

After linking the saved spec, recommend one route and explain why in a sentence. Recommend [Implement](../implement/SKILL.md) directly when a single bounded change and one end-to-end demonstration cover the criteria. Recommend [To Tasks](../to-tasks/SKILL.md) when there are independently verifiable deliveries or a real prerequisite between them. Use the shape of the work to judge size.

Ask one question in the user's language. Offer direct implementation, a task breakdown followed by automatic execution of ready tasks, or stopping at the document. Put the recommended option first. Wait for the choice before handing the exact saved spec to the selected skill. Honour an explicit plan-only request by producing just the task list. If an open decision affects delivery, say which work it blocks.
