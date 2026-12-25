# Check one proposed operation

From this skill directory run `python3 scripts/check.py` with JSON on stdin.

```json
{
  "mode": "autonomous", "approved": false, "action": "local", "grants": [],
  "revision": "R1", "review": "approve", "reviewed": "R1", "tested": "R1",
  "criteria": ["A"], "evidence": {"A": ["pass", "After saving twice and reloading, one item appeared."]}
}
```

Use explicit brief approval for `approved` and independently confirmed Git grants for this target only. Bind revision to base, scoped content and agreed brief. Supply actual tested and independently reviewed IDs. Require a concrete pass for every criterion and project check. Recheck affected work and carried evidence after changes.

Exit 0 indicates consistent fields, 1 means hold. The checker cannot authenticate claims, grant permission, inspect Git or execute actions.
