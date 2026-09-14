# Good Ticket Example

This fictional example comes from `docs/plans/active/support-preview.md` in an imagined project.

`Title`
`[support-preview] - Add a development-only reply preview`

`Implements`
`docs/plans/active/support-preview.md`

`Outcome`
Add one development-only page at `/dev/support-preview` where a developer can submit a customer message through the normal portal-to-support-service path and see the reply. The value is a visible artifact that proves the real boundary works end to end.

`Read first`
`docs/plans/active/support-preview.md`, `apps/portal/src/app/dev/support-preview/page.tsx`, `apps/portal/src/features/support/preview-form.tsx`, and `packages/support/src/reply.ts`.

`Locked decisions`
The page uses the existing support-service boundary, remains unavailable outside development, and keeps one stable browser customer ID while creating a fresh conversation for each submit.

`Expected final shape`
The server page only enforces the environment gate and renders the preview form:

```tsx
export default function Page() {
  if (process.env.NODE_ENV !== "development") notFound();
  return <SupportPreviewForm />;
}
```

The form calls the existing client directly:

```ts
await supportClient.reply({
  conversationId: createConversationId(),
  customer: { accountId: DEV_ACCOUNT_ID, browserId },
  text,
});
```

`Scope`
Add the route gate, preview form, stable browser identity, direct support-service call, and visible request and response fields needed to understand the proof.

`Not in scope`
Do not turn this into a general internal console, add conversation history, or create broader workflow controls.

`Banned patterns`
Do not add a second API route, a page-local server proxy, another request shape for the same behavior, or wrappers whose only effect is hiding the direct client call. These violate the fictional repository's documented preference for one visible boundary.

`Stop when`
A reviewer can open the page in development, submit a message, and see the reply through the existing service boundary. The route remains unavailable in a production build.

`Validation`
Capture a short browser recording showing a submit and reply, a screenshot with the request identity visible, a request trace confirming the existing service boundary, and a production-mode check showing the route returns not found.
