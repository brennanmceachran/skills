---
name: land
description:
  Land the current PR once checks are green. Stop safely when checks are red or
  review state is not ready.
---

# Land

## Goals

- Merge the current PR only when it is clean and green.
- Prefer squash merge.
- Stop safely when checks are red or review state is not ready.

## Steps

1. Confirm the working tree is clean.
2. Locate the PR for the current branch.
3. Check mergeability and review decision.
4. If the PR conflicts with its base branch, use the `pull` skill first, then republish with the `push` skill.
5. If the PR review decision is not `APPROVED`, stop with a precise blocker summary.
6. Wait for checks to complete.
7. If checks fail, inspect them and stop with a precise blocker summary.
8. If checks are green, squash-merge the PR using the PR title and a sanitized body that preserves Brennan co-author attribution and removes Codex co-author attribution.

## Commands

```sh
branch=$(git branch --show-current)
pr_number=$(gh pr view --json number -q .number)
mergeable=$(gh pr view --json mergeable -q .mergeable)
review_decision=$(gh pr view --json reviewDecision -q .reviewDecision)

if [ "$mergeable" = "CONFLICTING" ]; then
  echo "PR has conflicts; use the pull skill first." >&2
  exit 1
fi

if [ "$review_decision" != "APPROVED" ]; then
  gh pr view --json reviewDecision,reviews,latestReviews,url
  echo "PR review decision is not APPROVED: $review_decision" >&2
  exit 1
fi

if ! gh pr checks --watch; then
  gh pr checks
  exit 1
fi

pr_title=$(gh pr view --json title -q .title)
pr_author_login=$(gh pr view --json author -q .author.login)
tmp_merge_body=$(mktemp)
trap 'rm -f "$tmp_merge_body"' EXIT

gh pr view --json body -q .body |
  awk 'tolower($0) != "co-authored-by: codex <codex@openai.com>" { print }' >"$tmp_merge_body"

case "$pr_author_login" in
  brennanmceachran)
    ;;
  *)
    co_author_name="${GIT_CO_AUTHOR_NAME:-Brennan McEachran}"
    co_author_email="${GIT_CO_AUTHOR_EMAIL:-brennanmceachran@gmail.com}"
    if ! grep -Eq '^Co-authored-by: Brennan McEachran <(brennanmceachran@gmail\.com|brennanmceachran@users\.noreply\.github\.com|b@mceachran\.group)>$' "$tmp_merge_body"; then
      printf '\nCo-authored-by: %s <%s>\n' "$co_author_name" "$co_author_email" >>"$tmp_merge_body"
    fi
    ;;
esac

gh pr merge --squash --subject "$pr_title" --body-file "$tmp_merge_body"
```

## Notes

- `APPROVED` is the required review gate for unattended merges in this repo.
- Do not merge while checks are failing.
- Do not enable auto-merge for unattended project runs.
- Do not allow `Co-authored-by: Codex <codex@openai.com>` into squash commits.
- When the PR author is not `brennanmceachran`, preserve Brennan contribution credit with a `Co-authored-by:` trailer.
