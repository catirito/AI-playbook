---
name: to-spec
description: Write a local Markdown specification when the user asks to document a brief or accepts the offer at the end of a refinement interview.
---

# Document the agreed brief

A direct request to use this skill or an acceptance of the documentation offer is enough to write the file. Use the request, the latest restatement if there is one, and any corrections. A prior interview is optional.

Write for an agent who has not seen the conversation. Explain the problem and intended result, identify what the delivery covers and any relevant exclusions, and give observable acceptance criteria. Preserve agreed terms, thresholds and constraints. Use a few paragraphs or bullets for a small change. Omit the interview history and empty sections.

Include only settled decisions as requirements. If a material question remains, identify it separately and explain which part of the outcome it affects. Leave an unspecified threshold open rather than choosing one to make a criterion look testable.

## Save the specification

Use the destination project's instructions and existing specifications to choose the location, name, format and language. If there is no convention or requested path, use `docs/specs/<000-short-descriptive-slug>/spec.md` under the project root and write in the user's language. Create any missing parent directories. Update an existing specification only when the request identifies it for revision. Otherwise create a new file without replacing existing work; if the name is taken, use the next available numeric suffix such as `-2.md`.

Read back the saved Markdown and compare its scope and criteria with the latest agreement. Return a link to the actual local file, with any material open question noted briefly.

After the link, ask one question in the user's language: would they like [To Tasks](../to-tasks/SKILL.md) to generate the task list for this specification? Wait for their reply. Only if they accept, apply To Tasks to the exact file you just linked and return the link to `tasks.md` in the same directory. A decline or no answer leaves any task list untouched. Keep this workflow local to documentation; do not create tickets, publish or start implementation.
