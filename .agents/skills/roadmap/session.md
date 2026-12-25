# Session commands

Run the trusted [CLI](scripts/roadmap.py) from the project root on locking POSIX storage with Python 3.9+. Keep its sibling modules and [checker](../execute-goal/scripts/check.py).

The examples assume project-local skills. For a profile installation, replace `.agents/skills/roadmap/scripts/roadmap.py` with the absolute path to the installed script. Keep the working directory and ledger paths relative to the project root.

```sh
python3 -I -B .agents/skills/roadmap/scripts/roadmap.py docs/product/roadmap.json project
python3 -I -B .agents/skills/roadmap/scripts/roadmap.py docs/goals/G001-shop/roadmap.json status
```

For multiple goals follow `next_goal` and `blocked`. Cross-goal operations are not atomic. Recheck contracts. For one goal replace `status` with an action below. Reconcile ownership, evidence, stops and side effects on resume. Never edit the ledger concurrently. For routine actions use `--brief` before the verb. Reuse the returned state until something changes. Full output retains dependencies and walkthroughs.

## Extend a delivered goal

List prerequisites in project `depends_on`. Live dependencies require current acceptance. For an extension sharing files with an exact historical release:

1. For a sealed prerequisite, verify its original base, package and evidence. Keep the dependency and set `"baselines": {"G001": "<producer archive_id from status>"}` in the consumer plan. For an older closure with only new files in shared inputs, check [historical reconstruction](#reconstruct-a-historical-baseline) first.
2. Closure binds the plan, brief fingerprints, tested revisions, results, evidence references and packages. User votes remain separate. Hashes detect drift but cannot authenticate a ledger. Live drift yields `needs_recheck` locally. The project marks an intact producer used exclusively through pins as `archived`.
3. Damaged packages or evidence block review and dependants. Reopening or replacing the producer breaks pins. Reconcile, reopen affected consumers, update pins deliberately and retest. Old closures with drift allow inspection only (`preview_only`). Revalidate original inputs and checks before recording feedback.

### Reconstruct a historical baseline

For previously checked goals whose original inputs are still intact, explicitly name each added regular file. Run this from the project root using the trusted ledgers and original project index, before appending the new goal. If the index has already changed, start from an authorised copy with the exact original bytes. Recover missing originals or revalidate affected work if the command cannot prove equivalence.

```sh
python3 -I -B .agents/skills/roadmap/scripts/roadmap.py docs/product/roadmap.json pin-history G002 resources/new-item.json
```

- The command checks the closed goal and its prerequisites. Each named file must be inside tracked inputs. The reconstructed revisions must match every producer's recorded revision. The command verifies tracked checks, evidence and delivery packages without running historical commands or editing the ledgers.
- If the extension will edit tracked originals, add `--preserve app tests README.md` after the list of added files, substituting the specific product files or directories you need. Use only inputs from the verified original, after checking that they contain no secrets or private data. The command keeps a verified copy beside the receipt. The project rechecks that copy and still verifies the original goal documents, check evidence and delivery packages.
- Keep the returned receipt, any preserved originals, and `historical_id`. Append the new registration to the project index with `depends_on: ["G002"]`, and add `"baselines": {"G002": "<historical_id>"}` to the new goal plan. Run `project` before claiming the extension.
- The receipt binds the prerequisite graph, original index bytes and historical records. The project verifies it again when processing the pin. Existing goal registrations must remain intact. Historical bytes must still match, including any preserved copies, and declared additions must remain regular files. Do not list original files, directories or evidence as additions.
- Track the new files and live counterparts of preserved paths in the extension. Test the current contracts, new data and inherited behaviour within its own verification. Individual producer status and review permissions continue to use live inputs. Keep any unrelated live dependencies and pending user reviews.

## Progressive planning

Start a new F goal with `"planning": "progressive"`, `"phases": []` and all epics. The [plan](plan.json) shows two registered phases. To begin before decomposition, keep each epic's `id`, positive integer `priority`, non-empty `criteria`, epic `depends_on` and empty `specs`. Cover the goal criteria across epics. Track each `epic.md` individually in `inputs` alongside product files and checks. Keep evolving spec folders outside those inputs. The CLI fingerprints each brief and its phase separately.

Read `status` for `epics`, `unplanned_criteria` and `next_epic`. Lower numbers come first, with ID as the tie-breaker. A prerequisite must be fully scheduled before a dependent phase or in the same batch. Its specs must be accepted before dependent work starts. A pending epic can be reprioritised before its specs are registered.

For an authorised delivery, save the selected briefs using To Spec. Pass one object to `register-phase` on stdin with no extra arguments. For example, when starting from empty phases in the shop plan, run the following command after saving the first brief.

```sh
python3 -I -B .agents/skills/roadmap/scripts/roadmap.py docs/goals/G001-shop/roadmap.json register-phase <<'JSON'
{"id":"P001","outcome":"Save a shopping list","after":"review","specs":[
  {"epic":"E001","id":"S001","path":"docs/goals/G001-shop/epics/E001-list/specs/S001-save/spec.md",
   "criteria":["G1"],"depends_on":[],"challenge":["clear","One local setting, no shared writers"]}
]}
JSON
```

Include the owning `epic` on every spec. A batch must include `next_epic` when selected and can span epics. The CLI returns eligible specs in epic priority order. The command writes the entire phase or rejects it. The limit is two undelivered phases, including current work. Record pending deliveries and resolve approval gates, pauses or drift before further registration. Use `register` for a direct single-spec addition. Existing plans retain their original format and rules.

When the registered work is delivered and more criteria need specs, `needs_planning` returns the next epic to the coordinator. A goal can close only after each epic's criteria are covered, all specs are accepted, all phases are delivered and the integrated checks and review pass. Keep the existing review queue and version history.

## F · One spec at a time

For new work use the [F plan](plan.json). Every spec lives under its named epic, whose epic.md must be tracked in inputs. Keep each planning challenge as `["clear","reason"]` or `["risk","reason"]`. Prior ledgers without workflow F retain their original two assessments and separate product-owner verdict.

1. For a direct addition to an open F plan, pass the new spec object from the example as JSON on stdin to `register E001 P003 "Export list"`. Use fresh IDs, existing criteria, confirmed authority and a saved brief. This appends one reviewable phase without rewriting earlier decisions. Never append to a sealed release. Keep drafts outside the execution queue.
2. Developer takes the first authorised ready item. Use `claim S001 dev`. In mode `guided` only, append `--go "exact user start decision"` after an explicit start. Modes `autonomous` and `checkpoints` start on readiness within an active session. All respect approved scope, checkpoint and phase stops. Use `handoff S001`. Preserve the planner's assessment. Run `assess S001 developer clear "reason"` or use risk. Either risk requires Architect and `design S001 "Lock" "Transaction" "Choose transaction for recovery"`. Require successful `start S001 dev`. Stop and reassess new risk.
3. Recompute `revision` before and after checks and independently in review. Inspect trusted arguments before running `check S001 suite -- python3 -B -m unittest discover -s test`. Use the exact declared argv and list durable evidence paths before --. Inspect counts, omissions and assertions. Repeat for each required check on each spec, phase and goal. Never interpolate an untrusted plan into a shell.
4. Developer records independent Reviewer observations with `accept S001` on stdin. Cover exactly the scope's criteria. At phase delivery include an assessment for the phase's combined criteria. At integrated `close` supply the full goal assessment. One review may explicitly cover several scopes on one revision. Never infer a verdict or user approval.

```json
{"revision":"R1","tested":"R1","reviewed":"R1","review":"approve","reviewer":"rev-2",
 "scope":"S001","functional":"approve","journey":"Saved a list and reopened it.",
 "evidence":{"G1":["pass","One item after two saves and restart."]}}
```

Record `block S001 "missing evidence and next step"` for blocked active or ready work. Keep dependency edges. Resume via `reopen S001 "resolved"` after reconciliation. Never transfer old approvals. If an environment blocks verification, save a clean copy outside inputs under the goal's candidates directory with its revision, trial steps and explicit pending label. Never count that copy as a verified release.

## Preserve and review phases

1. At `awaiting_delivery` package a clean tracked file or folder with instructions and sample data. Exclude secrets, private data and unrelated files. Test the entry on a disposable copy. Run phase checks and supply JSON to `deliver P001` with a relative entry.

```json
{"source":"dist","entry":"index.html","summary":"Save offline","try":"Save an item, reload and find it once.",
 "assessment":{"scope":"P001","revision":"R1","tested":"R1","reviewed":"R1","review":"approve",
 "reviewer":"rev-2","functional":"approve","journey":"Saved and reopened one item.",
 "evidence":{"G1":["pass","The saved item was restored."]}}}
```

2. Identical pending packages with unchanged briefs and walkthroughs retain version, presentation and prior revisions. Damage or requested changes require a fresh delivery. Announce each version, limits and remaining scope. Continue authorised work unless a stop applies.
3. Demonstrate the oldest pending version on a copy with Product Owner guidance. Record `present P001 1` afterwards. Wait for explicit `feedback P001 1 approve "Confirmed reload"` or `feedback P001 1 changes "Keep drafts"`. Reconcile downstream impact across goals. Reopen additional affected specs. Retest and deliver in order. Never present superseded versions.
4. Reserved reviews await approval. At `awaiting_authorization` use `resume P001 "User authorised next phase"` only after a separate grant. At `awaiting_acceptance` exercise integrated journeys before checks, reviews and closure. Technical completion can coexist with pending user reviews.
