---
name: push
description:
  Push the current branch to origin and create or update the matching project pull
  request; use when asked to push, publish, or open a PR.
---

# Push

## Goals

- Push the current branch safely.
- Ensure a PR exists for the branch.
- Validate the project before push.
- Keep branch history clean when remote has moved.
- Write a PR body from the best available review context. Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

## Inputs

- Optional env override: `SYMPHONY_PR_BASE`
  - If set, create the PR against that base branch instead of the repo default.
  - Leave it unset for normal project work.

## Steps

1. Identify the current branch.
2. Run project validation as the publish-time enforcement check:
   - the project's full static checks (for example, `pnpm check-all`)
   - the project's runtime tests (for example, `pnpm test`)
3. Push the branch to `origin`.
4. If the push is rejected because the branch is stale, use the `pull` skill, rerun validation, then push again.
5. Use `--force-with-lease` only when history was intentionally rewritten.
6. If no PR exists, create one.
7. If `SYMPHONY_PR_BASE` is set, use it as the PR base branch.
8. Write or update a concise, reviewer-readable PR body using the current workpad as the source of truth when it exists.
9. If no workpad exists, derive the PR body from the current diff, commit, linked issue, ExecPlan, or working note instead of failing.
10. If a PR already exists, update its title/body if needed so it matches the current workpad.
11. Ensure the PR has a clear, reviewer-readable title and body that match the actual code change and fence the slice tightly for reviewers and bots.
12. Reply with the PR URL.

## Commands

```sh
branch=$(git branch --show-current)
```
Run the project's full static checks before pushing.
Run the project's runtime tests before pushing.
```sh
git push -u origin HEAD

pr_state=$(gh pr view --json state -q .state 2>/dev/null || true)
pr_title=$(git log -1 --pretty=%s)
tmp_pr_body=$(mktemp)

# Write reviewer-facing content to $tmp_pr_body from the best available source:
# the current workpad first; otherwise the linked issue, ExecPlan, working note,
# current diff, and latest commit. Follow ready-for-human-review's PR-body
# guidance when it exists. The body should help a reviewer understand the slice
# quickly: what this PR implements, what is deliberately out of scope, what they
# should focus on, and what proof demonstrates the outcome. Keep the body
# concise and accurate. Do not leave template placeholders in the final PR body.

if [ -z "$pr_state" ]; then
  if [ -n "${SYMPHONY_PR_BASE:-}" ]; then
    gh pr create --head "$branch" --base "$SYMPHONY_PR_BASE" --title "$pr_title" --body-file "$tmp_pr_body"
  else
    gh pr create --head "$branch" --title "$pr_title" --body-file "$tmp_pr_body"
  fi
else
  gh pr edit --title "$pr_title" --body-file "$tmp_pr_body"
fi

gh pr view --json url -q .url
rm -f "$tmp_pr_body"
```

## Notes

Do not rewrite remotes or protocols if push fails for auth or permissions; surface the error. If the current branch is already tied to a closed or merged PR, create a fresh branch before using this skill again. Using `gh pr create --head "$branch"` avoids local upstream-detection failures. Frontmatter `description` is skill-discovery metadata, so keep repo-specific env details like `SYMPHONY_PR_BASE` in the body, not in the discovery sentence.

Use the workpad as the source of truth for the PR body when it exists, and let `ready-for-human-review` define the actual reviewer-facing shape. If there is no workpad, reconstruct the body from the issue, plan, diff, and validation evidence. The PR body should not read like a changelog or a duplicate of CI output. Its job is to bound the slice for reviewers, make out-of-scope work easy to ignore, and point toward the proof that the intended outcome exists.
