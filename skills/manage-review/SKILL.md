---
name: manage-review
description:
  Manage the project PR during the automated-review phase; read GitHub review state and
  automated review comments, address trusted bot feedback, keep the PR body in
  sync with the workpad, and decide when the PR is ready for owner review.
---

# Manage Review

Use this after a PR exists and the issue is in the automated-review state (for example, `In Review`). Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

GitHub is the source of truth for:

- PR review comments
- top-level review state
- mergeability
- CI/check status

Linear remains the source of truth for:

- the persistent Symphony workpad
- screenshots and recordings
- state transitions

## Goals

- Stabilize the PR around the actual ticket goal, not around generic code taste.
- Stabilize the PR before a human owner looks at it.
- Treat review signals as belonging to the current PR head, not the PR in the
  abstract.
- Address clearly correct automated review feedback before owner handoff.
- When the PR is coming back from the rework state (for example, `Rework`), make it human-clean, not just
  bot-clean.
- Keep the PR body aligned with the current workpad so GitHub and Linear tell
  the same story.
- Stop cleanly when the PR still needs time or human judgment.
- If the PR is clean, move it forward instead of lingering in the automated-review state.

## Ticket-Scope Gate

Before acting on review feedback, anchor yourself in the exact issue and the
exact milestone being implemented.

Read, in this order:

- the current Linear issue body
- the exact ExecPlan milestone or working note the issue implements
- the current PR head diff

Then write a short internal summary for yourself that answers three things:

- What is this PR supposed to make true?
- What is this PR explicitly not supposed to do yet?
- What proof is sufficient to stop?

Do not start applying review feedback until you can answer those three
questions clearly.

This repo regularly uses narrow, boundary-shaping tickets. In those cases, a
review suggestion can be sensible in the abstract and still be wrong for the
current PR. The point of review management is not to make the PR satisfy every
smart idea. The point is to make the PR satisfy the ticket cleanly.

If a comment pushes the PR toward:

- a later milestone
- a broader redesign
- preserving an old seam the ticket is replacing
- extra wrappers, fallback paths, or transition scaffolding
- a different proof artifact than the ticket asks for

then treat that comment as out of scope unless the ticket or ExecPlan clearly
changed first.

## Trusted automated reviewers

Treat these reviewers as trusted automated inputs by default:

- `chatgpt-codex-connector[bot]`
- `coderabbitai[bot]`
- `greptile[bot]`

Do not treat every comment as a blocker. Prioritize clearly correct, scoped,
actionable issues.

## Required checks

Read all of the following before deciding the PR is owner-ready:

- the current PR head SHA
- `reviewDecision`
- top-level reviews
- inline review comments
- review threads
- PR-level reactions
- CI/check status
- mergeability

## Review signals

For Codex specifically, watch for these GitHub outcomes:

- `👀` reaction from `chatgpt-codex-connector[bot]`
  Treat this as "review in progress." Wait and check again.
- `+1` reaction from `chatgpt-codex-connector[bot]`
  Treat this as "no changes needed" when there are no actionable Codex review
  comments or review objects.
- top-level review from `chatgpt-codex-connector[bot]`
  Treat this as a real review event. Read it.
- inline review comments from `chatgpt-codex-connector[bot]`
  Treat these as the actionable review details.

Codex may show up through reactions, review objects, or inline review comments.
Do not rely on only one surface.

Only trust review signals that match the current review cycle:

- top-level reviews should match the current PR head SHA when possible
- inline review comments should match the current PR head SHA when possible
- PR-level reactions should be treated as current only when they were created
  after the current review cycle started and before the next push
- old reactions, old comments, and old reviews from a previous head are not a
  clean pass on the current diff

## Review Filtering Rules

Use this filter for every human or automated review comment:

1. Is the comment correct on the current PR head?
2. Is it correct for the current ticket and current milestone?
3. Is it asking for the intended boundary shape, or for a different seam?
4. Is it blocking the stated proof or stopping point for this slice?

