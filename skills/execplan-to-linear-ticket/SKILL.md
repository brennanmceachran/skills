---
name: execplan-to-linear-ticket
description: Turn a reviewed ExecPlan into one high-context Linear implementation ticket by default, with optional explicit splitting when truly necessary. Use when the user wants to create, stage, review, or promote Linear tickets from the project's active execution-plan directory or a reviewed working note. Encodes project and milestone resolution, the repo default of one ticket per ExecPlan, concrete end-state issue bodies, expected final shape and code-vignette guidance, banned patterns, and the repo rule that the staging state is staging while the pickup-ready state is live.
---

# ExecPlan To Linear Ticket

Read the ExecPlan first (for example, the matching plan under `docs/exec-plans/active/`). Treat the plan as design truth and Linear as execution truth. Linear should carry execution context, not the whole plan, and it should make the delegated work easier to execute rather than more abstract. The job of this skill is to turn a reviewed plan into tickets that feel clear, concrete, and hard to misunderstand. Use the example paths and script names as search anchors: locate candidates with `rg --files` and `rg`, then read the matching docs or script definitions to confirm their role. Follow the repository's actual layout and commands; examples do not require creating those paths or assuming those scripts exist.

Use the available Linear surface for reads and writes. In a Codex/Symphony
session that may be the repo-local `linear_graphql` tool; in Claude it may be
the Linear MCP connector. Do not assume arbitrary GraphQL unless that tool
exists. If the available Linear surface cannot fetch projects/milestones or
create/update issues, stop and say which capability is missing.

Start from stable planning. If the plan is still moving, tighten the plan first unless draft tickets were explicitly requested. Resolve the Linear project and milestone metadata before creating issues by fetching the actual project milestones first. Then create only executable issues. In this repo, the default should be one ticket per reviewed ExecPlan, not one ticket per milestone. Agent handoffs work better when the ticket carries the full design context and the true end state instead of a thin slice that assumes awareness of sibling tickets. Split the plan into multiple tickets only when the user explicitly asks for that, or when the work truly contains separate independently reviewable proof units that can be implemented honestly without hidden dependency on another ticket's context. If several plan steps will ship in one PR or need one shared mental model to avoid drift, combine them into one issue now instead of pretending they are cleanly separable. Create every new issue in the staging state (for example, `Backlog`) first and only promote the approved implementation ticket into the pickup-ready state (for example, `Todo`). In this repo, the pickup-ready state means pickup-ready now.

When you are doing this conversion with a user in the loop, do not treat ticket creation as the end of the work. Give the user a compact confirmation package that lets them judge the ticket without opening Linear. Tell them which issue was created or updated, what practical value it delivers when complete, what end state is now frozen in the body, and whether you used any notable code vignettes or banned-pattern guidance to keep the handoff sharp. The point is to help the human confirm that the ticket feels right before the team starts coding against it.

## Milestone Rule

Never guess from ticket titles alone. Fetch the actual Linear project milestones first.

Prefer this resolution order:

1. An explicit `Linear project:` line in the ExecPlan.
2. An explicit `Linear milestone:` line in the ExecPlan.
3. A clear working-note instruction that names the exact project and milestone.
4. A single unambiguous match from the fetched milestone list.

If the plan does not name the milestone and there is not exactly one obvious match, stop and ask instead of guessing.

Milestones are metadata, not the default ticket boundary. Do not infer "one ticket per milestone" from the presence of milestones in the plan.

## Grouping Rule

The ExecPlan is the umbrella. By default, Linear should hold one executable implementation ticket for the whole reviewed plan. Use project and milestone for the big containers, and use the title to show which ExecPlan the ticket belongs to.

Prefer short human slugs such as `contact-foundation`, not long file paths. For the default one-ticket path, title it as `[plan-slug] - Title`. Use sequence numbers, `blocked by`, and multiple issues only in the explicit split variant.

## Status Rule

The staging state means drafted, reviewed, staged, not ready for pickup. The pickup-ready state means live. Never use the pickup-ready state as a drafting area.

## Issue Body

