---
name: push
description: Publish the current Git branch and create or update its pull request with an accurate description and validation evidence. Use when asked to push, publish a branch, or open a PR.
---

# Push

Read the requested publishing scope and project contribution guidance. Resolve
the current branch, destination remote, and PR base from explicit user choices,
project configuration, an existing PR, or the remote default. Honor a
project-documented base override; do not invent an environment variable or
assume every repository uses `main`.

Run the project's required publish-time checks and inspect the diff to be
published. Report failures truthfully; use a draft PR for incomplete work when
that matches the request and project policy. Do not call an unverified change
merge-ready.

Push to the resolved remote. If rejected because it moved, inspect the remote
changes, integrate using project policy, and rerun affected checks. Do not change
authentication, remote URLs, or protocols to sidestep a failure. Use
`--force-with-lease` only for an explicitly authorized history rewrite.

Create or update the matching open PR when the task calls for a PR. A request to
push alone does not require opening a PR unless project workflow says so. Do not
edit a merged/closed PR to represent new work; identify a fresh branch/PR when
needed. Use an explicit head and base with `gh pr create` to avoid ambiguous
upstream detection.

Write the description from the final diff and strongest current context: issue,
plan, workpad, or user request. Lead with the concrete problem and resulting
behavior; include material scope boundaries and verification evidence. Keep it
useful to a reviewer who has not seen the conversation. Do not paste the session
history or a CI transcript. Use the project's PR template when present.

Write multiline bodies to a temporary file and pass `--body-file` to
`gh pr create` or `gh pr edit`. Preserve intentional co-author attribution and
existing unrelated PR metadata. Re-read the remote PR after mutation and report
its URL and any remaining checks or review requirements. Publishing a PR does
not authorize merging it.
