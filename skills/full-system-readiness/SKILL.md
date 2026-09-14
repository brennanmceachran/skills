---
name: full-system-readiness
description: Initiate and run the project's full-system readiness workpad for a large integration branch, bundled PR, or release candidate. Use when the user asks to start, continue, beta-test, or execute the full system readiness checklist/run, especially when they want an agent to drive the app with agent-browser, record evidence in a workpad, verify bugs with sub-agents, and produce a final ready/blocked verdict.
---

# Full System Readiness

## Core Contract

Run the checked-in readiness process, not an improvised QA pass. Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

Use the project's full-system readiness checklist (for example, `docs/full-system-readiness-checklist.md`) as the source template. Copy it
into a working artifact, work through it from top to bottom, update checkboxes
and notes as evidence is collected, and end with an explicit final verdict.

Do not treat this as a bug-fixing workflow. Keep moving unless the stop
conditions in the workpad say the current section is blocked.

## Start Or Resume

1. Read the project's full-system readiness checklist. If no equivalent checklist exists, report the missing prerequisite and obtain one before claiming to execute the full readiness process.
2. Use the user-provided workpad path, or default to `workpad.md` at the repo
   root.
3. If the workpad already exists, read it and continue from the current checkbox
   state. Do not overwrite it unless the user explicitly asks to restart.
4. If the workpad does not exist, copy the current checklist into it.
5. Record branch, commit SHA, comparison base, app URL, accounts, browser
   matrix, and any evidence folder or notes path as soon as those values are
   known.

## Browser Driver

Prefer the `agent-browser` CLI for agent-run passes.

Use named sessions so the run stays readable:

- `visitor` for the public demo surface (for example, `/demo/<fixture>`) signed out.
- `employee` for the employee workspace (for example, `/conversations`) signed in.
- `operator-2` for second-operator collaboration checks.
- `admin` for the administration surface (for example, `/admin`).
- `docs` for the docs workbench.

Use snapshots, URL checks, screenshots, and text extraction as evidence. Close
all `agent-browser` sessions before finishing.

## Execution Rules

- Start with the happy path: start the complete local development environment through its canonical entrypoint (for example, `pnpm dev`).
- Use recovery commands only when the canonical development startup fails or points to them.
- Run cheap automated gates before the long click pass.
- Keep production build and Docker-shaped proof near the end.
- Check off rows only when the evidence supports the row.
- For partial success, add a note beside the row or in the Bug Log, then decide
  whether the row can honestly be checked.
- Keep the workpad current after each section or meaningful discovery.
- Avoid changing product code during the readiness run unless the user
  explicitly changes the task from readiness verification to repair.

## Bug Handling

Follow the workpad stop conditions exactly.

For non-blocking bugs:

1. Log the bug in the workpad Bug Log.
2. Continue the readiness run.

For bugs that look real but need independent verification:

1. Launch a sub-agent to reproduce and validate the bug.
2. Keep the main readiness run moving where possible.
3. If reproduced, have the sub-agent use the Linear MCP to create a bug-fix
   ticket in the project associated with the current work, in the pickup-ready state (for example, `Todo`).
4. Paste the Linear link into the workpad Bug Log.

Pause only the affected section when the bug prevents meaningful readiness
proof, risks corrupting state, or blocks many later checks.

## Final Response

End with:

- The workpad path.
- The final verdict: ready, ready with known non-blockers, or blocked.
- Blocking and non-blocking Linear issue links.
- Commands that passed, failed, or were skipped.
- Any running sessions or dev processes that were intentionally left active.
- A concise note about what changed in the checklist or process, if the run
  taught something new.
