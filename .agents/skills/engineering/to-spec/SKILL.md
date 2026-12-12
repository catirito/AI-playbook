---
name: to-spec
description: Write a local Markdown specification when the user asks to document a brief. Clarify decisions that affect the delivery before saving it.
---

# Document the agreed brief

Start with the request, any existing restatement, and the user's latest corrections. If the outcome, scope, and acceptance criteria are clear, write the spec directly. If a decision would change what gets delivered or how success is judged, use [Refine](../../shared/refine/SKILL.md) for that open decision. Once the interview returns the clarified brief, save the requested spec. The original request is sufficient authorisation to write it.

Make the specification understandable without the conversation. Explain the problem and intended result, identify what the delivery covers and any relevant exclusions, and give observable acceptance criteria. Preserve agreed terms, thresholds and constraints. Use a few paragraphs or bullets for a small change. Omit the interview history and empty sections.

Include only settled decisions as requirements. Record deliberately deferred decisions as open, with the affected scope. Leave an unspecified threshold open rather than choosing one to make a criterion look testable.

## Save the specification

Use the destination project's instructions and existing specifications to choose the location, name, format and language. If there is no convention or requested path, use `docs/specs/<000-short-descriptive-slug>/spec.md` under the project root and write in the user's language. Create any missing parent directories. Update an existing specification only when the request identifies it for revision. Otherwise create a new file without replacing existing work; if the name is taken, use the next available numeric suffix such as `-2.md`.

Read back the saved Markdown and compare its scope and criteria with the latest agreement. Return a link to the actual local file, with any material open question noted briefly.

## Start implementation

Once the requirements are confirmed and approved, pass the saved specification to [Implement](../implement/SKILL.md).

Stop after linking the spec if the user requested documentation only. If the user explicitly requests a task breakdown, pass the spec to [To Tasks](../to-tasks/SKILL.md) instead. For a plan only, stop after saving the task list.