Only treat a comment as actionable when the answer to all of those is yes.

Treat comments in these buckets differently:

- `Blocking now`
  The comment is correct, in scope, and necessary for the ticket to be honestly
  complete. Fix it or reply with a precise disagreement.
- `Correct but later`
  The comment is reasonable, but it belongs to a later milestone or broader
  follow-up. Reply briefly that it is out of scope for this PR and do not bend
  the current code to satisfy it.
- `Wrong seam`
  The comment is pushing the PR back toward a seam, contract, or proof surface
  the ticket is explicitly replacing. Reply briefly and reject it.
- `Weak or speculative`
  The comment is not strong enough to justify code churn. Record the reasoning
  and move on.

When the PR is intentionally narrow, it is better to leave a clearly scoped
comment unresolved with a short explanation than to over-complete the ticket
and muddy the design.

## Review sweep loop

Use this loop:

1. Start a review cycle for the current PR head.
   - Read the current Linear issue and exact milestone before looking at bot
     feedback.
   - Read the current PR head SHA.
   - Summarize the ticket goal, non-goals, and stopping point in the workpad.
   - Record that head SHA and the review-cycle start time in the workpad.
   - Track Codex status in the workpad as one of:
     - `waiting`
     - `nudged`
     - `approved`
     - `commented`
     - `unavailable`
2. Read the current PR state and collect:
   - checks
   - mergeability
   - human review threads and any prior `CHANGES_REQUESTED` reviews
   - trusted automated reviews
   - trusted automated inline comments
   - trusted automated PR reactions
   - filter those signals to the current review cycle before trusting them
3. If mergeability is blocked by conflicts:
   - resolve the conflicts in the automated-review state
   - rerun the affected validation
   - `commit`
   - `push`
   - refresh the PR body so it stays aligned with the updated workpad
   - restart the review sweep
4. Wait for the first review/check wave with a bounded polling loop.
   - Check once immediately.
   - If checks are still running, or Codex has `👀`, sleep five minutes and
     check again.
   - Repeat that at most 3 times before taking the next fallback step.
5. If Codex leaves no signal at all for the current review cycle after those
   waits, and you still want or expect another Codex review on the current PR
   head:
   - add one PR comment: `@codex review`
   - note that nudge in the workpad with the current PR head SHA
   - do not post the same nudge again for the same PR head SHA
   - run the same bounded polling loop again
6. If Codex still leaves no signal after the explicit `@codex review` nudge:
   - record that automated review appears unavailable
   - if CI is green and mergeability is clean, continue to owner handoff instead
     of waiting forever
7. If Codex or another trusted automated reviewer leaves actionable feedback for
   the current PR head:
   - filter every comment through the ticket-scope gate first
   - fix clearly correct, in-scope findings
   - if a suggestion is correct but belongs to a later milestone, record that
     in the workpad and leave a short reply on the actual review thread saying
     it is out of scope for this PR
   - if a suggestion is pushing the wrong seam, record that in the workpad and
     leave a short reply on the actual review thread explaining the ticket's
     intended boundary
   - if a suggestion is weak, speculative, or wrong, record the reason in the
     workpad and leave a short reply on the actual review thread
   - if a suggestion was fixed, leave a short reply on the actual review thread
     when that will help a human understand what changed
   - do not hide the resolution only in the workpad or in a generic top-level
     PR comment
   - rerun the affected validation
   - `commit`
   - `push`
   - refresh the PR body so it stays aligned with the updated workpad
   - restart the review sweep
8. If the PR is returning from the rework state, or there are prior human review
   threads or a human `CHANGES_REQUESTED` review:
   - treat those as blocking owner-handoff inputs
   - re-anchor each thread against the current ticket before changing code
   - address each clearly actionable thread in code or reply briefly with a
     specific reason when you disagree
   - reply on the actual review thread with what changed
   - resolve each addressed thread if GitHub allows it
   - do not assume a prior human `CHANGES_REQUESTED` review will disappear on a
     new push
   - make the handoff explicit: the owner should be able to open the PR, skim
     the addressed threads, and re-approve without detective work
