---
name: full-system-readiness
description: Run or resume a fixed, evidence-backed full-system readiness checklist for a large integration branch, release candidate, or bundled change, ending with an explicit ready or blocked verdict. Use for systematic readiness runs; use an open-ended gauntlet for exploratory bug hunting.
---

# Full System Readiness

Run the project's checked-in readiness process when one exists. Otherwise use a clearly labeled generated workpad for this run.

## Discover The Contract

Read repository instructions and search for a readiness checklist, release checklist, workpad template, verification commands, local-runtime instructions, and evidence conventions. Prefer the project's canonical files and commands. If no checklist exists, create a proportional workpad from the request, acceptance criteria, changed surfaces, and discovered verification paths. Label it `Generated readiness workpad` and record that it is specific to this run rather than repository policy. Proceed through safe QA already authorized by the user's readiness request; ask only when a test needs new authority, credentials, destructive access, or a material product decision.

Use a user-provided workpad path. Otherwise use the established workpad location, or a clearly named local workpad when no convention exists. Resume an existing workpad; do not overwrite it unless the user asks to restart.

Record the tested revision, comparison base, environment, URLs, safe test accounts or fixtures, browser/device matrix, and evidence location.

## Run The Checklist

1. Start the system through the documented full local or staging entrypoint.
2. Run cheap automated gates before long interactive passes.
3. Work top to bottom and keep checkboxes and notes current.
4. Check a row only when observable evidence proves it.
5. Note partial, skipped, or environment-limited checks.
6. Run required production-shaped proofs near the end.
7. Close sessions and temporary processes unless asked to keep them running.

Use available browser automation and named sessions for distinct actors. Preserve role isolation. Capture URLs, snapshots, screenshots, recordings, logs, traces, database facts, or command output according to what each assertion requires.

## Bug Handling

Read and obey the project's bug-reproduction doctrine and workpad stop rules.

- Log non-blocking findings and continue.
- Pause only the affected section when a failure prevents honest proof, risks corrupting data, or invalidates many later checks.
- Do not change product code unless the user expands the task to repair.
- Independently verify uncertain high-impact findings when authorized and tooling permits.
- Create external tickets or comments only when authorized. Discover the configured tracker, project, and state conventions.
- Exercise destructive or submission flows only against fixtures or environments explicitly approved for testing. Never infer permission to contact real people, create real transactions, or mutate customer data.

## Verdict

End with exactly one verdict: `ready`, `ready with known non-blockers`, or `blocked`.

Report the workpad path, blockers and non-blockers, linked follow-ups when created, commands and sections that passed/failed/skipped, material evidence, tested revision/environment, and any processes intentionally left running.
