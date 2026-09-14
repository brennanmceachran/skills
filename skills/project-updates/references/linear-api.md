# Linear Project Update API Notes

Use the configured Linear connector when it exposes project-update operations. Use GraphQL only when that is the available authorized surface, and inspect the current schema when an operation differs.

## Common GraphQL Shapes

Resolve a project from a known issue:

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

Read recent updates:

```graphql
query ProjectUpdates($id: String!) {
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

Create an update:

```graphql
mutation CreateProjectUpdate(
  $projectId: String!
  $body: String!
  $health: ProjectUpdateHealthType!
) {
  projectUpdateCreate(
    input: { projectId: $projectId, body: $body, health: $health }
  ) {
    success
    projectUpdate {
      id
      body
      health
      url
    }
  }
}
```

Common health values are `onTrack`, `atRisk`, and `offTrack`. Provide exactly one of `body` or `bodyData`; Markdown `body` is the normal path.

Update and delete operations are commonly named `projectUpdateUpdate` and `projectUpdateDelete`. Resolve and verify the exact target before either operation.

## Evidence Uploads

Use the connector's attachment/upload flow. A signed-upload flow generally requires requesting an upload URL and headers, sending raw bytes with the correct content type, then referencing the returned asset URL in Markdown.

- Embed accessible images with `![Description](assetUrl)`.
- Link recordings with `[Walkthrough video](assetUrl)`.
- Public upload modes may support images only; keep recordings private when required by the API.
- Confirm the final asset is accessible to the intended project audience.

Do not publish probe content to discover behavior. Prefer schema introspection, read operations, official connector documentation, or an isolated test workspace explicitly authorized by the user.
