# AI Playbook

AI Playbook helps you take a request from an initial conversation to a reviewed, published change. Start with an idea, an existing specification, or a branch that needs review.

## Installation

Choose your tool below. Codex installs the plugin for your profile. The other commands use the [skills CLI](https://github.com/vercel-labs/skills) and require Node.js 22.20 or later. Run them from the project where you want the skills, or add `--global` to use them across projects.

<details>
<summary>Codex</summary>

```sh
codex plugin marketplace add catirito/AI-playbook
codex plugin add ai-playbook@catirito
```

</details>

<details>
<summary>Claude Code</summary>

```sh
npx skills@latest add catirito/AI-playbook --agent claude-code --skill '*'
```

</details>

<details>
<summary>GitHub Copilot</summary>

```sh
npx skills@latest add catirito/AI-playbook --agent github-copilot --skill '*'
```

</details>

<details>
<summary>Gemini CLI</summary>

```sh
npx skills@latest add catirito/AI-playbook --agent gemini-cli --skill '*'
```

</details>

<details>
<summary>Cursor</summary>

```sh
npx skills@latest add catirito/AI-playbook --agent cursor --skill '*'
```

</details>

<details>
<summary>OpenCode</summary>

```sh
npx skills@latest add catirito/AI-playbook --agent opencode --skill '*'
```

</details>

## Use the skills

Start with **Refine** to explore an idea. Check the restatement and correct it as needed. If a decision needs an experiment, try **Prototype** before asking **To Spec** to document the result.

```mermaid
flowchart TD
    accTitle: From Refine to Implement
    accDescr: Refine an idea and check the restatement. Optionally test an open question with Prototype before requesting a spec. Specs, ready tasks, and confirmed bug reports lead to Implement.

    refine("<b>Refine</b><br/>Clarify the goal")
    restate("<b>In Your Own Words</b><br/>Check the brief")
    prototype("<b>Prototype</b><br/>Test an idea")
    spec("<b>To Spec</b><br/>Record the agreement")
    tasks("<b>To Tasks</b><br/>Split the delivery")
    bug("<b>Bug Report</b><br/>Establish the cause")
    fix("<b>Bug Fix</b><br/>Prepare the correction")
    build("<b>Implement</b><br/>Build and verify")

    refine -->|Restate| restate
    restate -->|Correct| refine
    refine -->|Request a spec| spec
    refine -.->|Experiment| prototype
    prototype -.->|Request a spec| spec

    spec -->|One delivery| build
    spec -.->|Multiple deliveries| tasks
    tasks -->|Ready tasks| build
    bug -->|Confirmed report| fix
    fix --> build
```

Dotted arrows mark optional steps. You can stop at the restatement or the experiment. To Spec and Bug Report can also call Refine to resolve an open question and then resume their own work. To stop with a document, choose the spec alone, request “plan only” for tasks, or “report only” for a defect. A standalone Code Review ends with its verdict.

| Skill | When to use it |
| --- | --- |
| [refine](.agents/skills/refine/SKILL.md) | Clarify a request through numbered questions. Each round shows the agent's confidence. The interview ends with a restatement in your language. |
| [in-your-own-words](.agents/skills/in-your-own-words/SKILL.md) | See what the agent understood while you can still correct it. Refine includes this step automatically. |
| [to-spec](.agents/skills/to-spec/SKILL.md) | Save a spec directly from a clear brief, or clarify open decisions with Refine first. Choose direct implementation for a small change, a task breakdown for a larger one, or stop at the document. |
| [to-tasks](.agents/skills/to-tasks/SKILL.md) | Split a spec into verifiable tasks with real dependencies. Ready tasks start automatically. Say “plan only” to stop after saving the plan. |
| [bug-report](.agents/skills/bug-report/SKILL.md) | Report a problem in your own words. The agent investigates the cause, clarifies misunderstood requirements with Refine, and hands the numbered report to Bug Fix. Say “report only” to stop after documentation. |
| [bug-fix](.agents/skills/bug-fix/SKILL.md) | Hand a numbered bug report to Implement for correction and delivery. The report records verification of the original failure. |
| [implement](.agents/skills/implement/SKILL.md) | Deliver a spec or ready tasks on a branch, commit the work, and request review. After approval it integrates and pushes the delivery under the repository's existing rules. |
| [prototype](.agents/skills/prototype/SKILL.md) | Try a design or feasibility question in a disposable experiment and carry the useful findings into a future implementation. |
| [architect](.agents/skills/architect/SKILL.md) | Compare two designs and decide which module owns each responsibility. Call it explicitly or let Implement consult it when a design choice affects several components. |
| [tdd](.agents/skills/tdd/SKILL.md) | Develop one observable behaviour at a time. Run a failing test, make it pass, and rerun it after any small refactor. |
| [code-review](.agents/skills/code-review/SKILL.md) | Review committed changes against the spec and the project's standards. A standalone review returns a verdict. During delivery, Implement takes care of corrections and requests another review. |

You can enter the workflow wherever your work already is. Examples for Codex:

- `$to-tasks Break down docs/specs/001-lorem-ipsum/spec.md. Plan only.`
- `$code-review Review the current branch against main using docs/specs/001-lorem-ipsum/spec.md.`
