# Workflow-First Interface Doctrine

## Governing Laws

1. Design the task order before the page. A screen should read like a workflow rather than a pile of sections.
2. Give the screen one dominant object or reading path. Peer regions imply peer meaning.
3. Give each important fact one canonical owner.
4. Separate setup, local proof, shared result, and diagnostics.
5. Embody logic instead of narrating the design method.
6. Remove, merge, flatten, and demote before adding interface.
7. Preserve causal truth. Do not force sequential or asymmetric work into a balanced layout.

The quality bar is repeated use: reduce parsing cost, expose the next action, and remain calm under daily use. Styling cannot rescue incorrect workflow structure.

## Product Surfaces

Product tools should feel direct, compact, precise, and trustworthy. Choose in this order: user job, workflow order, fact ownership, proof model, layout, components, then tokens and materials.

- Prefer one strong workspace over many peer panels.
- Prefer rows, tables, strips, alignment, spacing, and type roles over nested cards.
- Use subcopy only when its removal makes the next action harder.
- Use pills, badges, dividers, side rails, and summary modules only when they change a real decision.
- Keep diagnostics available but visibly secondary.
- Let asymmetric workflows look asymmetric.
- Preserve a plain, serviceable baseline unless a redesign makes the task measurably easier.

Treat containers as guilty until useful. Empty space does not need ornamental completion. A page may end abruptly or leave a corner empty.

## Marketing Surfaces

Marketing may use larger type, richer composition, imagery, and narrative rhythm, but it still needs a clear argument and one primary action. Avoid interchangeable feature-card grids, decorative gradients without meaning, vague claims, and repeated calls to action competing at the same level.

Structure the page around the audience's decision: promise, credible mechanism, proof, fit, and next action. Use expressive typography and imagery intentionally. Product-led marketing and onboarding surfaces may change mode by section; state which mode dominates each section.

## Workflow Architecture

Describe the task as a short sequence before choosing layout, for example:

```text
context -> act -> inspect local proof -> compare -> decide
create -> reference -> confirm
trigger -> observe effect -> inspect diagnostics
```

Use reading order and action timing to show dependencies. Visible `Step 1` framing is appropriate only for a true guided multi-step flow.

Facts have four possible homes:

- `setup`: frames the work before action
- `local proof`: confirms one action beside that action
- `shared result`: answers a cross-action question
- `diagnostics`: audits or explains behavior

Duplication needs a reason. Shared results should not repeat local proof, and diagnostics should not become the main path.

## Tokens And Type

Apply tokens after structure is correct. Prefer semantic roles over route-local colors: canvas, surface, border, foreground, accent, focus, information, success, warning, error, and destructive action. Color reinforces hierarchy and never carries meaning alone.

Distinguish accent jobs:

- fill color
- readable ink on that fill
- readable accent ink or linework on neutral surfaces

Do not assume one brand or accent value can safely perform all three jobs. Pair state fills with ink solved for that fill and verify contrast in every interaction state.

Define typography by job: heading, section title, label, metadata, copy, button, mono, and tabular values for product; hero, section title, eyebrow, marketing copy, and caption for marketing. Product type is generally tighter than marketing type. Use the project's scales rather than inventing page-local values.

## Corrective Review

Rank findings as:

- `P1`: workflow truth, task order, dominant object, or critical clarity failure
- `P2`: meaningful friction in naming, repetition, emphasis, or structure
- `P3`: polish after larger problems are solved

Review the rendered page for cards inside cards, ornamental status, explanatory empty states, labels that restate structure, worksheet-like section scaffolding, unnecessary borders and padding, clipped content, weak responsive behavior, and marketing grammar leaking into product tools.

When tempted to make the interface clearer, first rename, reorder, merge, or delete. When tempted to strengthen layout, ask whether removing the proposed container would make the task harder. When tempted to balance the composition, check whether the underlying work is truly parallel.

## Final Tests

1. Can the page be described as a short ordered list of user actions or questions?
2. Is one object or path clearly dominant?
3. Does each fact have one owner?
4. Does each action prove itself locally?
5. Is the shared result truly shared?
6. Are diagnostics secondary?
7. Would the interface make sense without knowledge of the implementation?
8. Did the revision improve the work rather than merely look more designed?
