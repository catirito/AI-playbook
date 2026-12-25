# Language

Write all project skill content in English, including templates, headings, instructions, examples, and user-visible skill metadata.

## Test-driven development

Codex and all agents working in this project must read and apply the local [tdd skill](.agents/skills/tdd/SKILL.md) whenever they add a feature, fix a code defect, or change observable behaviour, without waiting for the user to invoke it. For documentation-only or other behaviour-preserving edits, use checks proportional to the change.

## Coordination

For natural-language requests the main agent follows [WORKFLOW.md](WORKFLOW.md) in this project. Select the applicable route before substantive work. Prefer the linked local skills. Delegated agents follow their assignment and report back. Respect narrower requests, reserved decisions and local-only limits.
