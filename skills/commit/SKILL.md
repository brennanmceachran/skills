---
name: commit
description:
  Prepare one clean Conventional Commit for the project from the intended staged
  changes; use when asked to commit, write a commit message, or finalize work.
---

# Commit

## Goals

- Commit only the intended files.
- Write a conventional, human-readable message.
- Include both summary and rationale in the body.
- Match the staged diff, not a vague memory of the session.
- Commit the post-deslop state, not a pre-cleanup draft.

## Commit format rules

- Use Conventional Commits: `<type>(<optional-scope>): <subject>`.
- Prefer these standard types:
  - `feat`
  - `fix`
  - `docs`
  - `refactor`
  - `test`
  - `chore`
  - `build`
  - `ci`
  - `perf`
- Use a scope only when it adds real signal, for example `feat(web): ...` or `fix(auth): ...`.
- Write the subject in imperative mood, no trailing period, ideally 72 characters or fewer.
- For non-trivial changes, include:
  - `Summary:`
  - `Rationale:`
  - `Tests:`
- Do not use `git commit --no-verify` unless absolutely necessary. The project relies
  on commit-time checks, and Symphony workspaces may also install a local
  `commit-msg` hook for automatic trailer handling.

## Efficient inspection set

Use the smallest set of git commands that still tells the truth:

- `git status --short --branch`
- `git diff --stat`
- `git diff --staged --stat`
- `git diff --staged`

## Steps

1. Read the session context so the commit message matches the actual task.
2. Confirm the deslop pass already ran for this diff. If it did not, stop and run it first.
3. Inspect the working tree and staged diff with the minimal inspection set above.
4. Stage only the intended files.
5. Sanity-check that no generated junk, logs, secrets, unrelated files, or reverted deslop fixes are staged.
6. Choose the Conventional Commit type and optional scope that best match the actual diff.
7. Write the commit message in a literal multi-line temp file and commit with `git commit -F <file>`, not multiple `-m` flags.
8. Recheck that the message still matches the staged diff before creating the commit.

## Output

- One commit that accurately reflects the staged diff and the validation run.

## Template

```text
<type>(<scope>): <short summary>

Summary:
- <what changed>

Rationale:
- <why this change exists>

Tests:
- <command or "not run (reason)">
```
