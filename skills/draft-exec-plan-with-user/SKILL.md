---
name: draft-exec-plan-with-user
description: Draft or update a checked-in ExecPlan with the user by alternating between repo research, upstream research, and targeted interviewing. Use when the user wants to create, rescue, or improve an ExecPlan in the project's active execution-plan directory and wants a result that is strong enough to check in, not just a loose outline.
---

# Draft Exec Plan With User

This skill exists for collaborative planning, not formatting. Use it when the user wants a new ExecPlan, wants to strengthen an existing one, or wants to rescue a weak draft before it turns into bad tickets or bad code. The output should usually be a checked-in ExecPlan or an update to an existing checked-in ExecPlan. If the work is still too uncertain for that, say so plainly and keep the result framed as a working draft rather than pretending it is ready. Use the example paths and script names as search anchors: locate candidates with `rg --files` and `rg`, then read the matching docs or script definitions to confirm their role. Follow the repository's actual layout and commands; examples do not require creating those paths or assuming those scripts exist.

## Output Contract

By default, this skill should leave the user with one of two things: a checked-in ExecPlan in the project's active execution-plan directory (for example, `docs/exec-plans/active/`) that is strong enough to review and commit, or a specific explanation of what missing truth still prevents that plan from being honest. Do not stop at “good ideas” or “possible structure.” The plan should be self-contained, concrete, and good enough that a future implementer could use it as a real handoff document.

Before you write or update anything, resolve the exact target file. If the user is improving an existing plan, use that file. If this is a new plan, choose a slug that matches the intended work and create it in the project's active execution-plan directory unless the user explicitly wants a lighter working note first.

## Mandatory Reads

Always start from repo truth, not memory. Read:

1. every `AGENTS.md` file in the repo, starting at the project's root `AGENTS.md` and then reading the package- or app-local ones for the surfaces likely to be touched
2. the project's execution-plan standard (for example, `docs/PLANS.md` or `PLANS.md`)
3. the relevant docs in the project's design documentation (for example, `docs/design-docs/`), especially the project's documented design principles (for example, `docs/design-docs/core-beliefs.md`)
4. the strongest nearby ExecPlans; for a concrete example of a strong plan in this repo, read a completed execution plan with a demonstrated end-to-end outcome (for example, a plan under `docs/exec-plans/completed/`) and notice how it handles business proof, preconditions, locked rules, runtime truth, and milestone specificity

If the plan touches a framework or library whose behavior matters to the architecture, research the upstream source of truth as well. For Next.js work in this repo, that means reading the installed Next.js docs first, not relying on memory. For other libraries, prefer official docs or source code. Then translate the important conclusions into the ExecPlan in your own words so the future implementer does not have to repeat that research.

## Modes

Use one of these modes explicitly.

### New Plan

Use this when no checked-in plan exists yet. You are discovering the shape of the work with the user and the codebase at the same time. The job is to turn uncertainty into a self-contained file, not to rush into milestones before the business proof and architecture truth are clear.

### Revise Existing Plan

Use this when a checked-in ExecPlan already exists and the user wants it sharpened, corrected, or updated. Preserve the useful truth already in the file, but do not treat the current wording as sacred if it is vague, stale, or hiding the wrong seam.

### Rescue Weak Draft

Use this when a plan technically exists but would likely create bad tickets or bad implementation. In this mode, assume the current draft is guilty until proven innocent. Rebuild the business story, locked rules, milestones, and proof bar from repo truth and user intent instead of trying to lightly polish weak language.

## Workflow

### 1. Build Context Before Asking Questions

Read the actual seams in the codebase before interviewing the user. Find the real caller, callee, owning package, runtime boundary, validation surface, and current abstractions. The goal is to ask grounded questions, not generic product questions. If the work touches multiple packages or runtimes, write down the current path in your own words before drafting any plan language.

### 2. Ask Only The Questions The Repo Cannot Answer

Interview the user for the things the code cannot tell you:

- what business behavior actually matters
- what proof would make them trust the change
- what shortcuts or temporary assumptions are acceptable
- what future work should be explicitly excluded
- what decisions are already fixed and must not be reopened

