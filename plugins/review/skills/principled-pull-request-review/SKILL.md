---
name: principled-pull-request-review
description:
  Review project pull requests, diffs, or completed ticket work as a principled
  pull-request review gate against the requested ticket, developer workpad notes,
  referenced docs, the project's documented design principles, current official
  documentation for the technologies being used, real behavior verification, and
  the repo-local final-shape-review skill. Allow trusted GitHub checks for
  reviewed-head static and unit-test proof, but require reviewer-run
  end-to-end, proof, studio, stream, and human-like browser verification when
  they apply. Use when deciding whether a PR should pass, request changes, or
  receive only a comment; when separating code-review verdict, real
  verification, and operational merge readiness; when deciding the right GitHub
  review action; or when the reviewer must account for Linear context, workpad
  comments, PR bodies, ExecPlans, design docs, runtime proof, screenshots,
  recordings, browser checks, API calls, adapter proofs, or other evidence that
  the requested behavior works.
---

# Principled Pull Request Review

## Overview

Use this skill as a principled pull request review gate for the project. The review is
not a style pass: it must decide whether the reviewed PR should pass, request
changes, or receive only a comment for the ticket being reviewed. Use the example paths and script names as search anchors: locate candidates with `rg --files` and `rg`, then read the matching docs or script definitions to confirm their role. Follow the repository's actual layout and commands; examples do not require creating those paths or assuming those scripts exist.

Block only on issues that are material to the requested ticket, changed code, or
affected runtime boundary. Do not turn operational merge blockers, unrelated
repo debt, or stale branch state into code-review rejection unless the change
worsens them or makes the ticket dishonest.

Treat green checks as a baseline, not proof. The reviewer must identify and run
the most honest available verification that the requested behavior actually
works.

Default to review-only. Do not edit code unless the user explicitly asks for
fixes after the gate runs.

Explicit invocation of `$principled-pull-request-review` grants permission to
run the required review sub-skills and their required subagents, including the
fresh-eyes delegation required by `$final-shape-review`. If this skill is only
used implicitly, or if the execution environment still prevents delegation,
state that the full gate could not complete and mark the result provisional.

## Required Context

Gather enough context to answer what the ticket promised, what the developer
believes they implemented, and what the repo requires.

Read these before judging the code:

- repo root `AGENTS.md` and any nested `AGENTS.md` files in changed areas
- the project's documented design principles (for example, `docs/design-docs/core-beliefs.md`)
- the Linear issue, GitHub issue, PR body, or user-provided ticket
- the developer workpad comment or implementation notes when one exists
- any ExecPlan, milestone note, design doc, or repo doc referenced by the ticket
  or workpad
- the changed files, nearby callers, validators, schema owners, tests, and
  runtime entrypoints touched by the change
- current official docs for each relevant framework/library/platform in the
  changed code
- any screenshots, recordings, traces, logs, local run notes, test transcripts,
  generated artifacts, or runtime evidence provided by the developer

If the ticket or workpad references docs that are pulled into the repo, read
those local docs directly. If required context cannot be found, do not invent it:
mark the context as missing, set `code_review_verdict: comment_only` or
`request_changes` as appropriate, and mark merge readiness blocked when the gap
could hide a material ticket or principle violation.

## Verification Standard

Do not treat the project's full static checks (for example, `pnpm check-all`), the project's runtime tests (for example, `pnpm test`), typecheck, lint, static analysis, or
green CI as sufficient verification by themselves. Those checks prove the repo
is not obviously broken. They do not prove the requested thing works.

For a complete project PR review, record the required gate checks. Static and unit
checks may come from trusted GitHub checks when they are green for the exact
reviewed head SHA:

- the project's full static checks, or a passing GitHub full-static-checks result for the reviewed head
- the project's runtime tests, or a passing GitHub runtime-test result for the reviewed head
- the project's lint checks (for example, `pnpm lint`) and the project's type checks (for example, `pnpm typecheck`), unless the same reviewed-head GitHub or
  local full-static-checks transcript explicitly proves those exact tasks passed

