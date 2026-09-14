---
name: ready-for-human-review
description:
  Build the final human review package for a project change before moving an issue
  to owner review; confirm the evidence, upload review artifacts to Linear when
  needed, and make the workpad easy for a human reviewer to trust quickly.
---

# Ready for Owner Review

Use this skill after the branch is pushed and the PR is attached to the Linear
issue, but before moving the issue to the owner-review state (for example, `Owner Review`). Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

Use the available Linear surface for issue comments, evidence uploads, PR
attachments, and state changes. In Codex/Symphony this may be the repo-local
`linear_graphql` tool and project evidence-sync helper scripts; in Claude this may be the
Linear MCP connector. Do not assume arbitrary GraphQL access or project evidence-sync scripts
unless they exist in the current session.

This skill is primarily about packaging the work so a human can review it
efficiently. Git mechanics should already be handled before this starts.

## Goals

- Give a human reviewer proof, not just claims.
- Make the workpad the best single place to understand what changed and why it
  is safe.
- Upload review evidence to Linear when needed.
- Keep the GitHub PR body aligned with the same review package when practical.
- Leave the issue in a state where the owner-review state actually means "ready."
- If the PR is returning after human feedback, make it obvious what feedback was
  addressed so the reviewer can re-approve without detective work.
- This skill is the source of truth for reviewer-facing PR body shape and
  evidence packaging.

## Required checks

Before finishing this skill, confirm all of the following:

- required acceptance criteria are complete
- required validation is complete and green
- branch is pushed
- PR is attached to the Linear issue
- workpad reflects the final post-deslop state
- if the PR is returning from the rework state (for example, `Rework`), addressed human feedback is summarized
  clearly and the relevant review threads have been replied to and resolved when
  possible

## Human review package

Update the workpad so it contains, at minimum:

- a short reviewer-facing summary of what changed
- a short `Addressed feedback` summary when the PR is returning after human
  review comments
- validation evidence, with exact commands when relevant
- a short manual QA path for user-facing behavior
- any known limits, caveats, or confusing edges
- embedded UI evidence or operational evidence when present, when GitHub can
  render it cleanly

Keep it concise. Optimize for fast reviewer trust.

The GitHub PR body should mirror that same review package, but in a narrower reviewer-facing shape. Write it as four sections: `Implements`, `Out of scope in this PR`, `Reviewer guidance`, and `Validation`. `Implements` should name the exact issue and, when relevant, the exact milestone or bounded slice being shipped. `Out of scope in this PR` should make later milestones and adjacent future work easy to ignore, because reviewers and bots tend to overread a greenfield diff unless the stopping line is stated plainly. `Reviewer guidance` should tell humans and bots which seams actually matter for this review instead of letting the diff be interpreted as a vote on the whole future system. `Validation` should describe proof of outcome, not just ceremony. If CI already proves the project's full static checks (for example, `pnpm check-all`) or the project's runtime tests (for example, `pnpm test`), do not waste the section reciting that those commands were run; GitHub will show that independently. Use the section to point at the artifact, behavior, trace, screenshot, video, or meaningful command outcome that demonstrates the slice is done.

## Human re-review standard

If the issue came back through the rework state, the owner-review state should mean:

- the reviewer can open the PR and immediately see what changed since their last
  review
- prior feedback was answered on the actual review threads
- addressed threads were resolved when GitHub allowed it
- the remaining action for the reviewer is to verify the fixes and approve, not
  reconstruct the story from raw diffs

Do not hand the PR back while leaving that story implicit.

## Evidence selection

Choose evidence proportional to the kind of change. Do not collect every
artifact class by default.

Use this decision tree:

1. UI-only change
   - Capture screenshots or a short recording.
   - Prefer a recording when interaction or animation is part of the value.
2. Runtime-only change
   - Capture operational evidence such as traces or logs when that is the best
     proof.
   - Do not force screenshots when there is no meaningful UI change.
3. Full-stack change
   - Capture one UI artifact and one operational artifact.
4. Metrics/performance/capacity change
   - Capture metrics evidence only when the change is actually about metrics,
     performance, throughput, or capacity.

The goal is enough evidence to trust the change, not maximal ceremony.

