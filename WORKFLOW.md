# From a request to an outcome

The main agent selects a route by intent, existing evidence and the requested stopping point. Read the matching local skill at the point of use. Keep the user's latest corrections, scope, authority, budget and reserved choices across handoffs. When delegated a specific task, do that task and return the evidence. Never start a second coordinator.

## Choose the entry

| Situation | First action | Continue only within the request |
| --- | --- | --- |
| Question, advice or review | Answer in chat or use [Code Review](.agents/skills/code-review/SKILL.md) | Report findings. No product edits. |
| Project instructions requested | [Init](.agents/skills/init/SKILL.md) | Preview only the applicable instructions and preserve existing rules. |
| New product | [Define Project](.agents/skills/define-project/SKILL.md) | Establish the vision once, then identify distinct outcomes with [Define Goal](.agents/skills/define-goal/SKILL.md). |
| Existing business operation | Use or explain the existing product within authority | Verify the result. Creating a record through the product requires no development plan. |
| Change within an existing outcome | Identify the affected agreement and risk | Reuse the epic and spec. Reopen affected tracked work via [Execute Goal](.agents/skills/execute-goal/SKILL.md). For a new delta use the small edit route. |
| Material expansion | [Define Goal](.agents/skills/define-goal/SKILL.md) | Reuse the vision, append an outcome and preserve earlier history. |
| Review delivered progress | [Roadmap](.agents/skills/roadmap/SKILL.md) | Show the oldest pending version with Product Owner guidance. Record explicit feedback and revalidate affected work. |
| Resume a standalone spec or task plan | [Implement](.agents/skills/implement/SKILL.md) when authorised | Check its brief, actual state and remaining limits. Continue that plan without inventing a goal. |
| Agreed goal or continuation of a goal | [Execute Goal](.agents/skills/execute-goal/SKILL.md) | Reconcile existing progress. Plan missing work, then execute only what is authorised. |
| Specific standalone feature | [To Spec](.agents/skills/to-spec/SKILL.md) | Use [To Tasks](.agents/skills/to-tasks/SKILL.md) for a requested plan or dependent pieces. |
| Precise small edit | [To Spec](.agents/skills/to-spec/SKILL.md) | Minimal epic-owned spec. Skip global discovery, preserve delivery checks. |
| Reported symptom | [Bug Report](.agents/skills/bug-report/SKILL.md) | Stop at diagnosis unless correction is requested. |
| Requested repair with a diagnosed report | [Bug Fix](.agents/skills/bug-fix/SKILL.md) | Reuse the report and verify the original failure. |
| Targeted test sensitivity check | [Mutation Test](.agents/skills/mutation-test/SKILL.md) | Report the isolated result. A test audit grants no permission to edit the product. |
| Experiment | [Prototype](.agents/skills/prototype/SKILL.md) | Deliver an isolated demonstration. Stop unless more was requested. |

Explicit limits win. Identify autonomy, outcome and stopping point independently. A proposal stays in chat. For documentation or planning only, stop at the requested document, roadmap, epic or spec. A project may identify several goals. A goal can contain several epics. A new phase or a fix inside an existing goal does not imply a new goal.

For rough ideas use [Improve](.agents/skills/improve/SKILL.md). Check the interpretation with [In Your Own Words](.agents/skills/in-your-own-words/SKILL.md). Use [Refine](.agents/skills/refine/SKILL.md) only for unresolved decisions. When a design is open, apply [quality discovery](.agents/skills/define-project/quality.md). For high-impact technical decisions use [Architect](.agents/skills/architect/SKILL.md) before the risky edit.

## Who resolves a challenge?

At the first material product decision, apply [Challenge](.agents/skills/challenge/SKILL.md) even to detailed requests. It returns findings to its caller. For a standalone critique, stop there. Otherwise the main agent coordinates the response.

- The coordinator corrects a team-only assumption when evidence shows it contradicts a clear user choice. Preserve the user's requirements and informed exceptions.
- Resolve delegated choices within their limits. Consult the Product Owner for product questions the existing agreement can answer.
- If user requirements conflict or material intent remains unclear, explain the observable difference, recommend an option and ask the user which takes priority before presenting the affected plan. Keep only the disputed work pending.

Carry the decision, its source and the distinguishing example into the spec and review.

## F · Independent loops

For new work use F. Coordinator owns discovery, Challenge, authoring, priority and exceptional decisions. For goals use To Epics, then [Roadmap](.agents/skills/roadmap/SKILL.md) to prioritise goals and epics. Decompose only the selected work and use To Spec before phase registration. On `needs_planning`, prepare the next authorised phase. Record the planning risk in each spec. For a small feature go directly to its epic and To Spec. The ledger is the handoff. Preserve legacy records and their gates.

Local execution defaults to autonomous. Guided needs an explicit start after briefing. Checkpoints start automatically and pause at the named gates. Respect documentation-only requests, scope, budget, approvals and stop conditions. Git operations require separate grants on named targets. Never infer deployment authority.

Once ready and authorised, delegate the development loop once per authorised slice to Developer with the plan path, original intent, corrections, authority and stops. Developer handles reservation, Architect, implementation, independent Reviewer, fixes, evidence and delivery. Reviewer owns both technical and integrated product validation. Product Owner answers open questions only. Do not poll, inspect unfinished work, repeat checks or add an approval round. Wait for a reviewed delivery or exception. If a parent must relay an agent request, forward it once without taking over. No independent reviewer means pending. Report phases and user feedback separately. Never interpret silence as consent.
