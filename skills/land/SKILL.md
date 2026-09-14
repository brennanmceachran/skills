---
name: land
description: Merge an authorized pull request once its required checks and reviews are satisfied, with a precise blocker report when it is not ready.
---

# Land

Use when the user asks to land or merge a PR. A review or readiness assessment
alone does not authorize a merge.

1. Identify the exact repository, PR, base, and current head SHA. Inspect local
   status; do not lose uncommitted work or claim it is part of the remote PR.
2. Read project merge policy, required checks, review decision, unresolved review
   threads, draft status, and mergeability. Require the approvals enforced by the host or documented project policy.
   Do not invent an additional reviewer gate for a personal repository. Do not bypass protection or use
   administrator overrides to turn a blocked PR into a success.
3. If conflicts exist, integrate the base using the project's workflow, verify,
   and republish only within the authorized task scope. Treat that as a new
   head requiring fresh checks and applicable review.
4. Wait for pending checks with bounded polling. If checks fail, required review
   is missing, or the wait remains unresolved, report the concrete blocker.
   A skipped/missing required proof is not a passing proof.
5. Re-read readiness immediately before merging. Use the project's merge method or the host's configured default;
   prefer squash if neither specifies a method and squash is enabled. With GitHub CLI, use
   `gh pr merge <number> --squash --match-head-commit <reviewed-sha>` (or the
   project's selected method) so a new push cannot silently change what lands.
6. If customizing the merge message, use the current PR title and a concise,
   accurate body. Preserve verified attribution and follow project trailer
   policy; never hardcode a person's identity or strip authorship arbitrarily.
7. Verify the remote merged state and report the PR URL and merge commit.

Deleting branches, rewriting history, releasing packages, and production deploys
are separate actions unless already included in the user's request or explicit
project workflow.