Keep issue bodies lean, but do not let them become vague. In this repo, a short ticket that leaves the assignee inventing the seam is worse than a slightly longer ticket that makes the right shape obvious. Every implementation ticket should make it unmistakable what the full end state is and where the work ends. Start with `Implements`, naming the exact ExecPlan. Then state the `Outcome` in concrete terms, point at the minimum `Read first` context, and record the `Locked decisions` that the assignee should not reopen. Use `Scope` and `Not in scope` to make the boundary explicit rather than implied. Keep those sections doing different jobs: `Locked decisions` should preserve choices that are already settled, `Not in scope` should fence off adjacent work that might be tempting, and `Banned patterns` should call out the specific wrong shapes that would violate repo taste or invent the wrong seam.

When the work changes a boundary, a call shape, a proof-critical artifact, or any seam an agent could easily overbuild, include an `Expected final shape` section. In practice this should usually be present for implementation tickets in this repo. This is where you freeze the end state in the smallest honest way. Sometimes that is a short prose paragraph. Sometimes it is a tiny code vignette. A good vignette is literal, small, and high-quality. It shows the consumer call, the callee interface, the resulting artifact, or the proof-critical surface that should exist at the end of the ticket. It should feel like a crisp example of what good looks like, not like a sketch of an entire implementation. Do not use a vignette when prose is already clear enough, and do not write a bad vignette that teaches sloppy patterns, transition scaffolding, or speculative structure. If the shape cannot be shown clearly in a few lines or a short paragraph, the plan is probably not frozen enough to ticket cleanly yet.

Use `Banned patterns` whenever the likely failure mode is predictable from the repo’s design beliefs. In this repo, that is common enough that the section should usually be present for implementation tickets. It should not read like a random blacklist. It should explain which overbuilt or misleading shapes would be plausible here and why they would be wrong for this work. Ground those bans in the anti-shapes this repo already resists, and explicitly lean on the project's documented design principles (for example, `docs/design-docs/core-beliefs.md`) plus the repo rules in `AGENTS.md` when deciding what to call out. In practice that usually means banning extra wrappers, factories, duplicated contracts, helper layers invented for later, new closures or control layers when a direct call would do, backward-compat adapters, dual request or response shapes, legacy-only fallback branches, or transition scaffolding that survives the change. When the clean end state should delete or replace an older path, say that plainly in the ticket so the assignee does not preserve it by accident.

Treat `Stop when` and `Validation` as the practical heart of the ticket. `Stop when` says where the work ends. `Validation` says what proof confirms that the work ended in the right place. Good validation is outcome-shaped and boundary-aware: a visible artifact, a runtime behavior, a trace, a screenshot, a small proof command whose output matters, or a test that proves the repo-owned behavior and the intended seam. More importantly, validation should explicitly prove the ticket's key promises. If the ticket claims persistence, the proof should show persistence. If it claims one exact boundary path, the proof should show that path. If it claims a route is dev-only, the proof should show that too. The point is to make the expected proof feel real to the assignee before they start coding. Do not paste the whole ExecPlan into every issue, and do not confuse CI hygiene with milestone proof.

If you need a model artifact before writing or reviewing tickets, read `references/good-ticket-example.md`. Use it to calibrate tone, shape, and the level of specificity expected in this repo.

## QA Before Promotion

Before promotion, check that the title is clear, the body does not duplicate the whole plan, the ticket still maps cleanly to the PR shape you expect, and the end state is frozen clearly enough that the assignee should not need to invent the seam. Most importantly, check that the ticket is not still described only as plumbing. If it only says "thread", "wire", "extend", or "adopt" without freezing the resulting boundary or proof, tighten the ticket or merge it into a larger handoff before moving it forward. If you are in the explicit split variant, also check that prefixes, sequence numbers, and blockers still match the intended batch. If the ticket is still being reviewed, keep it in the staging state.

If you cannot name the final artifact, the important boundary shape, or the proof in a way that feels concrete and reviewable, stop and get clarity before creating the ticket. That is the point where a ticket stops being a helpful handoff and starts forcing the future assignee to invent the seam.

## Stop Rules

Do not default to one ticket per milestone. Do not split the plan into multiple tickets just because the plan has multiple milestones. Do not create parent issues for plan-only organization unless the user explicitly wants one and it is clearly non-executable. Do not create parked future tickets unless asked. Do not move issues to the pickup-ready state just because they are well written. Do not let Linear become a second design doc. Do not leave the end state implicit when a short `Expected final shape` section or code vignette would prevent drift. Do not write tickets that quietly encourage backward compatibility, parallel shapes, or preserved old paths unless the plan explicitly requires migration handling.
