# AI Playbook

AI Playbook helps you take a request from an initial conversation to a verified change. Start with an idea, an existing specification, or a branch that needs review.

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

You can call any skill directly or use it as part of a workflow. No custom profiles are required.

Use **Init** when setting up a project or revising its local rules. If your project already has the instructions it needs, skip this step. To explore an idea, start with **Refine**. If a decision needs an experiment, try **Prototype** before asking **To Spec** to document the result.

### Shared

| Skill | When to use it |
| --- | --- |
| [refine](.agents/skills/shared/refine/SKILL.md) | Clarify a request through numbered questions. Each round shows the current confidence level. The interview ends with a restatement in your language. |
| [in-your-own-words](.agents/skills/shared/in-your-own-words/SKILL.md) | Check a plain-language restatement of your request and correct any misunderstandings. Refine includes this step automatically. |

### Engineering

| Skill | When to use it |
| --- | --- |
| [init](.agents/skills/engineering/init/SKILL.md) | Create `AGENTS.md` or update selected sections in a new or existing project. Discuss one decision at a time and approve the final preview before any edits. |
| [to-spec](.agents/skills/engineering/to-spec/SKILL.md) | Save and link the spec. Once the requirements are confirmed and approved, proceed to Implement. Say “documentation only” to stop at the spec or request a task breakdown. |
| [to-tasks](.agents/skills/engineering/to-tasks/SKILL.md) | Split a spec into verifiable tasks with real dependencies. Ready tasks start automatically. Say “plan only” to stop after saving the plan. |
| [bug-report](.agents/skills/engineering/bug-report/SKILL.md) | Investigate a reported problem, clarify misunderstood requirements with Refine and pass the numbered report to Bug Fix. Say “report only” to stop after documentation. |
| [bug-fix](.agents/skills/engineering/bug-fix/SKILL.md) | Hand a numbered bug report to Implement for correction and delivery. The report records verification of the original failure. |
| [implement](.agents/skills/engineering/implement/SKILL.md) | Implement a brief or ready tasks, verify the result and request independent review. For an approved spec, commit, merge and push by default once all required checks and approvals pass. User restrictions and repository rules take precedence. |
| [prototype](.agents/skills/engineering/prototype/SKILL.md) | Try a design or feasibility question in a disposable experiment and carry the useful findings into a future implementation. |
| [architect](.agents/skills/engineering/architect/SKILL.md) | Compare two designs and decide which module owns each responsibility. Use it directly or during implementation for high-risk decisions. |
| [tdd](.agents/skills/engineering/tdd/SKILL.md) | Develop one observable behaviour at a time. Run a failing test, make it pass, and rerun it after any small refactor. |
| [code-review](.agents/skills/engineering/code-review/SKILL.md) | Review a working tree, commit range or pull request against the spec and project standards. Return findings and an independent verdict without modifying files. |

### Examples for Codex

- `$init Review our project and update only the verification and delivery rules in AGENTS.md.`
- `$to-spec Document the agreed changes to inventory reservations. Documentation only.`
- `$to-tasks Break down docs/specs/001-lorem-ipsum/spec.md. Plan only.`
- `$code-review Review the current branch against main using docs/specs/001-lorem-ipsum/spec.md.`

## Workflow

```mermaid
flowchart TD
    accTitle: From a request to a reviewed change
    accDescr: Init optionally sets project rules. Approved specs, ready tasks and confirmed bug reports lead to Implement. Use Architect for high-risk decisions and TDD for behaviour changes. Code Review checks the result independently.

    setup("<b>Init</b><br/>Set project rules")
    refine("<b>Refine</b><br/>Clarify the goal")
    restate("<b>In Your Own Words</b><br/>Check the brief")
    prototype("<b>Prototype</b><br/>Test an idea")
    spec("<b>To Spec</b><br/>Record the agreement")
    tasks("<b>To Tasks</b><br/>Split the delivery")
    bug("<b>Bug Report</b><br/>Establish the cause")
    fix("<b>Bug Fix</b><br/>Prepare the correction")
    build("<b>Implement</b><br/>Build and verify")
    design("<b>Architect</b><br/>Compare designs")
    tdd("<b>TDD</b><br/>Test each behaviour")
    review("<b>Code Review</b><br/>Check the delivery")

    refine -->|Restate| restate
    restate -->|Correct| refine
    refine -->|Request a spec| spec
    refine -.->|Experiment| prototype
    prototype -.->|Request a spec| spec

    spec -->|Requirements confirmed and approved| build
    spec -.->|On request| tasks
    tasks -->|Ready tasks| build
    bug -->|Confirmed report| fix
    fix --> build
    setup -.->|Project rules| build
    build -.->|High-risk decisions| design
    build -.->|Behaviour changes| tdd
    build --> review
    review -->|Changes requested| build
```
