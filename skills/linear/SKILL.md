---
name: linear
description: Read and update Linear issues, persistent workpads, workflow states, PR attachments, and review evidence through an available Linear connector or GraphQL tool.
---

# Linear

Use the available authenticated Linear connector, or a GraphQL tool such as
`linear_graphql` when the host provides it. Inspect the actual tool schema before
calling it; no particular orchestration platform or injected tool is required.
Never expose credentials. Read-only lookup does not authorize issue changes,
comments, uploads, or state transitions; make those writes only within the
user's authorized scope, including authorization already established in session.

Resolve the issue, team, project, and workflow from current evidence. Use exact
IDs returned by the service; do not reuse identifiers from examples. Read local
project instructions for workflow semantics and workpad conventions.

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

When the project uses a workpad, maintain its documented local file and sync it
to one persistent Linear comment at meaningful milestones within authorized scope.
Key stored comment IDs by issue and verify the comment belongs to that issue
before updating it; do not reuse a bare ID from another checkout or task.

Create the workpad comment and save the returned comment ID using the project's issue-scoped convention:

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

Update the same verified comment in place:

```graphql
mutation UpdateComment($id: String!, $body: String!) {
  commentUpdate(id: $id, input: { body: $body }) {
    success
  }
}
```

For review evidence, keep stable links in the workpad. Use a project's existing
evidence-sync helper when present and documented; do not assume a helper script
exists or create duplicate evidence comments on each update.

## Common patterns

When you already have a Linear issue identifier like `APP-7`, query it directly:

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

These are query examples, not a frozen copy of Linear's schema. If the service
reports a validation error, inspect current documentation or a narrowly scoped
schema lookup before retrying. Do not dump the full schema into context.
Check both GraphQL errors and mutation `success` before reporting a write as done.
Paginate comments or results when the required record is not in the first page.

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
  attachmentLinkGitHubPR(
    issueId: $issueId
    url: $url
    title: $title
    linkKind: links
  ) {
    success
  }
}
```

Optional file upload flow:

```graphql
mutation FileUpload(
  $filename: String!
  $contentType: String!
  $size: Int!
  $makePublic: Boolean!
) {
  fileUpload(
    filename: $filename
    contentType: $contentType
    size: $size
    makePublic: $makePublic
  ) {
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
   - screenshots/images: use public access only when the intended sharing scope
     permits it; otherwise use private access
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