When choosing what to write into `Validation`, prefer the same evidence hierarchy. The best validation language explains what a reviewer can now see or inspect and why that is the right proof for this slice. For a UI change that might be a recording or screenshot. For a runtime change that might be a trace, artifact file, or concise terminal outcome. For a proof command, the important part is not that the command was invoked; it is what the command now does and why that demonstrates the milestone outcome.

## UI evidence

If the change touches app behavior, capture UI evidence.

Preferred order:

1. a short recording when interaction or multi-step flow matters
2. screenshots when the result is mostly static
3. both when the change is important and easy to demonstrate clearly

If a short recording already shows the changed path and the final state clearly,
do not also capture a duplicate screenshot unless the screenshot adds real
review value.

Guidance:

- Keep recordings short and purposeful.
- Show the actual changed path, not generic browsing.
- Avoid exposing secrets, tokens, or irrelevant personal data.
- If recording is impractical, say so briefly and provide the strongest
  screenshot/manual-QA package instead.

## Operational evidence

For runtime-heavy or full-stack changes, include operational evidence when it
proves the change better than UI alone.

Preferred forms:

- one trace or trace screenshot showing the main path
- one log example when logs are part of the behavior or debugging story
- one short note explaining what the trace or log proves

Metrics are optional unless the change is explicitly about:

- metrics
- performance
- latency
- throughput
- capacity

Do not require local observability artifacts for every ticket.

Use the repo's observability tooling when it is the right way to prove the
change. If the necessary local observability tooling is unavailable, record that
limitation clearly in the workpad and only stop when the ticket genuinely
requires operational proof before human review.

## Use the agent-browser skill

Use the available `agent-browser` skill/tooling for UI evidence collection.

The standard capture loop is:

1. set the default desktop viewport to `1280x800`
2. open the right local URL
3. wait for the page to settle
4. snapshot to locate elements
5. navigate to the changed area
6. capture screenshots and, when useful, a short recording

Use `1280x800` as the standard desktop reviewer viewport. Treat it as the
default MacBook Air-like capture size for project evidence. Only deviate when the
ticket is explicitly about responsive/mobile behavior or a different viewport
is necessary to show the change honestly.

