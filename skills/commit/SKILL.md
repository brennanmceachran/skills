---
name: commit
description: Prepare a focused Git commit from the intended changes with an accurate message and validation record. Use when asked to commit or write a commit message.
---

# Commit

Read the user's requested scope and the project's contribution guidance. Follow
its commit convention; otherwise use Conventional Commits:
`<type>(<optional-scope>): <imperative subject>`. Keep the subject concise, omit
a trailing period, and use a scope only when it adds meaning.

Inspect `git status --short --branch`, `git diff --stat`,
`git diff --staged --stat`, and the actual staged diff. Distinguish existing
user changes from the assignment. Stage explicit intended paths or hunks; do
not sweep unrelated changes into the commit or unstage user work silently.

Complete the project's required commit-time checks and proportionate verification.
Reserve broader publish/merge gates for when local policy requires them. If a cleanup
skill such as `deslop` is required by local guidance, run it before staging the
final artifact. A simple commit does not itself require a new review campaign.
Do not bypass hooks to make a failing commit appear successful.

Check for secrets, logs, generated debris, and accidental scope changes. Base
the message on the staged diff, including the reason for non-obvious changes and
what was actually tested. For a multiline message, write literal text to a
temporary file and use `git commit -F <file>`; avoid shell interpolation of prose.
Preserve the project's attribution policy. Never invent co-authors or amend a
commit without user authorization.

If asked only for a message, return the message without creating a commit.
Otherwise commit, inspect the resulting commit and remaining status, and report
the commit identifier plus any uncommitted work or verification limits.