Run the gaps that PR CI does not cover yourself:

- the canonical end-to-end suite; discover it from root and package scripts
  such as `test:e2e`, Playwright, Cypress, or repo-declared browser workflow
  tests, run it locally when GitHub does not already prove that exact suite for
  the reviewed head, and treat the absence of a canonical e2e command as a
  review gap. Do not count Storybook, visual-regression, or component-browser
  tests as the e2e suite unless the repo explicitly names that lane as e2e.
- every relevant runtime-proof script discovered in the root and changed package
  manifests; for full app, runtime, local-service, Docker, worker, deployment,
  probe, or integration wiring reviews, the project's production-shaped runtime proof (for example, `pnpm proof:runtime`) is mandatory
- final local smoke for the app workbenches: start each project workbench,
  including UI, database, and agent studios where present, then verify the printed page URLs
  load. For app, API, agent, runtime, or integration reviews, also run a
  lightweight agent-streaming smoke through the real app/API boundary. For
  docs-only or non-runtime tooling PRs, mark each non-applicable smoke check
  explicitly instead of implying it passed.

Do not rerun full static checks, lint, type checks, or runtime tests locally just to
duplicate green GitHub checks for the reviewed head. Do not let those GitHub
checks substitute for end-to-end tests, proof scripts, studio page loads,
the application's agent-streaming boundary, or human-like browser verification unless GitHub has an explicit
passing check for that exact proof and reviewed head. If any required gate was
not run or not independently verified, name the exact reason, whether the gap is
environmental or repo-owned, and whether it blocks the code-review verdict.

For every PR, identify the most honest runtime proof for the ticket:

- browser walkthrough for UI or user workflows
- direct API, tRPC, webhook, or route call for API behavior
- migration, query, seed, or probe for database behavior
- adapter-level send/receive proof for transport changes
- CLI command or script execution for tooling changes
- production build and runtime boot for framework/bootstrap changes
- focused reproduction script when a unit test is too indirect

For browser-visible behavior, act like a human reviewer: boot the app or
workbench, load the relevant page, click or type through the changed workflow,
observe the real result, and capture a screenshot, recording, or concise browser
notes. A page-load smoke is enough only for surfaces whose requested behavior is
"the page loads."

Prefer a small direct proof over broad indirect confidence. The reviewer should
be able to say: "I exercised the thing this PR claims to change, and here is
what happened."

When possible, capture durable evidence:

- screenshot or recording for browser-visible behavior
- request/response transcript for API behavior
- command output for CLI/tooling behavior
- log or trace excerpt for runtime integration behavior
- emitted payload, file, database row, or external call body for adapter and
  integration behavior

If the honest proof cannot be run, mark `behavior_verification:
incomplete`. Choose `comment_only` when the gap is informational or caused by
missing environment access. Choose `request_changes` when the missing proof means
the PR cannot honestly be trusted for its ticket.

## Workflow

1. Reconstruct the requested outcome.
   - State what the ticket is supposed to make true.
   - State explicit non-goals and scope limits.
   - State the minimum proof needed for the work to be considered complete.

2. Build the review surface.
   - Inspect the diff and the affected ownership boundaries.
   - Follow imports and callers far enough to understand changed contracts.
   - Identify the runtime boundary being exercised: app, API, database, auth,
     agent, tool, analytics, logs, or observability.

3. Run the core-beliefs pass.
   - Compare the implementation to the project's documented design principles.
   - Look especially for incidental indirection, wrappers around stable APIs,
     speculative env or orchestration layers, extra intermediate data shapes,
     parallel workflow surfaces, and transition scaffolding that survives past
     the change.
   - Treat a conflict with core beliefs as blocking when it affects the ticket's
     changed surface or final design.

