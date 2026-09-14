---
name: cross-agent-collaboration
description: Coordinate Codex and Claude Code in the current worktree. Use focused consultation, implementation, and independent review with the available agents and the user's model preferences. Use for explicit requests to consult or delegate to either agent.
---

# Cross-Agent Collaboration

The agent holding the user's task coordinates the work and owns the final result.
By default, launch the specialist from the current working directory so it sees
the same worktree, including uncommitted files. Honor user requests for isolation;
make any separate checkout explicit and define how changes will be integrated.

## Route

- Keep trivial work local. Delegate a concrete bounded outcome when a specialist
  or independent perspective would materially improve the result and the host
  and user permit delegation. Honor explicit model and agent choices.
- With Codex coordinating, use Claude for consultation or independent review
  when useful, and for UI craft when that is the preferred specialist. With
  Claude coordinating, use Codex for bounded implementation or debugging when
  useful. The coordinator owns integration and verification.
- Select models from the installed CLI's current supported options and the
  user's preferences. Do not hardcode an alias, silently substitute after a
  failure, or assume the parent and child share model availability.
- Delegated workers execute their assignment directly without recursively
  delegating. Give each writable area one owner.

Use the host's normal approval mode and configured integrations. Verify the
installed CLI's supported flags before launch. A child never inherits broader
OS permissions or connector access merely because the parent has them. Do not
weaken permissions to bypass a failed launch; report the actual missing capability.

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

For UI work, include the project's design guidance, an actual running URL, and
relevant screenshots or interaction states. Assign ownership of startup,
browser sessions, and rendered verification. If only the coordinator has a
required browser capability, return captures to the same worker for refinement.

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

The coordinator owns the project's required integration checks and applicable
runtime/browser proof. Focused checks are useful worker evidence, not substitutes
for required gates. Use the project's formatter and verification commands. Report unrun checks honestly and summarize
the specialist's material contribution in the final result.
