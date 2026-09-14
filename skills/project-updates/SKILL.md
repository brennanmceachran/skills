---
name: project-updates
description: |
  Draft and post concise, evidence-backed Linear project updates. Use when
  asked to write, improve, or publish a project or initiative update in
  Linear, especially when you need to gather status from GitHub, repo files,
  recent workpads, and supporting screenshots/videos, then post it with the
  available Linear connector or GraphQL tool.
---

# Project Updates

Use this skill when the task is to draft or publish a Linear project update,
not when you are only commenting on a single issue. Use the available Linear
surface for reads and writes. In Codex/Symphony this may be the repo-local
`linear_graphql` tool; in Claude this may be the Linear MCP connector. Read
[`references/linear-api.md`](./references/linear-api.md) before the first
mutation when you are using GraphQL, or when you need the observed Markdown and
upload behavior. Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

## What Good Looks Like

- Short and high-signal. Summarize progress toward the project goal, not a raw
  activity log.
- Honest about health. Choose `onTrack`, `atRisk`, or `offTrack` from the real
  state of the work.
- Proof-backed. Use the strongest repo, GitHub, or runtime evidence you can
  find.
- Pleasant to read. Clear, concrete, and a little lively without drifting into
  fluff.

## Workflow

1. Resolve the target project and read the latest 3 to 5 project updates first.
2. Gather context from multiple sources:
   - Linear: latest updates, linked issues, blockers, current milestone shape.
   - GitHub: merged/open PRs, review status, red checks, linked issues.
   - Repo: active plans (for example, `docs/exec-plans/active/`), workpads (for example, `workpad.md`), changed files, docs, and milestone notes.
   - Evidence: screenshots, recordings, uploaded assets, or strong links.
3. Decide the health call:
   - `onTrack`: meaningful progress against the goal and no material delivery
     risk right now.
   - `atRisk`: progress exists, but blockers, scope, or timing risk could
     derail the next milestone.
   - `offTrack`: the goal is slipping materially or the path forward is not yet
     credible.
4. Draft the update with the template below. Focus on outcomes, proof, risks,
   and next steps.
5. Post with the available project/status update write tool.
   - With `linear_graphql`, use `projectUpdateCreate`.
   - With the Claude Linear MCP connector, use the project/status update tool
     such as `save_status_update`.
   - Prefer `body` with Markdown unless you already have a richer editor
     document ready for `bodyData`.
6. If you need to correct a published update or remove probe content, use
   the matching update/delete tool for the Linear surface in the current
   session.

## Gathering Checklist

- Compare current work to the project's stated goal, not just the latest issue.
- Look at what changed since the most recent project update, not since the
  beginning of the repo.
- Pull only the strongest 2 to 5 proofs.
- Check for evidence in:
  - PR descriptions and comments
  - issue workpads and reviewer artifacts
  - docs, mockups, screenshots, and recordings in the repo
  - previously uploaded Linear asset URLs
- If the best evidence only exists on disk, upload it with the available Linear
  upload surface, then use the returned asset URL in the project update body.
- If no credible evidence exists, keep the update text-only rather than
  inventing certainty.

## Writing Template

Use this as the default shape and trim it down when the update is obvious:

```md
<Project name> is <on track / at risk / off track> because <one-sentence reason>.

What changed:
- <outcome>. Proof: [Walkthrough video](https://...)
- <outcome>. Proof: ![End state screenshot](https://...)

Why it matters:
- <progress toward the project goal or milestone>

Risk / watchpoint:
- <main risk, or "No new blockers">

Next:
- <next meaningful step>
```

Use one strong inline proof artifact per outcome by default. Swap in a PR,
spec, screenshot, or video link only when that artifact is the clearest proof.

## Guardrails

- Do not write from commits alone.
- Do not claim `onTrack` when validation is red or the milestone path is shaky.
- Do not bury blockers, schedule slips, or missing evidence.
- Do not dump every merged PR into the update.
- Do not expose secrets or private links that readers cannot open.

## API Reference

Read [`references/linear-api.md`](./references/linear-api.md) for tested
GraphQL operations, connector mapping notes, Markdown behavior, upload path,
and observed constraints before posting.
