---
name: execplan-to-linear-ticket
description: Turn a reviewed execution plan into one high-context Linear implementation ticket by default, with optional explicit splitting when truly necessary. Use when the user wants to draft, create, review, update, or promote Linear tickets from a durable plan or reviewed working note.
---

# ExecPlan To Linear Ticket

Read the plan first. Treat the plan as design truth and Linear as execution truth. Linear should carry enough context to make the work executable without duplicating the whole plan.

Use the available Linear connector; do not assume a particular tool name or arbitrary GraphQL capability. Reviewing or drafting a ticket does not authorize creating, updating, or promoting it. Perform external writes only when the user asked for them. If the connector lacks a required capability, name the missing capability.

Start from stable planning. If the plan is still moving, report what must be tightened before ticketing. Revise the plan only when the user has asked for plan changes; otherwise, when draft tickets were requested, draft the ticket with the instability clearly labeled. Before writing, fetch the real project, milestone, team, and workflow-state metadata. Default to one ticket per reviewed plan because one issue usually carries the shared mental model and end state better than thin sibling tickets. Split only when the user asks or when the work has independently reviewable proof units with no hidden dependency on sibling context.

When working with the user, provide a compact confirmation package: the issue drafted or changed, its practical value, the frozen end state, notable vignettes or banned-pattern guidance, and its status.

## Project And Milestone Resolution

Never guess from titles alone. Resolve metadata in this order:

1. Explicit project and milestone lines in the plan.
2. An exact user instruction or reviewed working note.
3. A single unambiguous match from fetched Linear metadata.

If there is no unique match, ask instead of guessing. Milestones are metadata, not automatic ticket boundaries.

## Grouping

Prefer one executable implementation ticket for the whole reviewed plan. Use project and milestone as containers and a short plan slug in the title, for example `[billing-retry] - Make failed renewals recoverable`. Use sequence numbers and blockers only for an explicitly split variant.

## Status

Discover the team's workflow states and their meanings. Prefer its documented staging state for drafts and move to its pickup-ready state only when the user asks or prior authorization clearly covers promotion. Never infer that `Backlog` and `Todo` mean the same thing in every workspace.

## Issue Body

Keep the body lean but concrete. A ticket that leaves the assignee inventing the seam is worse than a slightly longer ticket that makes the final shape obvious. Use these sections when applicable:

- `Implements`: exact plan path or durable source.
- `Outcome`: concrete behavior and practical value.
- `Read first`: minimum repository context.
- `Locked decisions`: choices the assignee should not reopen.
- `Expected final shape`: the boundary, artifact, call shape, or proof-critical surface that should exist.
- `Scope` and `Not in scope`: included work and adjacent temptations.
- `Banned patterns`: plausible wrong shapes grounded in repository guidance.
- `Stop when`: the point where the work is complete.
- `Validation`: direct proof of the ticket's promises.

Use a tiny code vignette when it prevents ambiguity. It should show a consumer call, callee interface, resulting artifact, or proof-critical shape in a few high-quality lines. Avoid speculative scaffolding or an implementation-sized code dump. If the shape cannot be explained briefly, the plan may not be ready to ticket.

Ground banned patterns in discovered repository principles. Common examples include needless wrappers, duplicated contracts, helper layers invented for later, parallel request shapes, legacy-only fallbacks, and transition scaffolding that survives the change. Include only those relevant to the work.

Validation must prove the claims. If the ticket promises persistence, show persistence. If it promises one boundary path, show that path. If it promises an environment restriction, prove the restriction. Prefer a visible artifact, runtime behavior, request transcript, screenshot, trace, focused command, or test at the owning boundary. CI hygiene is not a substitute for outcome proof.

Read [references/good-ticket-example.md](references/good-ticket-example.md) when a model artifact would help calibrate tone and specificity.

## QA Before Promotion

Check that the title is clear, the body does not duplicate the plan, the ticket maps to the expected review unit, and the final artifact, boundary, and proof are concrete. If it still says only “thread,” “wire,” “extend,” or “adopt,” tighten it before promotion. For a split batch, verify titles, sequence, and blockers against the actual dependency graph.

## Stop Rules

- Do not split one ticket per milestone by default.
- Do not create organizational parent issues or parked future tickets unless asked.
- Do not make any Linear write without user authorization.
- Do not move a ticket to a live state merely because its text is good.
- Do not let Linear become a second design document.
- Do not preserve old paths or compatibility shapes unless the plan explicitly requires migration handling.
