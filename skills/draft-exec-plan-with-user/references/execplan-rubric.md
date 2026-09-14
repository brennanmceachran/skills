# ExecPlan Rubric

Use this as the final quality gate before you call an ExecPlan strong enough to check in.

The plan should pass these tests:

## Business Truth

The reader should understand what user-visible behavior is being added and why it matters. A good plan usually includes one concrete proof story that makes the outcome easy to picture. If the work depends on a precondition, seeded data, or a rollout-only assumption, that must be visible near the top of the plan.

## Codebase Truth

The plan should describe what is true today in the real code, not what we wish were true. The owning seams, packages, files, and runtime path should be explicit enough that a novice can navigate without guessing.

## Locked Rules

The design constraints that are already settled should be gathered in one place. A future implementer should not have to reconstruct which key names, ownership boundaries, temporary assumptions, or banned transition shapes were already decided.

## Milestone Quality

Each milestone should produce a real proof unit rather than an abstract implementation chore. A good milestone makes the end state concrete, explains what wrong shape should not survive, and freezes the important seam with a tiny vignette only when needed.

## Proof Quality

The validation language should prove the actual claims the plan makes. If the plan claims continuity, the proof should show continuity. If it claims one exact boundary path, the proof should show that path. If it claims a route is dev-only, the proof should show that too.

## Novice Test

Read the plan as if you were the future implementer with only the working tree and this file. If you would still need to invent the seam, invent the proof, or ask “what exactly am I supposed to make true here?”, the plan is not ready.