Ask a few targeted questions at a time. After each meaningful answer, go back into the code and docs to pressure-test it. The right rhythm is repo research, narrow question, repo research, narrow question. It should feel like investigation, not a survey.

If you need help choosing the next question, read [interview-question-bank.md](references/interview-question-bank.md).

### 3. Freeze The Business Proof Early

Before you draft milestones, make the plan’s big picture concrete. A good plan usually has one human-scale example that makes the proof easy to picture. It should explain the user-visible outcome, the important preconditions that make the proof meaningful, and the tempting wrong interpretation that the plan is not trying to satisfy. If you cannot yet explain those three things clearly, you are not ready to write a strong plan.

### 4. Draft From The Real Skeleton

Do not draft from a blank page in your head. Draft against the project's execution-plan standard and fill the required sections on purpose. The most important sections to get right are:

- `Purpose / Big Picture`
- `Context and Orientation`
- `Locked Rules`
- `Runtime and Data Flow` when runtime behavior changes
- `Plan of Work`
- `Validation and Acceptance`
- the living-document sections

The plan should explain both the business picture and the technical picture. It should say what is true today in the codebase, why that is insufficient, what design rules are already fixed, and what exact proof will show that the new behavior is real.

### 5. Design Milestones Around Proof Units

Milestones should not be generic plumbing steps. A good milestone produces a real proof unit: a visible artifact, a frozen boundary, a clean contract, or an independently reviewable runtime behavior. Good milestones often read in this order:

1. what is true today and why that is not good enough
2. what should exist when this milestone is done
3. what plausible wrong shape should not survive
4. a tiny code vignette when ambiguity would otherwise cause drift

If a milestone still sounds like “thread,” “wire,” “extend,” or “adopt” without making the end state concrete, tighten it or merge it into an adjacent milestone.

For a stronger self-check, read [execplan-rubric.md](references/execplan-rubric.md).

### 6. Use The Repo’s Design Beliefs Aggressively

Read the project's documented design principles before freezing plan language. If the current code is overbuilt, say so. If a wrapper is hiding the useful boundary, say so. If an upstream framework or library already gives the right seam, prefer that documented path over a repo-local invention. The plan should pull the future implementation toward code that is easier to explain, easier to verify, easier to delete, and harder to misunderstand.

If you see recurring traps while drafting, check [common-plan-failure-modes.md](references/common-plan-failure-modes.md).

### 7. Read The Draft Like A Novice Implementer

Before you call the plan good, pretend you are the future implementer with only the working tree and the plan file. Ask:

- Do I know the business behavior I am trying to make true?
- Do I understand the current architecture well enough to change it honestly?
- Do I know which design choices are already fixed?
- Do the milestones tell me what to build, what not to build, and where to stop?
- Do I know what proof I would need to return?
- Would I invent a seam here because the plan stayed too abstract?

If the answer to any of those is “not really,” the plan is not ready yet.

### 8. Confirm Back To The User

Do not silently assume the draft is correct just because it reads well to you. Report back to the user with a compact summary:

- what the plan now says the business outcome is
- what the major locked rules are
- what the milestone sequence is
- what proof the plan expects at the end
- what important assumptions or temporary constants are being relied on
- what uncertainty, if any, still remains

That summary should make it easy for the user to correct the plan without rereading the whole file.

## Stop Rules

Stop and get more clarity before drafting further when any of these are true:

- you cannot explain the business proof in one concrete example
- you cannot describe the current boundary honestly from the code
- you cannot name the important preconditions that make the proof meaningful
- the plan would rely on unstated external docs instead of embedding the needed knowledge
- the milestones still read like abstract plumbing
- the draft is drifting toward wrappers, defensive scaffolding, or repo-local inventions that violate the design docs

Do not fake confidence. A plan that sounds polished but still forces the implementer to invent the seam is worse than an honest draft with one unresolved question.

## References

Use these only when they help.

- [good-execplan-example.md](references/good-execplan-example.md) for a strong repo-local example and what to notice in it
- [execplan-rubric.md](references/execplan-rubric.md) for the quality gate
- [interview-question-bank.md](references/interview-question-bank.md) when you need the next best question
- [common-plan-failure-modes.md](references/common-plan-failure-modes.md) when the draft feels plausible but wrong
