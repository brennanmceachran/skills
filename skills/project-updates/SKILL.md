---
name: project-updates
description: Draft or publish concise, evidence-backed project or initiative updates in Linear. Use for project-level status communication assembled from tracker state, code review activity, repository plans, and runtime evidence; not for a single issue comment.
---

# Project Updates

Use the available Linear connector or API. Read [references/linear-api.md](./references/linear-api.md) before a GraphQL mutation or evidence upload. Resolve the target project and read its latest three to five updates before drafting.

## Gather And Judge

Gather what changed since the latest update from Linear issues and milestones, code-review status and checks, repository plans/workpads/docs, and the strongest available runtime or visual evidence.

Choose health honestly:

- `onTrack`: meaningful progress with no material delivery risk now.
- `atRisk`: progress exists, but blockers, scope, or timing could derail the next milestone.
- `offTrack`: the goal is materially slipping or the path is not credible.

Compare progress with the project's stated goal, not raw activity. Use the strongest two to five proofs. If credible proof is absent, keep the update text-only and say what remains uncertain.

## Write

Keep the update short, concrete, and pleasant to read:

```md
<Project> is <on track / at risk / off track> because <reason>.

What changed:

- <outcome and strongest proof>

Why it matters:

- <movement toward the goal>

Risk / watchpoint:

- <main risk or no new blockers>

Next:

- <next meaningful step>
```

Do not derive status from commits alone, claim green health while validation is red, bury schedule risk, dump every merged change, or include inaccessible/private evidence.

Publishing, editing, deleting, or uploading evidence is an external mutation and requires user authorization. Resolve the exact project first. Use the connector available in the session rather than assuming arbitrary GraphQL. Verify the returned update and health after publishing.