9. Do not loop forever.
   - Keep the review sweep to one or two publish cycles per run.
   - If the PR still needs judgment after that, stop with a precise summary.

## Scope Replies

When a review comment is out of scope, reply briefly on the actual thread. The
reply should make the ticket boundary easier for the next human to trust.

Good pattern:

- acknowledge the concern
- name the ticket or milestone
- state the stopping point
- say whether the concern belongs to later work

Example:

```text
This is a reasonable concern in the abstract, but this PR is only implementing
Milestone 1 of the current ExecPlan. The stopping point for this slice is
exposing the direct app-owned `caller.agent.stream({ text, actor })` seam
without preserving the old wrapper path. Broader actor-policy changes belong to
later rollout work, so I am not expanding this PR in that direction.
```

Do not be defensive. Do not lecture the reviewer. Just make the scope
decision legible.

## PR body sync

Keep the PR body aligned with the current workpad and the current review state.
Follow `ready-for-human-review` for the reviewer-facing body shape and evidence
standards. Prefer embedded evidence when GitHub renders it cleanly, and reuse
Linear-hosted assets when possible.

## Commands

Use the bundled helper scripts for repeated GitHub API mechanics. They are
JSON-first on purpose. Read the full output, then narrow it with `jq` when you
want a smaller view. Do not hide fields inside the scripts just because one PR
does not need them.

Default Symphony workspace assumptions:

- In a Symphony workspace, the current branch is the PR branch.
- In a Symphony workspace, the workspace directory name is usually the Linear
  issue identifier, for example `PROJECT-57`.
- The helper scripts lean on those defaults first so the agent does not have to
  rediscover the current issue/PR pair every time.
- Outside Symphony, or when those defaults do not hold, pass explicit PR
  numbers and issue identifiers instead of forcing the scripts to guess.

Helper scripts:

Requires Bash, Git, `gh`, and `jq`, with GitHub authentication for the target
repository. Reviews/comments are filtered by head SHA; issue reactions have no
head SHA and are filtered by cycle time. REST results and review-thread pages
are paginated. Thread comments expose `pageInfo`: if `hasNextPage` is true,
fetch the remaining comments by thread ID before deciding the thread is resolved
or fully understood. The raw PR review-comments list also includes all pages.

- `scripts/pr-review-snapshot.sh [pr_number]`
  Returns the basic PR state as one JSON object: repo, PR number, title, URL,
  head ref name, head SHA, review decision, mergeability, draft state, and
  `statusCheckRollup`. In a Symphony workspace it also includes
  `issueIdentifier` when the workspace name looks like a Linear issue key.
- `scripts/pr-review-signals.sh [pr_number]`
  Returns one JSON object with raw `reviews`, `reviewComments`, `reactions`,
  and `reviewThreads`. In a Symphony workspace it also includes
  `issueIdentifier` when available.
- `scripts/pr-current-cycle-signals.sh <since> [pr_number] [head_sha] [reviewer_login]`
  Returns the raw signals plus a `currentCycle` object filtered to one
  reviewer, one PR head, and one review-cycle start time.