4. Run the documentation pass.
   - Identify the technologies used in the changed code from package manifests,
     imports, config, framework files, generated types, and runtime entrypoints.
   - Read the relevant current docs before concluding that a custom workaround,
     wrapper, or fallback is necessary.
   - For touched APIs, read every relevant official or installed doc section you
     can identify, including ticket-referenced docs and newly documented
     framework/library features that may remove local code.
   - Prefer installed package docs, official docs, package READMEs, and source
     types over memory.
   - For Next.js work in this repo, always read the relevant installed Next docs
     under the installed Next.js package's `dist/docs/` directory before reviewing
     the implementation.
   - Record the docs actually read. Do not claim docs coverage from memory.

5. Run real behavior verification.
   - Choose the most direct proof from the Verification Standard.
   - Run it yourself when the environment allows it.
   - Inspect developer-provided proof, but do not treat it as a substitute for
     reviewer-run verification when the behavior can be checked directly.
   - Record exactly what scenario was exercised, how it was exercised, what
     evidence was captured, and which acceptance criteria it confirms.

6. Run `final-shape-review`.
   - Use the repo-local `$final-shape-review` skill as a required second look.
   - If the skill is not already loaded, read
     the installed `final-shape-review` skill and follow its workflow.
   - Treat explicit `$principled-pull-request-review` invocation as explicit
     permission to launch the subagents required by `$final-shape-review`.
   - If the current execution environment prevents the fresh-eyes delegation
     required by `final-shape-review`, do not claim this gate passed. Mark the
     final-shape gate as missing, set `code_review_verdict: comment_only`, and
     mark merge readiness blocked unless the user explicitly waives that
     requirement.
   - Treat material final-shape findings as blockers when they show avoidable
     complexity in the changed surface that should not become the merged shape.

7. Run required gate checks.
   - Read GitHub check status for the exact reviewed head and use green
     full static, lint, type, and runtime-test checks as static/unit proof
     when present.
   - Run the required end-to-end, proof, studio, stream smoke, and human-like
     browser checks from the Verification Standard when GitHub has not already
     proven those exact gates for the reviewed head.
   - Check any additional builds, migrations, screenshots, recordings, or
     runtime probes required by the ticket and touched boundary.
   - The repo baseline for mergeability remains full static checks and runtime tests, but
     green reviewed-head GitHub checks are acceptable evidence for that baseline;
     e2e, proof, studio, stream, and click-through gates must not be forgotten.
   - If verification was not run, say exactly why and decide whether that blocks
     the gate for this ticket.

8. Classify merge readiness separately.
   - Read GitHub PR state when reviewing a PR: draft state, head SHA, checks,
     mergeability, merge state, and current review decision.
   - Treat conflicts, stale branch state, draft state, and pending checks as
     merge-readiness facts, not automatic code-review failures.
   - If code review passes but merge readiness is blocked, say the code passes
     for the reviewed head and explain what must happen before merge.

## Verdict Axes

Always separate the code review verdict from operational merge readiness.

Use `code_review_verdict` for whether the changed code satisfies the ticket,
repo principles, docs, verification, and final-shape review:

- `pass`
- `request_changes`
- `comment_only`

Use `merge_readiness` for whether GitHub can merge the reviewed head now:

- `ready`
- `blocked_by_checks`
- `blocked_by_conflicts`
- `blocked_by_draft`
- `blocked_by_missing_context`
- `unknown`

Use `behavior_verification` for whether the reviewer has genuinely exercised the
requested behavior:

- `verified`
- `incomplete`
- `not_applicable`

Use `github_action` for the action that would be appropriate if the user asks
to publish the review:

- `approve`
- `request_changes`
- `comment`
- `do_not_publish`

Do not collapse these axes. A PR can pass code review for a specific head SHA
while still being blocked from merge by conflicts or other operational state.
Likewise, a PR can have green CI and still fail the review because the requested
behavior was not genuinely verified.

## Code Review Standard

Set `code_review_verdict: pass` only when all of these are true:

- the code honestly satisfies the ticket and does not over-complete it in a way
  that muddies the intended boundary
- the workpad or developer notes are consistent with the implementation, ticket,
  and proof
- the changed surface follows the core beliefs, or any exception is explicitly
  justified by a relevant design doc or ticket requirement
