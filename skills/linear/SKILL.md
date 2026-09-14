---
name: linear
description: |
  Linear GraphQL patterns for Symphony project runs. Use the injected
  `linear_graphql` tool for issue lookup, workpad sync, state transitions,
  PR attachments, and optional file uploads.
---

# Linear GraphQL

Use this skill only inside a Symphony-run Codex app-server session. Symphony
injects the `linear_graphql` tool dynamically into the session and handles auth. Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

## Tool input

```json
{
  "query": "query or mutation document",
  "variables": {
    "optional": "graphql variables object"
  }
}
```

## Workpad

Maintain a local `workpad.md` in the workspace. Update it freely, then sync it
to one persistent Linear comment at milestones.

Create the workpad comment and save the returned comment ID to `.workpad-id`:

```graphql
mutation CreateComment($issueId: String!, $body: String!) {
  commentCreate(input: { issueId: $issueId, body: $body }) {
    success
    comment {
      id
    }
  }
}
```

Update the same comment in place after reading `.workpad-id`:

```graphql
mutation UpdateComment($id: String!, $body: String!) {
  commentUpdate(id: $id, input: { body: $body }) {
    success
  }
}
```

For review evidence, keep the normal markdown references in `workpad.md`, then
synchronize it:


Sync the current issue's workpad evidence through the project's review-evidence mechanism (for example, a `sync-linear-review-evidence.js` helper under `.symphony/scripts/`).


This synchronization scans the whole workpad for Linear-hosted evidence URLs and
upserts one managed `## Review Evidence` comment with embedded image/video
nodes. Store the managed comment ID in `.review-evidence-id`.

## Common patterns

When you already have a Linear issue identifier like `PROJECT-7`, query it directly:

```graphql
query IssueByKey($id: String!) {
  issue(id: $id) {
    id
    identifier
    title
    url
    state {
      id
      name
      type
    }
    team {
      id
      key
      name
      states {
        nodes {
          id
          name
          type
        }
      }
    }
    comments(first: 20) {
      nodes {
        id
        body
      }
    }
  }
}
```

Avoid these patterns in this environment:

- `issueV2`
- `team(key: ...)`
- `issues(filter: { identifier: ... })`
- `__schema`
- `__type`

Those shapes either already produced GraphQL validation errors in live testing
or waste large amounts of context.

Create a comment:

```graphql
mutation CreateComment($issueId: String!, $body: String!) {
  commentCreate(input: { issueId: $issueId, body: $body }) {
    success
    comment {
      id
      url
    }
  }
}
```

Read team states before moving an issue:

```graphql
query IssueStates($id: String!) {
  issue(id: $id) {
    team {
      states {
        nodes {
          id
          name
          type
        }
      }
    }
  }
}
```

Update a state:

```graphql
mutation MoveIssue($id: String!, $stateId: String!) {
  issueUpdate(id: $id, input: { stateId: $stateId }) {
    success
    issue {
      id
      identifier
      state {
        id
        name
      }
    }
  }
}
```

Attach a GitHub PR:

```graphql
mutation AttachPr($issueId: String!, $url: String!, $title: String) {
  attachmentLinkGitHubPR(issueId: $issueId, url: $url, title: $title, linkKind: links) {
    success
  }
}
```

Optional file upload flow:

```graphql
mutation FileUpload($filename: String!, $contentType: String!, $size: Int!, $makePublic: Boolean!) {
  fileUpload(filename: $filename, contentType: $contentType, size: $size, makePublic: $makePublic) {
    success
    uploadFile {
      uploadUrl
      assetUrl
      headers {
        key
        value
      }
    }
  }
}
```

Upload flow:

1. Choose the right upload mode:
   - screenshots/images: `makePublic: true`
   - recordings/videos: `makePublic: false`
2. Prefer `video/webm` for new recordings from `agent-browser`. Private
   `video/mp4` uploads also work if you already have an MP4 file.
3. Request `uploadUrl`, `assetUrl`, and headers from `fileUpload`.
4. PUT the raw file bytes to `uploadUrl` with the returned headers.
5. For videos, also send an explicit `Content-Type` header that matches the
   file, for example `video/webm` or `video/mp4`.
6. Use `assetUrl` in the workpad:
   - screenshots/images: embed as `![caption](assetUrl)`
   - recordings/videos: link as `[Walkthrough video](assetUrl)`

## Rules

- Use one GraphQL operation per tool call.
- Keep queries narrowly scoped to the fields you need.
- Use the persistent workpad comment instead of scattering multiple comments.
- Linear's public upload path is image-only. Do not use `makePublic: true` for
  video uploads.
- Private Linear video URLs are appropriate for Linear comments/workpads, but
  GitHub renders them as links rather than embedded video.
- If `attachmentLinkGitHubPR` returns a duplicate-URL error, treat it as a no-op success because the issue already has the PR attached.
