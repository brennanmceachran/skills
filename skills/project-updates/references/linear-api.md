# Linear Project Update API And Connector Notes

Validated on 2026-03-13 with the repo-local `linear_graphql` tool while working
on a project-update task.

Use this reference as a GraphQL cookbook and as a behavioral note for other
Linear connectors. In Claude, the Linear MCP connector exposes a curated surface
instead of arbitrary GraphQL. Map the operations like this:

- read project updates: use the connector's project/status update read surface
- create or update project updates: use `save_status_update`
- delete project updates: use `delete_status_update` when available
- upload evidence: use the connector's signed upload flow, then PUT the file
  bytes to the returned URL before referencing the asset URL

Do not force `linear_graphql` when the current agent has an equivalent Linear
connector. Do stop if the available connector cannot read the target project,
write a project/status update, or upload required evidence.

Use `body` for the normal operator path. Reach for `bodyData` only when you
already have a rich editor document that you want to send directly.

## Resolve the Project

Use a known issue to resolve `project.id` first.

```graphql
query IssueProject($id: String!) {
  issue(id: $id) {
    identifier
    project {
      id
      name
      slugId
    }
  }
}
```

## Read Recent Updates

```graphql
query ListProjectUpdates($id: String!) {
  project(id: $id) {
    id
    name
    projectUpdates(first: 5) {
      nodes {
        id
        body
        bodyData
        health
        createdAt
        updatedAt
        url
        user {
          name
        }
      }
    }
  }
}
```

Observed behavior:

- `project.projectUpdates` worked.
- `project { updates { ... } }` did not.
- Through the repo-local `linear_graphql` tool, `bodyData` came back as a
  stringified ProseMirror-style JSON document on reads.

## Create an Update

```graphql
mutation CreateProjectUpdate(
  $projectId: String!
  $body: String!
) {
  projectUpdateCreate(
    input: { projectId: $projectId, body: $body, health: onTrack }
  ) {
    success
    projectUpdate {
      id
      body
      bodyData
      health
      url
    }
  }
}
```

Variables:

```json
{
  "projectId": "<project-id>",
  "body": "<markdown body>"
}
```

Validated health enum values:

- `onTrack`
- `atRisk`
- `offTrack`

Swap `onTrack` in the mutation for `atRisk` or `offTrack` when the project
state requires it.

Observed constraint:

- Exactly one of `body` or `bodyData` must be provided.

## Edit or Delete

```graphql
mutation UpdateProjectUpdate($id: String!, $body: String!) {
  projectUpdateUpdate(id: $id, input: { body: $body, health: onTrack }) {
    success
  }
}
```

```graphql
mutation DeleteProjectUpdate($id: String!) {
  projectUpdateDelete(id: $id) {
    success
  }
}
```

Use these when you need to correct a published update or clean up a probe.

## Uploading Local Evidence

When the best screenshot or recording only exists on disk, use the available
Linear upload surface first. With `linear_graphql`, use the repo-local
`fileUpload` flow. With Claude's Linear MCP connector, use the signed upload
flow and PUT the raw file bytes to the returned upload URL.

1. Choose the right upload mode:
   - images: `makePublic: true`
   - recordings: `makePublic: false`
2. Prefer `video/webm` for new recordings. Private `video/mp4` uploads also
   work if you already have an MP4 file.
3. Request `uploadUrl`, `assetUrl`, and headers from `fileUpload`.
4. PUT the raw file bytes to `uploadUrl` with the returned headers.
5. For videos, also send an explicit `Content-Type` header that matches the
   file, for example `video/webm` or `video/mp4`.
6. Use `assetUrl` in the project update body:
   - images: `![Alt text](assetUrl)`
   - recordings: `[Walkthrough video](assetUrl)`

Official Linear docs say this upload flow can be used with `body`-based API
mutations such as issue or comment creation. In this repo we rely on that same
upload path when preparing project update evidence. Public Linear uploads are
image-only, so do not use `makePublic: true` for videos.

## Markdown Behaviors Observed On Project Updates

Live-tested with two probe shapes:

- a body that included a Linear issue URL, a `+++ Evidence` block, a normal
  Markdown link, and a Markdown image
- a body that used the recommended `What changed` bullet shape with inline
  proof via a normal Markdown link in one bullet and a Markdown image in
  another bullet

Observed results:

- The Linear issue URL became an `issueMention` node in `bodyData`.
- The `+++ Evidence` block became a `collapsible_section`.
- The normal Markdown link stayed a normal link.
- The Markdown image became an `image` node and Linear rehosted it under
  `uploads.linear.app`.
- In the inline-proof probe, the Markdown link stayed inside the bullet's
  paragraph content and the Markdown image became an `image` node inside that
  same bullet item.

Inference from official Linear docs plus the live probe:

- Project updates accept the same Markdown-to-rich-content parsing path that
  Linear documents for other `body`-based API surfaces.
- Image upload through Markdown is safe for project updates, including the
  inline-proof bullet pattern used by this skill.
- Video links are safe. Rich video embedding may work, but it was not
  live-tested in this repo.
