---
name: cross-agent-collaboration
description: Coordinate Codex and Claude Code in the current worktree. Proactively use Fable for substantial planning, architecture consultation, and independent review; Opus for UI and animation; and Codex for implementation, debugging, refactors, and tests when Claude coordinates. Use for explicit requests to consult or delegate to either agent.
---

# Cross-Agent Collaboration

The agent holding the user's task coordinates the work and owns the final result.
Launch the specialist CLI from the present working directory: the child uses this
same worktree, including uncommitted files. Do not create another worktree, pass
`--worktree`, switch branches, or change directories to launch a delegate. Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

## Route

- **Codex coordinating:** implement directly; consult Fable before substantial
  architectural or planning decisions and get independent Fable review before
  finalizing substantial work. Delegate bounded UI, animation, and visual craft
  work to Opus.
- **Claude coordinating:** own problem framing, architecture, design judgment,
  and integration. Delegate defined implementation, debugging, refactors, and
  tests to Codex. Use a fresh Fable session for independent consultation/review
  and Opus for substantial UI implementation.
- Keep trivial work local. Honor explicit user choices. Do not repeat equivalent
  reviews of unchanged work. Delegated workers execute directly without launching
  another agent or handing the assignment back.

Use `--model fable` for consultation/review and `--model opus` for UI implementation.
Codex workers use the configured model unless the user specifies one. Do not
silently substitute a model after an error.

Default Claude delegates to `--permission-mode auto` with their normal tool set
and configured integrations. Define consult/review/implementation authority in
the brief; do not turn every review into a tools-only file reader. Auto mode
evaluates actions; it does not transfer the parent's OS permissions or tools.

## Handoff

Announce who is doing what. Read [references/handoff.md](references/handoff.md)
for the initial-handoff and follow-up templates and the fork/fresh/resume distinction.
Our cross-agent CLI calls start fresh: sharing the worktree does not share the
conversation, parent tools, or later user messages.

For substantial delegation, write a complete initial brief with the user's intent
and corrections, decisions and rejections, current state, source evidence, exact
assignment, authority, and acceptance criteria. Preserve relevant user wording;
do not replace it with generic worker instructions. Attach available relevant
history and evidence with explicit coverage and readable paths. Keep crucial
context inline and use supporting files for depth.

Choose consult, independent review, or implementation and tailor the deliverable
accordingly. Have the worker state its understanding and assumptions, and return
specific questions when blocked. Independent review starts fresh with full user
requirements and evidence; continuation uses the existing worker plus a delta.

For Opus UI work, include the `product-design-system` skill, the
running URL from checking the local development environment's status (for example, `pnpm local:status`), and relevant screenshots/interaction states.
Give the worker ownership of rendering, inspection, and refinement using the
agent-browser skill and available local tools. Include a working runtime URL or
assign startup to one owner. When a required browser capability is only available
to the coordinator, return captures to the same worker for refinement. Do not
default to implementation without a way to inspect the result.

## Launch, supervise, integrate

Follow [references/invocation.md](references/invocation.md) for exact launch,
stream parsing, result checks, and resume commands. Use a tracked shell process,
not a new user-facing task or a detached background process.

Record HEAD and `git status --short` before launch. Give each area one writer;
keep reviewed files stable until the review ends. While waiting, inspect related
code, prepare the next brief, or run independent checks. Coordinate expensive
build/test/dev commands with the worker so both do not start competing runs.
Use the runbook's environment preflight to align artifact directories, services,
browser access, and verification ownership before dispatch.

After the worker exits, read its result and actual diff. Verify findings against
the code and latest user intent, including steering received since dispatch; act
on evidence rather than accepting every recommendation. Resume the
specific session for corrections. Repeated failure at the same boundary calls for
diagnosing that boundary, not restarting the worker with the same brief. A fresh
assignment or independent review gets a fresh session.

The coordinator owns integration checks: the project's full static checks (for example, `pnpm check-all`), the project's runtime tests (for example, `pnpm test`), and the
required mutation gate before mergeability, plus applicable runtime/browser proof.
Focused package checks are useful worker evidence, not substitutes for those gates.
Use the project's formatter commands (for example, `pnpm format` or `pnpm format:fix` using oxfmt) for formatting. Report unrun checks honestly and summarize
the specialist's material contribution in the final result.
