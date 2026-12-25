# AI Playbook

**Version 0.4.0** · [Installation](#installation) · [Entry points](#choose-your-entry-point) · [Modes](#choose-when-to-start-and-stop) · [Workflow](#workflow) · [Glossary](#glossary) · [Skills](#use-the-skills)

AI Playbook helps you turn an idea into a change you can test and review. Describe what you want, what already exists and where the agent should stop. You can start with a whole product, a single change or a review of work already delivered.

> “In G001, E003, export the filtered bookings to CSV. Include only visible rows. Implement and test locally, then show me the result.”

## What changed since 0.3.0

- **Plan progressively.** The plugin now includes 27 skills, up from 12. Prioritise goals and epics first, then write specs for the next usable delivery. A small change can go straight to a short spec under its epic.
- **Resume from the roadmap.** Planning and development can happen in separate sessions. The ledger records dependencies, checks and saved versions so you can review one phase while work continues on the next.
- **Review the integrated result.** The repository adds a Product Owner profile for open product decisions. The independent Reviewer checks both the code and the user experience. See [project setup](#project-setup) to configure the profiles.

## Choose your entry point

Pick the row closest to your current decision. Each row is an independent way in. The examples use one rental service so you can see where a different request changes the route.

| What you have | Example request in chat | What happens next |
| --- | --- | --- |
| A new product | `$define-project Help customers book cars and staff manage availability. Save the vision and suggest goals. Stop there.` | Agree on users, quality, trade-offs and limits. Save the vision and identify candidate outcomes. |
| An existing product, a new outcome | `$define-goal Let staff schedule fleet changes without losing existing bookings. Document the goal and plan it.` | Reuse the vision, map the criteria to epics and plan the first phase. Later epics keep their scope without needing specs yet. Stop before development. |
| An open question | `$refine Which bookings should an export include? Help me choose the owning epic.` | Clarify material choices and restate the brief. If ownership is unclear, suggest an epic and ask. |
| An agreed small feature | `$to-spec In G001/E003, export the filtered bookings as CSV. Draft only.` | Save a minimal spec under the epic. Keep the draft outside the ready queue. |
| A precise edit to deliver now | `In G001/E003 add a CSV export of filtered rows. Implement and test locally.` | Go directly to a minimal spec, register it in the open goal plan and use the same test and review process. Skip project discovery. |
| An approved goal or interrupted work | `$execute-goal G001. Resume authorised work from the ledger. Stop after P002.` | Reconcile existing work, evidence and dependencies. Pick the next eligible spec within the limit. |
| A standalone brief or task plan | `$implement Finish the remaining tasks in docs/export/tasks.md locally.` | Continue the supplied plan. For work already on the roadmap, give the goal and spec IDs so the ledger governs its start. |
| A delivered version | `$roadmap Show me the oldest pending version and how to try it. Review only.` | Open the review queue. A summary leaves it unchanged. Only explicit feedback records a decision. |

### Other ways in

- **Unsure about an idea?** Use `$improve` for alternatives, `$challenge` to question assumptions or `$prototype` for an isolated experiment. Challenge returns evidence and questions. It cannot change your requirements.
- **A bug?** Ask `$bug-report Diagnose why a retired car is still bookable. Report only.` To repair it later, use `$bug-fix Fix the issue documented in bugs/001-retired-car.md.`
- **An audit?** Use `$code-review Review my local changes against the spec. Findings only.` For one risky test, try `$mutation-test Would the suite catch a booking that ends one day late?`
- **An operation the product already supports?** “Use the fleet panel to add a Clio on 1 June.” Use the authorised product interface. Adding a record needs no new spec. Building the scheduling panel is a product change.

### From discussion to delivery

You can split planning and implementation across conversations. For example, on an existing **open** goal:

1. `$refine I want an export for bookings. Identify the epic and clarify which filters apply.`
2. `$to-spec Save our agreement under G001/E003. Documentation only.` Keep the returned file link.
3. In a later session, provide that link. `I approve this brief for local implementation. Register it in G001 under E003 in guided mode. Show me the assigned ID and wait.`
4. Use the actual ID. `Start development of S004 in G001. Run its checks and independent review. Stop after this spec.`
5. Once its phase is delivered, `$roadmap Walk me through the oldest pending version. Let me try it before recording feedback.`

If the requested change revises an existing spec, give its ID and describe the difference. Keep its history and reopen the affected work. For a sealed goal, follow [the extension procedure](#extend-a-completed-goal).

## Choose when to start and stop

Set the **scope** (one spec, phase or goal), **mode** and **stopping point** in the request. “Chat only”, “draft only” and “plan only” all stop before implementation. Approving a vision or saving a spec alone never grants development permission.

| Mode in the goal plan | When authorised development starts | Example |
| --- | --- | --- |
| `guided` | After your explicit start for the prepared spec | “Prepare S004 in guided mode and wait.” Then “Start S004 in G001.” |
| `checkpoints` | When ready, until a named gate | “Implement G001 locally. Pause for my review after P001.” |
| `autonomous` (local default) | When ready, until the authorised scope ends or a blocker appears | “Deliver G001 locally. Show each phase and keep going.” |

Set project preferences in [AGENTS.md](AGENTS.md) or ask `$init` to propose a change for your approval. The goal's [roadmap.json](.agents/skills/roadmap/plan.json) records `mode`, the optional plan gate (`checkpoint`) and each phase's `after` policy. Use `continue` to keep working, `review` to wait for feedback or `authorize` to require fresh permission. Existing restrictions carry over when you resume.

Automatic progress requires an active session. The ledger cannot wake agents. Commit, push, pull requests and deployment each need explicit authority for their targets.

## Glossary

### How work is organised

**Project → Goal → Epic → Spec** tells you where a change belongs. **Phase** tells you when you can try it.

| Term | Question it answers | Rental service example |
| --- | --- | --- |
| **Project** | Who uses the product and why? | A rental service where customers book cars and staff manage the fleet. |
| **Goal** · `G001` | What outcome should users achieve? | Staff can prepare a daily booking report without copying rows by hand. |
| **Epic** · `E003` | Which capability contributes to that outcome? | Export booking reports. |
| **Spec** · `S004` | What single change can we verify? | With five bookings and two matching the filters, the CSV contains exactly those two bookings. |
| **Phase** · `P002` | Which changes can users try together? | Staff filter by date and status, then download the matching bookings. |

### How epics and phases fit together

Read **across a row** to follow one capability. Read **down a column** to see a version you can review.

| Epic within `G001` | `P001` · Daily report | `P002` · Report by status |
| --- | --- | --- |
| `E001` · Booking search | `S001` Select a day. | `S003` Filter that day by booking status. |
| `E003` · Report export | `S002` Download the day's bookings. | `S004` Apply both filters to the CSV. |

Each spec belongs to one epic and appears in one phase. A phase can span several epics. IDs stay stable when priorities change.

### Planning and review

| Term | What it means in practice |
| --- | --- |
| **Roadmap** | Prioritises goals and epics by value, feasibility and dependencies. Groups the next specs into a phase. |
| **Dependency** | A prerequisite for another item. Here, `S004` needs the status filter from `S003`. |
| **Ledger** | The goal's execution record in `roadmap.json`. It tracks work, checks, decisions and saved versions. |
| **Checkpoint** | An agreed pause, such as waiting for your feedback on `P001` before starting `P002`. |
| **Review queue** | Saved versions awaiting your feedback, oldest first. Without a checkpoint, authorised work can continue while you review them. |

## Workflow

The main agent coordinates planning using the [workflow rules](WORKFLOW.md). The [Product Owner](.codex/agents/product_owner.toml) helps resolve product questions. Once the brief is ready and authorised, the [Developer](.codex/agents/developer.toml) works directly with an independent [Reviewer](.codex/agents/reviewer.toml) and records the result. Unresolved decisions return to the coordinator.

```mermaid
flowchart TD
    project["New product · Define Project"] --> goal["New outcome · Define Goal"]
    goal --> epics["To Epics · map the full scope"]
    epics --> plan["Roadmap · prioritise goals and epics"]
    plan --> split["Decompose Epic · select the next delivery"]
    split --> spec["To Spec · one brief under its epic"]
    small["Small change · Refine if needed"] --> spec
    spec --> ledger["Goal roadmap.json"]
    resume["Resume · Execute Goal"] --> ledger
    ledger -->|Needs planning| plan
    ledger -->|Ready and authorised| dev["Developer · implement and test"]
    dev --> reviewer["Reviewer · technical and integrated checks"]
    reviewer -->|Changes requested| dev
    reviewer -->|Approved on the tested revision| record["Developer records evidence and progress"]
    record -->|Next eligible work| ledger
    record -->|Phase delivered| queue["Saved version and user review queue"]
    queue --> feedback["Roadmap · show oldest pending version"]
```

### Plan the next delivery

For a new goal, ask “Prioritise all booking epics, then detail only the first usable report.” The [progressive plan](.agents/skills/roadmap/session.md#progressive-planning) assigns every criterion to an epic up front. It can start with zero specs. One delivery can combine several epics. The coordinator can prepare one more phase ahead while development continues.

When all registered work is delivered and an epic still needs specs, the ledger reports `needs_planning` and identifies the next epic. Closing the goal requires complete coverage, accepted specs, verified deliveries and integrated review.

### Find the current state

The workflow creates these files in your project as you plan and deliver work. Existing projects can keep their own layout.

| Where to look | What it answers |
| --- | --- |
| `docs/product/vision.md` and `docs/product/roadmap.md` | Who is it for, what was agreed and what comes next? |
| `docs/product/roadmap.json` for multiple goals | Which goal has priority and which dependencies block it? |
| `docs/goals/G001-slug/epics/E003-slug/specs/S004-slug/spec.md` | What should change and how will it be verified? |
| `docs/goals/G001-slug/roadmap.json` | What is ready, active, blocked or accepted? Which version awaits feedback? |

Technical completion can coexist with pending user feedback. Review versions in order. Say “Approve P001 v1” or “Request changes to P001 v1 and recheck affected work”. A `preview_only` version is available for inspection until its original inputs and checks are revalidated.

### Extend a completed goal

> “Plan G003 on the verified G002 release. Check whether we can reuse its history before editing shared files. Test compatibility in G003.”

Live dependencies require current acceptance by default. For a specific historical release, verify its archive and pin the dependency explicitly. For older closures where the only drift is newly added files, [pin-history](.agents/skills/roadmap/session.md#reconstruct-a-historical-baseline) can verify the original state before the project index changes. Preserve originals that will be edited. If verification fails, revalidate the affected work. The extension must cover the current files and inherited behaviour with its own tests.

[Session commands](.agents/skills/roadmap/session.md) · [Planning and handoff](.agents/skills/execute-goal/goals.md)

## Installation

Choose your tool below. Codex installs the plugin for your profile. The other commands use the [skills CLI](https://github.com/vercel-labs/skills) and require Node.js 22.20 or later. Run them from the target project or add `--global` for a user-wide installation. The GitHub commands use the repository's default branch.

<details>
<summary>Codex</summary>

**First installation from GitHub**

```sh
codex plugin marketplace add catirito/AI-playbook
codex plugin add ai-playbook@catirito
codex plugin list --marketplace catirito
```

To update an existing Git marketplace installation, refresh the marketplace and reinstall the plugin.

```sh
codex plugin marketplace upgrade catirito
codex plugin add ai-playbook@catirito
codex plugin list --marketplace catirito
```

For a local checkout, use a fresh Codex profile and run `codex plugin marketplace add "$PWD"` from the AI Playbook root in place of the GitHub marketplace command. Then run the same plugin add and list commands. Check that `ai-playbook@catirito` is enabled and its version matches the [manifest](.agents/plugin.json).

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

### Project setup

The plugin installs the skills and their supporting files. The repository's `AGENTS.md`, `WORKFLOW.md` and three Codex agent profiles are separate. You can use individual skills immediately.

1. **Set project rules.** In your target project, ask `$init Preview the project instructions for planning and delivery. Keep my existing rules and wait for approval.` The [workflow](WORKFLOW.md) describes the routes to include. Keep existing project instructions intact.
2. **Configure roles for delegated work.** Review the [profiles](.codex/agents/) and copy the ones you need into your project's `.codex/agents/`. Check model availability and reconcile existing profiles before replacing anything. If independent review is unavailable, acceptance stays pending.
3. **Check the roadmap environment.** The roadmap CLI requires Python 3.9+ and a POSIX filesystem with file locking. Run it from the target project root. With a profile installation, use the installed script's absolute path as described in [Session commands](.agents/skills/roadmap/session.md).

## Use the skills

Skills are grouped by their primary purpose. You can call any skill directly.

### Management

Define product outcomes, plan delivery and assess the result.

| Skill | When to use it |
| --- | --- |
| [define-project](.agents/skills/define-project/SKILL.md) | Agree on a lasting product vision and decision principles. |
| [define-goal](.agents/skills/define-goal/SKILL.md) | Capture user intent, examples and reserved checkpoints. |
| [discover](.agents/skills/discover/SKILL.md) | Investigate factual gaps with safe, relevant sources. |
| [improve](.agents/skills/improve/SKILL.md) | Turn a rough idea into a user journey and separate required outcomes from optional ideas. |
| [challenge](.agents/skills/challenge/SKILL.md) | Question a premise, explain its impact and return any open decision without changing the agreement. |
| [to-epics](.agents/skills/to-epics/SKILL.md) | Group a broad goal into independently valuable capabilities. |
| [roadmap](.agents/skills/roadmap/SKILL.md) | Prioritise goals and epics, plan the next phase and show versions waiting for user feedback. |
| [decompose-epic](.agents/skills/decompose-epic/SKILL.md) | Identify candidate specs and explicit prerequisites within the selected epic. |
| [execute-goal](.agents/skills/execute-goal/SKILL.md) | Plan, start or resume an agreed goal. Check dependencies and advance through authorised phases. |
| [product-review](.agents/skills/product-review/SKILL.md) | Check the integrated experience against the agreed outcome, including journeys that span several specs. |
| [retrospective](.agents/skills/retrospective/SKILL.md) | Review delivery evidence and propose one improvement to the process. |

### Miscellaneous

Set project rules, clarify decisions and prepare briefs across planning and development.

| Skill | When to use it |
| --- | --- |
| [init](.agents/skills/init/SKILL.md) | Create `AGENTS.md` or update selected sections in a new or existing project. Discuss one decision at a time and approve the final preview before any edits. |
| [refine](.agents/skills/refine/SKILL.md) | Clarify a request through numbered questions. Each round shows the current confidence level. The interview ends with a restatement in your language. |
| [in-your-own-words](.agents/skills/in-your-own-words/SKILL.md) | Check a plain-language restatement of your request and correct any misunderstandings. Refine includes this step automatically. |
| [prototype](.agents/skills/prototype/SKILL.md) | Try a design or feasibility question in a disposable experiment and carry the useful findings into a future implementation. |
| [to-spec](.agents/skills/to-spec/SKILL.md) | Save an epic-owned brief. A draft stays outside the execution queue. Hand authorised work to development according to the selected mode. |

### Engineering

Plan technical work, implement changes, test behaviour and review the code.

| Skill | When to use it |
| --- | --- |
| [to-tasks](.agents/skills/to-tasks/SKILL.md) | Split a spec into verifiable tasks with real dependencies. Say “plan only” to stop there. Execution still requires authority and any agreed start. |
| [architect](.agents/skills/architect/SKILL.md) | Compare two designs and decide which module owns each responsibility. Use it directly or during implementation for high-risk decisions. |
| [implement](.agents/skills/implement/SKILL.md) | Deliver an authorised brief or ready tasks and request independent review. The [quality rules](.agents/skills/implement/quality.md) require self-explanatory code, prohibit code comments and keep documentation in separate files. |
| [tdd](.agents/skills/tdd/SKILL.md) | Identify meaningful edge cases. Develop one observable behaviour at a time. Run a failing test, make it pass and rerun it after refactoring. |
| [simplify](.agents/skills/simplify/SKILL.md) | Reduce specific complexity within scope. |
| [bug-report](.agents/skills/bug-report/SKILL.md) | Diagnose a reported problem and document its cause. Pass the report to Bug Fix only when correction is requested. |
| [bug-fix](.agents/skills/bug-fix/SKILL.md) | Hand a numbered bug report to Implement for correction and delivery. The report records verification of the original failure. |
| [acceptance-test](.agents/skills/acceptance-test/SKILL.md) | Check observable outcomes against the brief. |
| [mutation-test](.agents/skills/mutation-test/SKILL.md) | Inject a fault in a disposable copy. Report whether tests detected it, missed it or gave an inconclusive result. Leave the original code and tests untouched. |
| [security-review](.agents/skills/security-review/SKILL.md) | Examine sensitive paths and safeguards. |
| [code-review](.agents/skills/code-review/SKILL.md) | Review a working tree, commit range or pull request against the spec and project standards. Return findings and an independent verdict without modifying files. |