- the implementation uses framework and library features according to current
  documentation instead of programming around a solved problem
- the `final-shape-review` pass finds no material simplification that should be
  done before PR or merge
- real behavior verification is `verified` or honestly `not_applicable`
- required static, test, end-to-end, proof, studio, and stream smoke gates pass,
  or any missing proof is clearly non-blocking for this ticket

Set `code_review_verdict: request_changes` when any of these are true:

- the implementation fails or weakens the requested outcome
- the implementation conflicts with a core belief in the ticket's changed
  surface without a real documented justification
- the code adds wrappers, duplicate shapes, fallback paths, or orchestration that
  current docs or existing framework features make unnecessary
- the developer notes, PR body, workpad, or docs describe a different truth than
  the code implements
- referenced ticket docs or workpad context were not read and the gap could
  affect correctness
- a material `final-shape-review` finding remains unresolved
- real behavior verification is missing, stale, too indirect, or failing in a
  way that prevents trusting the ticket outcome
- required static, test, end-to-end, proof, studio, or stream smoke proof is
  missing, stale, or failing

Set `code_review_verdict: comment_only` when context is incomplete, the review
cannot be honestly completed, or the useful response is a non-blocking note.

## GitHub Action Policy

When the user asks to publish a GitHub review, choose the action from the
separate verdict axes:

- Use `approve` when `code_review_verdict` is `pass`, even if merge readiness is
  blocked only by conflicts, stale branch state, draft state, or other
  operational conditions. The approval body must name the reviewed head SHA and
  clearly state any remaining merge-readiness work before merge.
- Use `request_changes` only for blockers in the reviewed code, ticket scope,
  core beliefs, documented technology usage, final-shape review, real behavior
  verification, or required gate verification.
- Use `comment` when the code review is incomplete, context is missing, or the
  reviewer wants to record non-blocking operational state without approving.
- Use `do_not_publish` when the user did not ask for a GitHub write, when the PR
  head changed after review, or when the action would overstate what was
  reviewed.

Never imply that an approval covers future conflict resolution or a later head
SHA. If approving a conflicted or stale PR, say the approval applies only to the
reviewed head and that the PR still needs to be updated and reverified before
merge.

## Output Format

Lead with all three axes:

- `Code review verdict: PASS | REQUEST_CHANGES | COMMENT_ONLY`
- `Behavior verification: VERIFIED | INCOMPLETE | NOT_APPLICABLE`
- `Merge readiness: READY | BLOCKED_BY_CHECKS | BLOCKED_BY_CONFLICTS | BLOCKED_BY_DRAFT | BLOCKED_BY_MISSING_CONTEXT | UNKNOWN`
- `GitHub action: APPROVE | REQUEST_CHANGES | COMMENT | DO_NOT_PUBLISH`

Then include:

- `Ticket read`: issue, PR, workpad, ExecPlan, and referenced docs reviewed
- `Docs read`: official or installed technology docs consulted
- `Core-beliefs result`: pass/fail with principle-specific notes
- `Final-shape result`: pass/fail summary from `$final-shape-review`
- `Reviewed head`: PR number and head SHA when reviewing a GitHub PR
- `Real verification`: scenario exercised, command/browser/API path, evidence
  captured, acceptance criteria confirmed, and gaps
- `Merge-readiness notes`: conflicts, draft state, pending checks, or stale
  branch state that must not be confused with code-review blockers
- `Blocking findings`: ordered by severity, each with file/line, principle or doc
  basis, ticket impact, and required correction
- `Non-blocking follow-ups`: useful notes that should not block this ticket
- `Required gate verification`: the project's full static checks, the project's runtime tests, lint/typecheck,
  e2e suite, proof scripts, UI workbench, database workbench, agent workbench,
  the application's agent-streaming boundary when applicable, CI check names/statuses/head SHA, builds, and
  missing proof

For code review findings in the Codex app, emit inline `::code-comment{...}`
directives for blocking findings when precise file/line locations are available.
Do not emit directives for broad synthesis or non-blocking commentary.
