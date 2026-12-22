---
name: pull
description:
  Pull latest `origin/main` into the current branch with a merge workflow and
  resolve conflicts carefully.
---

# Pull

## Steps

1. Confirm the working tree is clean or intentionally committed.
2. Enable rerere, sequentially, not in parallel:
   - `git config rerere.enabled true`
   - `git config rerere.autoupdate true`
3. Confirm the current branch and the `origin` remote exist.
4. Fetch from origin.
5. If the current branch already exists on origin, fast-forward it first:
   - `git pull --ff-only origin $(git branch --show-current)`
6. Merge `origin/main` into the current branch using `merge.conflictstyle=zdiff3`.
7. Resolve conflicts carefully, rerun the relevant checks, and summarize the merge result.

## Conflict guidance

- Do not parallelize the rerere config commands; they both write `.git/config`.
- Inspect conflict intent before editing with `git status` and `git diff --merge`.
- Prefer the smallest resolution that preserves intended behavior on both sides.
- For generated files, resolve source conflicts first and regenerate later if needed.
- Confirm no conflict markers remain with `git diff --check`.