Core command pattern (set `APP_URL` to the running app URL from the local environment's status):

```bash
agent-browser set viewport 1280 800
agent-browser open "$APP_URL"
agent-browser wait --load networkidle
agent-browser snapshot -i
```

If you need a recording, use headed mode:

```bash
agent-browser set viewport 1280 800
agent-browser --headed open "$APP_URL"
agent-browser record start feature-review.webm
# navigate, interact, wait for result
agent-browser record stop
```

After navigation or major DOM changes, re-run `agent-browser snapshot -i`
before further interaction.

## Screenshot standards

Do not take arbitrary screenshots. Capture screenshots that answer a reviewer
question.

For app-touching changes, prefer these screenshot types:

1. End-state screenshot
   - The clearest screenshot of the final changed UI or result state.
   - This is the minimum required screenshot.
2. Context screenshot
   - Include when the end state alone is confusing without surrounding UI.
   - Show enough of the page for the reviewer to orient themselves.
3. Variant screenshot
   - Include when the change affects multiple important states such as empty,
     loading, error, success, or responsive layout.
   - Only capture the variants that matter for the actual change.

When layout/responsive behavior is part of the change:

- capture both desktop and mobile evidence

When the change is mostly visual:

- screenshots are required unless a short recording already covers the final
  state clearly
- a recording is optional but still useful if the transition or interaction is
  part of the value

## Recording standards

When recording is warranted, the video should follow this exact shape:

1. Start from a common, recognizable starting point.
   - Example: app home page, feature landing page, or the list/detail page a
     user would normally begin from.
2. Navigate to the relevant area.
3. Perform the changed interaction.
4. Wait for the result to appear.
5. Leave the finished state visible for a short beat before ending the video.

Practical guidance:

- Prefer roughly 10 to 30 seconds.
- Keep the mouse and actions deliberate.
- Do not rush transitions.
- Do not end the recording the instant the state changes.
- If the result takes time to load, keep the wait in the recording so the
  reviewer sees the real behavior.

The manual QA steps in the workpad should mirror the recorded flow closely.

## Linear upload path

Use the available Linear upload path for screenshots and recordings.

- With Codex/Symphony, use the repo-local `linear_graphql` `fileUpload` flow
  when available.
- With Claude's Linear MCP connector, use the signed attachment upload flow:
  prepare the upload, PUT the raw file bytes to the returned URL, then create
  or reference the uploaded attachment/asset.

Video defaults:

- Prefer direct WebM capture from `agent-browser`.
- Private Linear uploads work for both WebM and MP4. The format was not the
  problem; `makePublic: true` was.
- Upload videos with `makePublic: false`. Linear's public upload path is for
  images only.
- For video uploads, send the returned upload headers and an explicit
  `Content-Type` that matches the file, for example `video/webm` or
  `video/mp4`.

When adding evidence to the workpad:

- embed screenshots directly
- link uploaded videos as `[Walkthrough video](assetUrl)` in Linear surfaces
- keep the workpad simple; use normal markdown evidence references there
- if the project's review-evidence sync helper (for example, `.symphony/scripts/sync-linear-review-evidence.js`) exists, run it to sync
  the current issue's evidence from its workpad file
  to upsert the managed `## Review Evidence` comment with real Linear embeds
- otherwise, update the persistent Linear workpad/review-evidence comment
  directly through the available Linear connector
- if GitHub needs embedded motion evidence, use GitHub's native file-attachment
  path for the PR or PR comment; do not rely on a reused private Linear video
  URL
- private Linear video URLs render as plain links in GitHub, not embedded video
- label each artifact clearly so a reviewer knows what it demonstrates

GitHub should still see the same evidence package. Screenshots can usually be
reused directly from Linear. Video needs a GitHub-native attachment when the PR
itself must show an embedded player.

Preferred evidence labels:

- `Desktop end state`
- `Mobile end state`
- `Walkthrough video`
- `Error state`
- `Empty state`
- `Validation screenshot`

## Suggested workpad sections

Use these sections when they help:

- `### Reviewer Summary`
- `### Review Focus`
- `### Validation`
- `### Manual QA`
- `### Evidence`
- `### Review Sweep`
- `### Known Limits`

## Suggested PR body shape

Use a concise reviewer-facing shape when it helps. Treat this as a strong
default, not a rigid template.

- `## Summary`
- `## Review Focus`
- `## Evidence`
- `## Validation`
- `## Manual QA`
- `## Review Sweep`
- `## Known Limits`

Adjust or omit sections when a simpler body is clearer. Keep the PR body aligned
with the workpad when practical, but do not force awkward structure if the
change is better explained another way.

## Steps

1. Read the current workpad and identify missing reviewer-facing information.
2. Confirm validation is complete and still matches the latest diff.
3. Choose the evidence path for this change: UI-only, runtime-only, full-stack,
   or metrics/performance.
4. If UI evidence is required, confirm `agent-browser` is available. If it is
   missing and the ticket genuinely needs UI evidence, stop and record the
   blocker clearly.
5. If UI evidence is required, set the standard desktop viewport to `1280x800`
   before capture unless the ticket requires a different honest viewport.
6. If UI evidence is required, use `agent-browser` to capture the changed path
   clearly with screenshots or a short recording.
7. If a short recording already shows the changed path and final state clearly,
   do not also add a duplicate screenshot unless it improves reviewer clarity.
8. If operational evidence is required, capture one strong trace, log, or
   metric artifact that proves the runtime behavior. If the required local
   tooling is unavailable, record that limitation clearly.
9. Upload all human-review artifacts to Linear and label them clearly in the
   workpad.
10. If the project's review-evidence sync helper exists, run it to sync
    the current issue's evidence from its workpad file
    so Linear gets one managed embedded `## Review Evidence` comment.
    Otherwise, update the persistent Linear workpad/review-evidence comment
    directly through the available Linear connector.
11. Tighten the workpad into a high-signal human review package.
12. Update the PR body when needed so GitHub reflects the same review package.
    Use `gh pr edit --body-file "$tmp_pr_body"` with a temporary markdown file
    when that is the fastest path.
13. Make sure the PR attachment and branch details are current.
14. Only then treat the issue as ready for the owner-review state.

## Stop rules

- Do not reopen implementation scope here unless you find a real blocker.
- Do not add filler text just to make the workpad longer.
- Do not move to the owner-review state if the evidence is weak and the behavior still
  needs clearer proof.
