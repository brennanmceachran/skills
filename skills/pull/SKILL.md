---
name: pull
description: Update the current Git branch from its remote and integrate the intended base branch using a merge workflow, resolving conflicts with verification.
---

# Pull

1. Inspect the current branch, working tree, tracking remote, and project Git
   policy. Determine the intended base from the user's request, open PR, or
   remote default branch. Do not assume `origin/main` or change remotes.
2. Preserve existing work. If uncommitted edits would be overwritten, stop the
   dependent merge and explain the specific conflict; do not auto-stash or
   commit unrelated changes. Do not start a second merge/rebase during one
   already in progress.
3. Fetch the identified remote. If the current branch has a remote counterpart,
   fast-forward to it when possible. If histories diverged, inspect both sides
   and merge when consistent with the requested merge workflow; never reset or
   force-push to discard one side.
4. Merge the resolved base ref with `git -c merge.conflictstyle=zdiff3 merge
<base-ref>`. Follow an explicit project rebase policy instead when required.
5. Resolve each conflict from the intent on both sides. Read adjacent code and
   tests, not just conflict markers. Resolve generated files at their source
   and regenerate with the project's tooling. Inspect any automatically reused
   `rerere` resolutions rather than assuming they are correct.
6. Run `git diff --check`, inspect status for unresolved entries, and run the
   project's affected verification. Finish the merge only after checking the
   result. If a resolution requires an unavailable product decision, leave a
   precise account of the unresolved paths and choices.

Report the integrated refs, material resolutions, and verification. Pulling does
not itself authorize publishing the result or changing Git configuration.
