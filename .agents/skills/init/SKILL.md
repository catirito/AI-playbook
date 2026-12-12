---
name: init
description: Guide users through creating AGENTS.md or updating selected sections.
---

# Set up project instructions

Explain in the user's language how `AGENTS.md` guides agents working in the project. Write the file in the project's agreed language.

## Inspect the project

Locate the root and applicable instructions. Avoid secrets and private data. Do not execute project scripts.

- **Empty project:** First ask what the user plans to build and wait unless already answered. Propose a purpose and future documentation layout. Assume no existing tools or files. Generate no code or scaffolding.
- **Existing project:** Compare instructions, documentation, source and continuous integration settings. Identify conventions and resolve material conflicts before editing.
- **Mixed project:** Scope rules by component and distinguish plans from current practice. Preserve nested instructions.

Check tool-dependent advice against current official documentation for the relevant version. Cite sources, disclose verification gaps and omit unsupported claims.

## Guide one decision per turn

Skip settled questions. Explain the evidence or gap, recommendation and alternatives in plain language. Show proposed wording and ask the user to accept, edit or defer. Wait for their choice. Preview revisions and leave deferred content unchanged.

Adapt the [template](AGENTS.template.md) to local conventions. Use its default paths only where none exist. Omit empty sections and aim for at most 30 lines in new files. Link lasting decisions where available. Avoid duplicating TDD, workflows or roles. Include Delivery only for local requirements.

## Preview and apply

Show the full new file or a minimal diff. Preserve manual content, formatting and unrelated sections. Stop if unchanged. Wait for explicit approval of the final preview. If the target changes, refresh the preview and obtain approval again.

Apply only approved edits to `AGENTS.md`. Read it back against the preview. Validate links, paths and commands, distinguishing planned resources. Check instruction recognition where feasible. Report the path, changes, checks, limitations and deferred decisions.
