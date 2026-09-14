# CLI runbook

Run from the present working directory. The child inherits the checkout and its
uncommitted files; do not add `cd`, `-C`, or `--worktree`. `RUN` holds artifacts,
not another checkout. Preserve its resolved path across shell tool calls. Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

## Environment preflight

- Record cwd, HEAD, dirty files, and file ownership. Use the existing worktree.
- Reuse the task's existing artifact directory when one is available. Otherwise
  create a unique run directory once under the parent's permitted temporary root.
  Default additional access is this directory plus task output/evidence directories
  supplied by the parent, such as this task's Codex visualization directory.
  Pass their actual absolute paths with `--add-dir` on launch and resume.
- Put new scratch files, prompts, logs, and captures under `RUN`. Existing evidence
  can stay in another task directory: add it explicitly. Prefer this convention
  over access to all of `/tmp`, home, or all Codex sessions. Directory grants are
  access, not task scope or OS permissions. Do not hardcode machine-specific paths.
- Preserve normal trusted repo/user configuration and integrations. Do not add
  `--bare`, `--safe-mode`, or `--strict-mcp-config` by default. Check init for actual
  tools and MCP status; mentioning a parent connector does not install it in Claude.
- Assign startup, expensive checks, and cleanup to one owner. For project runtime or
  database checks, check local development status (for example, `pnpm local:status`); start the project's dependencies (for example, `pnpm local up`)
  or start the complete local development environment for the app (for example, `pnpm dev`). Share resolved URLs, readiness, and browser session
  ownership. Docs/Storybook use their owning area's documented commands.
  Keep long-lived dev servers under the coordinator's tracked process ownership;
  workers use their URLs and can own finite preparation, builds, and checks.
- Check required renderer/browser commands and evidence access before substantial
  UI work. The delegate should render, inspect, and refine its output. Give it a
  separate browser session against the existing server if a session cannot be shared.
- Parent sandbox approval, Claude auto approval, and service readiness are separate.
  Obtain required parent access through the harness for the scoped command.
  Do not change credentials, global permissions, or cache ownership to fix a
  handoff. Diagnose shared-cache access failures before rerunning denied commands.

Reuse an existing task directory as `RUN`; this fallback creates one only when
needed. Keep the same value for follow-ups and related reviews.

```bash
RUN=$(mktemp -d "${TMPDIR:-/tmp}/claude-delegate.XXXXXX")
```

Write `prompt.md` with the [handoff template](handoff.md), a file-writing tool,
or a quoted heredoc. Re-read it before dispatch. Keep task text out of executable
shell syntax. Include related untracked files explicitly: `git diff HEAD` captures
tracked staged and unstaged changes only.

## Claude launch: auto mode, normal tools

Use this for Fable consultation/review and Opus implementation. Change the model
and assignment, not default tool availability. For review, specify no product-source
edits while permitting scratch artifacts and relevant verification. Use an actual
read-only tool restriction only when the assignment requires an enforced boundary;
prompt scope alone is not enforcement.

```bash
MODEL=fable
set -o pipefail
command claude --print --model "$MODEL" --effort high \
  --permission-mode auto --permission-prompts none \
  --add-dir "$RUN" \
  --verbose --output-format stream-json \
  < "$RUN/prompt.md" 2> "$RUN/stderr.log" \
  | tee "$RUN/events.jsonl" \
  | jq --unbuffered -r '
      if .type == "system" and .subtype == "init" then
        "session=\(.session_id) model=\(.model) cwd=\(.cwd) mode=\(.permissionMode)",
        (.mcp_server_errors[]? | "mcp_error=\(.name): \(.message)"),
        (.plugin_errors[]? | "plugin_error=\(.plugin): \(.message)")
      elif .type == "system" and .subtype == "permission_denied" then
        "permission_denied tool=\(.tool_name): \(.message)"
      elif .type == "assistant" then
        .message.content[]? |
        if .type == "tool_use" then "tool=\(.name)"
        elif .type == "text" then .text else empty end
      elif .type == "result" then
        "result=\(.subtype) error=\(.is_error) duration_ms=\(.duration_ms)",
        (.result // ""), (.errors[]? // empty)
      else empty end'
```

