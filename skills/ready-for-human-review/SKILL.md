---
name: ready-for-human-review
description: Build the final reviewer-facing evidence package for a change before moving it into human review. Use after implementation and validation are complete to align the workpad, review request, evidence, and review state.
---

# Ready For Human Review

Package completed work so a reviewer can understand the change, inspect the right seams, and trust the proof quickly. Discover repository instructions, tracker conventions, review templates, workpad locations, required checks, and available evidence/upload tools before acting.

Do not use this skill to finish implementation. If a real blocker appears, record it and return the change to implementation rather than disguising the gap with prose.

## Readiness Gate

Confirm acceptance criteria are complete, required validation is green for the current revision, the branch and review request exist when required, the work item is linked, the workpad matches the final implementation, and returning feedback is summarized and answered on its original threads.

Do not move external state or upload artifacts without user authorization. Discover the configured tracker and review status names; do not assume a vendor or status.

## Evidence By Change Type

- UI: one clear end-state screenshot or short recording; add context or meaningful variants only when useful.
- Runtime: one strong trace, log, artifact, or command result.
- Full stack: one user-facing artifact and one operational artifact.
- Performance or capacity: measured results, comparison conditions, and limits.

Proof should answer a reviewer question. Protect secrets and personal data. For UI capture, start from a recognizable state, perform the changed path deliberately, wait for the result, and leave the final state visible briefly. Use an honest standard desktop viewport; add mobile evidence when responsive behavior matters.

## Review Package

Make the workpad the most complete source:

- reviewer summary
- review focus and exact seams
- addressed feedback for re-review
- validation and what each proof demonstrates
- short manual QA path
- clearly labeled evidence
- known limits

Keep the review-request description aligned but narrower. A useful default is `Implements`, `Out of scope`, `Reviewer guidance`, and `Validation`. Use repository templates when they prescribe another shape. Describe proof of outcome rather than reciting checks already visible in CI.

## Re-review Standard

The reviewer should immediately see what changed since the last pass, where each comment was addressed, and what remains. Do not make them reconstruct the story from the diff.

Upload evidence through the configured attachment mechanism only when authorized. Prefer durable project-visible storage, label artifacts by what they prove, and verify reviewer access. Update the configured review state only when authorized and every gate passes.

Stop when validation is stale or red, required evidence is unavailable, the review request is detached from its work item, or the behavior still needs clearer proof.