Identify the current PR and review state (set `MANAGE_REVIEW_SKILL_DIR` to this installed skill's directory, for example `.agents/skills/manage-review` or `.codex/skills/manage-review`):

```sh
review_cycle_started_at=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
snapshot="$(
  "${MANAGE_REVIEW_SKILL_DIR:?Set this to the installed manage-review skill directory}/scripts/pr-review-snapshot.sh"
)"
issue_identifier="$(printf '%s\n' "$snapshot" | jq -r '.issueIdentifier // empty')"
pr_number="$(printf '%s\n' "$snapshot" | jq -r '.number')"
pr_head="$(printf '%s\n' "$snapshot" | jq -r '.headRefOid')"

printf '%s\n' "$snapshot"
"${MANAGE_REVIEW_SKILL_DIR:?Set this to the installed manage-review skill directory}/scripts/pr-review-signals.sh" "$pr_number"
```

Read the issue and plan before triaging comments:

```sh
if [ -z "$issue_identifier" ]; then
  issue_identifier="<linear issue identifier>"
fi

gh pr view "$pr_number" --json body
# In Symphony, prefer the issue identifier already in the current prompt or the
# one surfaced by pr-review-snapshot.sh. Query Linear directly with
# linear_graphql issue(id: $issue_identifier), then read the linked ExecPlan
# milestone and the current Linear issue body before deciding whether a comment
# is in scope.
```

Example filters for the current review cycle:

```sh
"${MANAGE_REVIEW_SKILL_DIR:?Set this to the installed manage-review skill directory}/scripts/pr-current-cycle-signals.sh" \
  "$review_cycle_started_at" \
  "$pr_number" \
  "$pr_head" \
  "chatgpt-codex-connector[bot]"

# Narrow the current-cycle view further with jq when needed.
"${MANAGE_REVIEW_SKILL_DIR:?Set this to the installed manage-review skill directory}/scripts/pr-current-cycle-signals.sh" \
  "$review_cycle_started_at" \
  "$pr_number" \
  "$pr_head" \
  "chatgpt-codex-connector[bot]" \
  | jq '.currentCycle.reviewComments[] | {path, body, commit_id, created_at}'
```

Bounded wait for the initial review/check wave:

```sh
sleep 300
```

Optional short PR comment when needed:

```sh
gh pr comment "$pr_number" --body "<concise note about why a trusted automated suggestion was intentionally not applied>"
```

Reply on the actual review thread when a trusted automated comment needs a short
response:

```sh
gh api "repos/$(gh repo view --json nameWithOwner -q .nameWithOwner)/pulls/$pr_number/comments" \
  -f body="<concise resolution note>" \
  -F in_reply_to="<review_comment_id>"
```

Resolve an addressed review thread when GitHub allows it:

```sh
gh api graphql -f query='mutation($threadId:ID!) {
  resolveReviewThread(input:{threadId:$threadId}) {
    thread { id isResolved }
  }
}' -F threadId="<review_thread_node_id>"
```

Codex nudge when the bot appears idle:

```sh
gh pr comment "$pr_number" --body "@codex review"
```

When you need to update the PR body, use `gh pr edit --body-file "$tmp_pr_body"`
with a temporary markdown file when that is the fastest path.

## Stop conditions

Stop while leaving the issue in the automated-review state when:

- CI is still pending after the bounded polling loop
- trusted automated review is still arriving and Codex has `👀`
- the PR needs another review cycle after republish

Only move toward the owner-review state (for example, `Owner Review`) when:

- no clearly actionable trusted-bot findings for the current PR head remain
  unresolved
- no clearly actionable human review threads remain unresolved without a reply,
  or any unresolved leftovers are explicitly called out as the reason the owner
  still needs to look closely
- CI is green
- mergeability is clean
- the PR body and workpad are aligned
- the workpad and PR body make prior human feedback easy to skim, including a
  short addressed-feedback summary when applicable

The narrow exception path is:

- Codex is unavailable after the bounded wait plus one `@codex review` nudge,
  and CI is green and mergeability is clean
- or the only remaining non-green state is clearly external, flaky, or
  unrelated to the current diff, and that exact blocker is documented in the
  workpad and PR body

If there were no actionable trusted-bot findings for the current head and the
PR is otherwise clean, do not linger in the automated-review state; move on to the owner
handoff flow.

Do not treat the owner-review state as "please rediscover what changed." Treat it as
"the owner can open the PR, verify the addressed feedback quickly, and decide."

If the PR satisfies the ticket cleanly but not every abstract idea raised in
review, that is acceptable. This repo values final-shape slices over review
cycles that drag one milestone into the next.