Set `MODEL=opus` for Opus, or use the exact version the user selected. Preserve
this selection across shell calls and resume. Do not add
`--tools` or `--allowedTools` by default. Normal tools let the delegate inspect
diffs, run checks, render artifacts, and use its configured browser tools.
Allow rules can bypass classifier review; they are not needed to enable auto
mode. The brief defines the outcome and real restrictions, not every command
the worker might discover it needs.

Auto mode uses Claude's classifier for actions that need its review. Explicit
deny/ask rules, protected paths, and outer sandbox restrictions still apply.
`--permission-prompts none` leaves auto evaluation active but denies requests that
need a human permission host; it also removes `AskUserQuestion`. Use the coordinator
relay below for questions. Do not substitute permission bypass.

Inspect init: verify cwd, model, `permissionMode: "auto"`, tools, and required
integrations. Auto mode can fall back to Manual when unavailable. Treat that as a
launch mismatch to resolve, not a successful auto test. Check `claude --help` if
installed flags differ.

## Supervise and collect

Launch as one tracked command: Codex `exec_command` with a short initial yield,
or Claude Bash with `run_in_background: true`. Keep the harness process ID. Do
not append `&` or start an untracked `tail -f`. The Claude session ID in init is
for resume; the harness process ID is for waiting or interrupting.

`--verbose` is required for print-mode stream JSON. `tee` preserves evidence;
`jq --unbuffered` exposes progress and worker questions without token-level noise
or private thinking. `pipefail` preserves pipeline errors. Apply the same filter
to saved events when needed; do not dump whole logs to inspect status.

Do independent work while the worker runs. Prefer the harness's completion
notification when available. If the harness requires polling, use bounded tracked
waits rather than repeated short log reads; roughly 30 seconds works in Codex.
Keep user updates consistent with the coordinating harness. Quiet output alone
does not establish a hang. Inspect complete events,
stderr, and process state before interrupting. Do not invent timeouts from prior
run durations or prolong a run with an explicit actionable blocker.

Require a zero shell exit and a successful final result:

```bash
jq -s -e '
  [.[] | select(.type == "result")] | last |
  . != null and .subtype == "success" and .is_error == false
' "$RUN/events.jsonl"
jq -r 'select(.type == "result") | .result // empty' \
  "$RUN/events.jsonl" > "$RUN/result.md"
jq -c 'select(.type == "result") | .permission_denials // []' \
  "$RUN/events.jsonl"
if rg -n 'NEEDS_INPUT' "$RUN/result.md"; then
  printf '%s\n' 'Resolve the worker question before marking the assignment complete.'
fi
```

Read the result and actual diff. Success is turn completion, not proof the
assignment is complete: `NEEDS_INPUT`, unresolved denials, missing evidence, or
required checks still need action. Inspect every denial and record whether it
blocked required work, was recovered on resume, or affected only a convenience
whose check the coordinator performed. Do not erase denial history or restart
completed work solely because an incidental command was denied.

## Questions and same-session resume

For this file-input command, the worker returns `NEEDS_INPUT` with the concrete
question, why it matters, and completed work, then ends its turn. The tracked wait
returns control to the coordinator. Answer from existing intent and evidence when
possible; otherwise ask the user through the coordinator's user-input tool or
conversation. Continue independent work while waiting, not dependent work.
Record the answer's source and resume the explicit session with the delta.

```bash
SESSION=$(jq -r 'select(.type == "system" and .subtype == "init") | .session_id' \
  "$RUN/events.jsonl")
command claude --print --resume "$SESSION" --model "$MODEL" --effort high \
  --permission-mode auto --permission-prompts none \
  --add-dir "$RUN" \
  --verbose --output-format stream-json \
  < "$RUN/followup.md" > "$RUN/followup-events.jsonl" \
  2> "$RUN/followup-stderr.log"
```

