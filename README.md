# AI Playbook

A collection of eight Codex skills for taking a request from an initial conversation to a reviewed, published change. Start with an idea, an existing specification, or a branch that needs review.

## Install the Codex plugin

Use a Codex CLI with the `plugin` command. Once the marketplace files are on GitHub, run:

```sh
codex plugin marketplace add catirito/AI-playbook
codex plugin add ai-playbook@catirito
```

The first command registers the repository as a marketplace. The second installs all eight skills as one plugin. To verify the installation, run:

```sh
codex plugin list --marketplace catirito
```

Look for `ai-playbook` in the installed plugins. Open your project in Codex and type `$` to select a skill. If an existing session does not show the new skills, restart Codex.

### Try a local checkout before publishing

From the directory containing this README, use the local marketplace in place of the GitHub source:

```sh
codex plugin marketplace add .
codex plugin add ai-playbook@catirito
```

### Alternative: copy the skills into one project

Use this option for a project-local, editable copy. Choose one installation method per project to avoid duplicate skill entries.

To use them in another repository, extract the shared ZIP or open your checkout of AI Playbook. From the folder containing this README, run the following in a macOS or Linux shell. Set `project` to your target repository.

```sh
project="/absolute/path/to/your-project"
mkdir -p "$project/.agents/skills"
for skill in .agents/skills/*; do
  name=$(basename "$skill")
  if [ -e "$project/.agents/skills/$name" ] || [ -L "$project/.agents/skills/$name" ]; then
    printf 'Already present, skipping %s\n' "$name"
    continue
  fi
  cp -R "$skill" "$project/.agents/skills/"
done
```

On Windows, copy the eight skill folders from `.agents/skills` into the same location in your target repository. Keep the folders side by side so the links between skills resolve. If a name already exists, compare the two versions before updating it.

Open the target repository in Codex. Type `$` in the prompt and look for `refine` and `code-review`. Restart Codex if newly added skills do not appear. To make TDD the default for other coding requests as well, copy the **Test-driven development** section of [AGENTS.md](AGENTS.md) into the target project's own instructions. [Codex skill discovery](https://developers.openai.com/codex/skills/)

## Use the skills

Try this first:

> $refine I want to print the room availability I saw, even if someone books a room before I press Print.

| Skill | When to use it |
| --- | --- |
| [refine](.agents/skills/refine/SKILL.md) | Clarify a request through numbered questions. Each round shows the agent's confidence. The interview ends with a restatement and an offer to save a spec. |
| [in-your-own-words](.agents/skills/in-your-own-words/SKILL.md) | See what the agent understood while you can still correct it. Refine includes this step automatically. |
| [to-spec](.agents/skills/to-spec/SKILL.md) | Save the agreed scope and acceptance criteria. Choose direct implementation for a small change, a task breakdown for a larger one, or stop at the document. |
| [to-tasks](.agents/skills/to-tasks/SKILL.md) | Split a spec into verifiable tasks with real dependencies. Ready tasks start automatically. Say “plan only” to stop after saving the plan. |
| [implement](.agents/skills/implement/SKILL.md) | Deliver a spec or ready tasks on a branch, commit the work, and request review. After approval it integrates and pushes the delivery under the repository's existing rules. |
| [architect](.agents/skills/architect/SKILL.md) | Compare two designs and decide which module owns each responsibility. Call it explicitly or let Implement consult it when a design choice affects several components. |
| [tdd](.agents/skills/tdd/SKILL.md) | Develop one observable behaviour at a time. Run a failing test, make it pass, and rerun it after any small refactor. |
| [code-review](.agents/skills/code-review/SKILL.md) | Review committed changes against the spec and the project's standards. A standalone review returns a verdict. During delivery, Implement takes care of corrections and requests another review. |

You can enter the workflow wherever your work already is. For example:

- `$to-tasks Break down docs/specs/001-room-availability/spec.md. Plan only.`
- `$code-review Review the current branch against main using docs/specs/001-room-availability/spec.md.`

[Apache License 2.0](LICENSE)
