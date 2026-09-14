# Good Ticket Example

Hypothetical ticket for an agent developer-page ExecPlan; map the example's symbols to the project. Use the example paths and script names as search anchors: locate candidates with `rg --files` and `rg`, then read the matching docs or script definitions to confirm their role. Follow the repository's actual layout and commands; examples do not require creating those paths or assuming those scripts exist.

`Title`
`[agent-dev-page] - Add a developer-only page for one agent request`

`Implements`
the active agent developer-page ExecPlan

`Outcome`
Add one small developer-only page in the web application, available at `/dev`, that lets a human submit one agent request through the normal app-to-API path and see the returned output in the browser. The value of the ticket is not that some internal plumbing changed. The value is that there is now one visible artifact a reviewer can open and use to confirm the path works end to end.

`Read first`
the active agent developer-page ExecPlan, the developer route's server page, the developer proof component, the app's typed API client, and the API's agent router.

`Locked decisions`
This ticket ships only a developer-only proof page. It uses the normal app-to-API path rather than introducing a second seam, it keeps the route development-only, and it keeps the proof focused on actor continuity by persisting the anonymous ID while minting a fresh thread per submit.

`Expected final shape`
The finished artifact should be a small developer-only proof page at `/dev`. The route should remain unavailable outside development, with the server page doing nothing more than enforcing that environment gate and rendering the proof component.

    // Server page shape (the developer route's server page)
    export default function Page() {
      if (env.NODE_ENV !== "development") {
        notFound();
      }

      return <DevProofPage />;
    }

Inside that proof component, the page should mint one anonymous ID in the browser, persist it in local storage, and reuse that same value across repeated submits so the continuity proof is about a stable app actor rather than a fresh identity every time. Use an approved test identity and the project's existing tenant/authentication boundary; do not introduce a fixed tenant ID into a real implementation just to match this sketch. The visible UI should stay simple and explicit: one text input, one submit button, one streamed response area, one read-only field showing the current anonymous ID, and one read-only panel showing the exact actor payload being sent.

When the user submits, the page should call the normal app-to-API tRPC path through `agent.stream`, not a custom API route or page-local server proxy. Each submit should mint a fresh thread ID and derive a matching resource ID so the proof stays focused on actor continuity rather than thread reuse. The illustrative request shape looks like this; resolve `testIdentity` through the project's supported test setup and map the fields to its existing contract:

    // Client submit shape (the developer proof component)
    const actor = {
      tenantId: testIdentity.tenantId,
      lookupKeys: [
        {
          type: "anonymous_id" as const,
          value: anonymousId,
        },
      ],
    };

    const request = {
      actor,
      resourceId: `dev-contact-proof:${threadId}`,
      text,
      threadId,
    };

    const stream = await streamAgent.mutateAsync(request);

Keep the proof invariant when mapping this example to a project: hold identity fixed, vary the request thread, and observe the real streaming boundary. The point of the page is to make the proof legible both in code and in the browser: the same actor identity is reused across requests, each submit gets a fresh thread, the request goes through the real repo-owned boundary, and the returned text streams back into the page without any second seam being invented.

`Scope`
Add the route gate, the proof page, the local anonymous ID persistence, the direct `agent.stream` submit path, and the visible proof fields needed for a reviewer to understand what is happening.

`Not in scope`
Do not turn this into a fuller internal tool. That means no richer workflow controls, no persistent thread reuse, and no broader tooling surface beyond the single proof page needed for this ticket.

`Banned patterns`
In accordance with the project's documented design principles (for example, `docs/design-docs/core-beliefs.md`), do not add a second API route, a page-local server layer that duplicates the shared API package, a second request shape for the same behavior, wrapper/helper layers whose only real effect is to hide one direct call, or transition scaffolding that preserves an old seam alongside the new one. Those shapes make the ticket harder to audit and easier to misunderstand, and they create exactly the kind of extra seam this work is trying to avoid.

`Stop when`
Stop when a reviewer can open the page, submit one request, and see the intended output using the real path described in the plan. Do not add adjacent debug surfaces, broader workflow controls, or future multi-state UI just because they may be useful later.

`Validation`
Point at the visible artifact and the proof that it exercises the intended path in the intended way. In practice that means a short video of `/dev` that shows the page load, one submit, streamed output appearing in the response area, and then either a reload or a second submit so the reviewer can see that the anonymous ID persists while a fresh thread is minted for the next request. Include one screenshot with the actor payload visible so the outgoing shape is easy to inspect without replaying the video. Include one concise proof that the request went through `trpc.agent.stream`, such as a network capture or a brief note tied to the exercised boundary. Because the route is meant to be development-only, include one short note or screenshot proving that the page is unavailable outside development. Mention CI checks only when they prove something the reviewer cannot already see in GitHub.