Repeat the selected model, all task directories, and intentional integration
settings. Reinspect init and apply the same result checks. Use new log names each
round. Never select `--continue` by recency with concurrent workers. State authority
changes in the follow-up itself.

This is a turn-based relay, not an installed background wakeup service. Claude's
Agent SDK supports permission/user-input callbacks, and streaming input exists,
but a prompt file redirected into stdin is closed input. Do not type into it and
assume delivery. A live bridge requires a host implementing those protocols and
access to the intended Codex task; neither a session ID nor auto mode supplies it.

## Verification and cleanup

The implementer owns meaningful local verification, including visual inspection
when relevant. The reviewer judges requirements and evidence and may run assigned
checks. The coordinator owns integration gates and resolves failures after review.
Assign expensive commands once and reuse valid evidence for unchanged inputs.

For visual baselines, compare using the canonical environment before updating.
Update only changes justified by the assignment. Separate unrelated baseline drift
from the feature; a bulk update is not a passing comparison. Keep root gates
the project's full static checks (for example, `pnpm check-all`), the project's runtime tests (for example, `pnpm test`), and the project's mutation tests (for example, `pnpm test:mutation`) as the mergeability bar.
Use the project's formatter (for example, oxfmt). Stop only services/browser sessions this assignment started; keep
database volumes and other worktrees' resources.

## Codex implementation from Claude Code

Use the configured model/provider unless the user selected one. Prepare `RUN`
and a complete brief as above. Keep Codex's OS sandbox; Claude auto mode is not
a substitute for it. Launch as a tracked background Bash command:

```bash
command codex exec --sandbox workspace-write -c 'approval_policy="never"' \
  --add-dir "$RUN" \
  --json -o "$RUN/result.md" - \
  < "$RUN/prompt.md" > "$RUN/events.jsonl" 2> "$RUN/stderr.log"
```

`never` returns denied actions to the coordinator; it does not broaden permissions.
Check the actual parent boundary and artifact access. Use `--sandbox read-only`
only when that enforced boundary is required.
Codex's `--add-dir` grants additional writes, unlike Claude's general working-directory
access flag. Add other task output directories only when the worker needs to write
there. Resume has no `--add-dir` flag: verify the restored session retains needed
write roots before relying on them; if not, resolve the sandbox configuration
through the coordinating harness rather than disabling it.

```bash
jq -c 'if .type == "item.completed" then
  {type, item_type: .item.type, status: .item.status}
  elif .type == "thread.started" or .type == "turn.completed" or
    .type == "turn.failed" or .type == "error" then .
  else empty end' "$RUN/events.jsonl"
```

Require zero exit, `turn.completed`, no unresolved error/turn.failed events, and a
substantive result. Read the diff and relay questions as above. Resume by explicit
ID, repeating permission config because resume lacks fresh-launch `--sandbox`:

```bash
SESSION=$(jq -r 'select(.type == "thread.started") | .thread_id' "$RUN/events.jsonl")
command codex exec resume "$SESSION" \
  -c 'sandbox_mode="workspace-write"' -c 'approval_policy="never"' \
  --json -o "$RUN/followup-result.md" - \
  < "$RUN/followup.md" > "$RUN/followup-events.jsonl" \
  2> "$RUN/followup-stderr.log"
```

Preserve an original read-only boundary and explicit model selection.
Claude CLI 2.1.270 live checks confirmed auto mode with normal tools for Opus 5
and Fable, local shell inspection, temporary artifact rendering and visual reading,
and a question answered through the same Opus session on resume. These checks do
not establish that every configured connector or browser integration is available.
Codex examples were checked against CLI 0.144.1 help; end-to-end Claude-to-Codex
execution has not been validated in this skill's live trials.

References: [Claude permission modes](https://code.claude.com/docs/en/permission-modes),
[noninteractive runs](https://code.claude.com/docs/en/headless),
[Agent SDK user input](https://platform.claude.com/docs/en/agent-sdk/user-input).
