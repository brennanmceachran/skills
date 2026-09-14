---
name: deslop
description: Run a multi-agent review-readiness pass on a nearly finished change
  before commit; fan out parallel review agents across rule conformance, type
  safety, and overengineering, then synthesize and apply the worthwhile fixes.
---

# Deslop

Use this skill after the change is functionally correct and before `commit`. The PR should be describing already-deslopped code, not code that still needs cleanup.

Use the host's delegation policy and available tools. Skill invocation does not
create delegation authority that the host or user has withheld. This workflow is
strongest with the three independent passes below. If delegation is unavailable,
complete the local checks and synthesis, disclose the missing independent review,
and do not claim the full deslop pass completed.

## Goals

- Leave the smallest clear diff that still solves the issue.
- Run multiple focused review passes in parallel instead of relying on one final subjective read.
- Preserve behavior while improving readability, type safety, and alignment with repo rules.

## Required review vectors

Launch exactly these 3 parallel subagents as soon as the context bundle is ready. Give all of them the same context bundle, but assign each a different review vector:

1. Rules and documentation conformance
   - Are we following `AGENTS.md`, nested `AGENTS.md`, design docs, and core beliefs?
   - Did we drift from documented repo patterns or ownership boundaries?
2. Type safety and source of truth
   - Are we preserving canonical types?
   - Did we cast, redefine existing types, widen things unnecessarily, or break inference flow?
   - Could a mistake slip to deploy time instead of build time?
   - Prefer compile-time guarantees over runtime defensive programming inside typed repo-owned code. Validate or parse only at untrusted boundaries. Once data has crossed a validator-owned boundary or is carried by an inferred repo-owned type, trust it downstream and do not re-parse it.
   - Use boundary validation only. Do not add defense-in-depth revalidation inside internal TypeScript helpers unless the input is truly untrusted or the operation is irreversible.
3. Overengineering and simplification
   - Did we write more code than needed?
   - Did we create helpers, abstractions, factories, wrappers, or indirection without enough payoff?
   - Could the same result be expressed more directly?

## Required context bundle

Before delegating, collect and pass the exact paths the reviewers need:

- the repository's root guidance file (`AGENTS.md`, `CONTRIBUTING.md`, or equivalent)
- nested guidance files for the changed areas
- the repository's documentation index, planning standard, and design principles when present
- any design document directly relevant to the changed area
- the relevant active implementation plan or working note when one exists
- the changed files and enough nearby context to review them properly

Discover project-specific locations rather than assuming a fixed `docs/` layout. If the
change has a matching plan, tell each reviewer to study it before the focused pass;
plans often carry acceptance criteria absent from the ticket or design docs.

## Delegation protocol

1. Read the context bundle yourself first so the delegation is precise.
2. Spawn the 3 required parallel subagents immediately.
   - Do not wait to run local linting or slop checks before delegating.
   - Use subagents only when host policy and user scope permit delegation.
   - The point is to let the reviewers work in parallel while you do local
     verification.
   - If you explicitly choose subagent model settings, use the smartest model
     available and the highest reasoning effort available. Do not downshift to
     a smaller or faster model for convenience during deslop.
3. Give each agent:
   - the same context bundle, plus any critical user context that is not captured in the files
   - one assigned review vector
   - clear instructions to return findings first, ordered by severity, with file
     references
4. Wait for all review agents to return.
   - While they run, inspect the diff and run any repository-provided complexity,
     duplication, dead-code, or lint-delta check. Discover commands from manifests,
     task files, and project guidance; do not invent a command when none exists.
5. Read all responses and synthesize them into one balanced report with these
   headings:
   - `How did we do?`
   - `Feedback to keep`
   - `Feedback to ignore`
   - `Plan of attack`
6. Prefer the balanced synthesis over any one subagent's extreme take.

## What to fix automatically

If you are in an authorized implementation flow, apply the worthwhile feedback immediately before commit. Prioritize:

- type drift, casting, or duplicated type definitions
- violations of documented repo boundaries or design beliefs
- dead helpers, dead code, debug leftovers, placeholder text
- unnecessary wrappers or indirection that can be removed locally without widening scope

If feedback is speculative, conflicts across reviewers, or would widen scope materially, leave it out and mention it briefly in the synthesis/workpad.

## Steps

1. Gather the context bundle.
2. Launch the 3 required review agents in parallel.
3. While they run, inspect the diff and run the project's narrowest relevant cleanup checks.
4. Wait for their responses and synthesize them.
5. Apply the worthwhile feedback that is clearly in scope.
6. Rerun the narrowest affected validation immediately.
7. Update local workpad or commit text when those files are in the authorized
   implementation scope. Update PR-facing text or any external system only when
   the user has authorized that remote write. Otherwise report the needed update.

## Stop rules

- Do not turn this into a refactor unrelated to the ticket.
- Do not churn stable code outside the changed area just to make it prettier.
- If a cleanup is subjective and not clearly better, leave it alone.
- Do not blindly apply every subagent suggestion.
