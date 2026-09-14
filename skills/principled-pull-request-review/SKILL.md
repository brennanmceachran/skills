---
name: principled-pull-request-review
description:
  Review GitHub pull requests as a principled review gate against the requested
  ticket, developer workpad notes,
  referenced repository principles, current official
  documentation for the technologies being used, real behavior verification, and
  the available final-shape-review skill. Allow trusted GitHub checks for
  reviewed-head static and unit-test proof, but require reviewer-run
  end-to-end, proof, studio, stream, and human-like browser verification when
  they apply. Use when deciding whether a PR should pass, request changes, or
  receive only a comment; when separating code-review verdict, real
  verification, and operational merge readiness; when deciding the right GitHub
  review action; or when the reviewer must account for issue context, workpad
  comments, PR bodies, ExecPlans, design docs, runtime proof, screenshots,
  recordings, browser checks, API calls, adapter proofs, or other evidence that
  the requested behavior works.
---

# Principled Pull Request Review

## Overview

Use this skill as a principled pull request review gate. The review is
not a style pass: it must decide whether the reviewed PR should pass, request
changes, or receive only a comment for the ticket being reviewed.

Block only on issues that are material to the requested ticket, changed code, or
affected runtime boundary. Do not turn operational merge blockers, unrelated
repo debt, or stale branch state into code-review rejection unless the change
worsens them or makes the ticket dishonest.

Treat green checks as a baseline, not proof. The reviewer must identify and run
the most honest available verification that the requested behavior actually
works.

Default to review-only. Do not edit code unless the user explicitly asks for
fixes after the gate runs.

Use review sub-skills and independent agents only when the host's delegation
policy and available tools permit them. Skill invocation does not create that
authority and does not waive any review requirement. If independent review is
unavailable, disclose the gap, complete the useful local review, and mark only
the independent-review portion incomplete; do not fabricate a waiver or claim
that the multi-agent gate passed.

## Required Context

Gather enough context to answer what the ticket promised, what the developer
believes they implemented, and what the repo requires.

Read these before judging the code:

- repo root `AGENTS.md` and any nested `AGENTS.md` files in changed areas
- the repository's design principles, architecture decisions, and banned-pattern guidance
- the issue-tracker item, GitHub issue, PR body, or user-provided ticket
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

Do not treat the repository's static checks, unit tests, typecheck, lint, or
green CI as sufficient verification by themselves. Those checks prove the repo
is not obviously broken. They do not prove the requested thing works.

For a complete review, discover and record the repository's required gate checks. Static and unit
checks may come from trusted CI when they are green for the exact reviewed head
SHA. Discover the required commands and checks from repository guidance,
manifests, and CI configuration; do not assume a package manager or command name.

Run the gaps that PR CI does not cover yourself:

- the canonical end-to-end suite when the changed behavior crosses that surface;
  discover it from root and package scripts
  such as `test:e2e`, Playwright, Cypress, or repo-declared browser workflow
  tests, run it locally when GitHub does not already prove that exact suite for
  the reviewed head. Treat its absence as a gap only when end-to-end behavior is
  relevant to the ticket. Do not count Storybook, visual-regression, or component-browser
  tests as the e2e suite unless the repo explicitly names that lane as e2e.
- every proof or integration script relevant to the changed boundary, discovered
  in root and changed-package manifests
- final local smoke for application workbenches or developer studios named by
  repository guidance; verify their real URLs and exercise the changed boundary
  rather than assuming a fixed command or API name

Do not rerun equivalent static, lint, typecheck, or unit gates locally just to
duplicate green GitHub checks for the reviewed head. Do not let those GitHub
checks substitute for end-to-end tests, proof scripts, workbench page loads,
boundary-specific streaming, or human-like browser verification unless CI has an explicit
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

3. Run the design-principles pass.
   - Compare the implementation to the repository's discovered design principles.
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
   - Honor repository-specific rules that require installed or official docs for
     a framework before reviewing its implementation.
   - Record the docs actually read. Do not claim docs coverage from memory.

5. Run real behavior verification.
   - Choose the most direct proof from the Verification Standard.
   - Run it yourself when the environment allows it.
   - Inspect developer-provided proof, but do not treat it as a substitute for
     reviewer-run verification when the behavior can be checked directly.
   - Record exactly what scenario was exercised, how it was exercised, what
     evidence was captured, and which acceptance criteria it confirms.

6. Run `final-shape-review`.
   - Use `$final-shape-review` as a required second look when that skill is available.
   - Follow the host's delegation policy for any independent reviewers required
     by `final-shape-review`.
   - If delegation is unavailable, run its local fallback, record the missing
     independent evidence, and judge whether that gap is material under actual
     repository policy. Do not invent a user waiver or automatically downgrade
     an otherwise complete review.
   - Treat material final-shape findings as blockers when they show avoidable
     complexity in the changed surface that should not become the merged shape.

7. Run required gate checks.
   - Read CI check status for the exact reviewed head and use green repository-required
     static and unit checks as proof when present.
   - Run the end-to-end, proof, studio, stream smoke, and human-like browser
     checks that are relevant to the changed behavior when GitHub has not already
     proven those exact gates for the reviewed head.
   - Check any additional builds, migrations, screenshots, recordings, or
     runtime probes required by the ticket and touched boundary.
   - Green reviewed-head CI is acceptable evidence for the exact gates it runs;
     e2e, proof, workbench, stream, and click-through gates must not be forgotten.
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
- the changed surface follows the repository's design principles, or any exception is explicitly
  justified by a relevant design doc or ticket requirement
- the implementation uses framework and library features according to current
  documentation instead of programming around a solved problem
- the `final-shape-review` pass finds no material simplification that should be
  done before PR or merge
- real behavior verification is `verified` or honestly `not_applicable`
- required static and unit gates pass, plus the end-to-end, proof, studio, and stream lanes relevant to the changed behavior,
  or any missing proof is clearly non-blocking for this ticket

Set `code_review_verdict: request_changes` when any of these are true:

- the implementation fails or weakens the requested outcome
- the implementation conflicts with a repository design principle in the ticket's changed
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
- required static or unit proof, or a behavior-relevant end-to-end, proof,
  studio, or stream lane, is missing, stale, or failing in a way that prevents
  trusting the ticket outcome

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
- `Design-principles result`: pass/fail with principle-specific notes
- `Final-shape result`: pass/fail summary from `$final-shape-review`
- `Reviewed head`: PR number and head SHA when reviewing a GitHub PR
- `Real verification`: scenario exercised, command/browser/API path, evidence
  captured, acceptance criteria confirmed, and gaps
- `Merge-readiness notes`: conflicts, draft state, pending checks, or stale
  branch state that must not be confused with code-review blockers
- `Blocking findings`: ordered by severity, each with file/line, principle or doc
  basis, ticket impact, and required correction
- `Non-blocking follow-ups`: useful notes that should not block this ticket
- `Required gate verification`: discovered static/unit gates, e2e suite, proof
  scripts, workbench or studio smokes, boundary-specific streaming when applicable,
  CI check names/statuses/head SHA, builds, and missing proof

When the host supports inline review directives, emit them for blocking findings
with precise file/line locations. Otherwise use ordinary file and line references.
Do not emit inline directives for broad synthesis or non-blocking commentary.
