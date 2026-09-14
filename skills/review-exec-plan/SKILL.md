---
name: review-exec-plan
description: Stress-test a checked-in ExecPlan by running 3 parallel read-only implementation scouting passes with the same source pack and the same instructions. Use when the user wants agents to study the exact plan, repo guidance, relevant docs, code, and any linked references, mentally implement the whole change without editing code, and then synthesize the recurring confusion points, assumptions, ugly seams, likely misses, and major clarifying questions.
---

# Review ExecPlan

Use this skill when the user wants to pressure-test an ExecPlan before implementation or when a draft plan still feels too vague, too risky, or too easy to misread. This is not a surface-level doc review and it is not a code-writing step. The job is to force independent subagents to mentally implement the exact plan all the way to completion, then use the overlap in their scouting reports to tighten the plan.

## What good looks like

Leave the user with:

- 3 independent scouting reports from serious read-only implementation dry runs
- one synthesis of the recurring confusion points, assumptions, missing constraints, likely failure modes, and plan sections that need tightening
- if the user wants plan edits in the same pass, update the ExecPlan only after the scouting reports are in and synthesized

The standard is not "did the plan sound plausible?" The standard is "could a novice implementer land this honestly without inventing major missing seams?"

## Mandatory reads

Start from repo truth, not memory. Read:

1. the exact ExecPlan file under review
2. the repository's root guidance file (`AGENTS.md`, `CONTRIBUTING.md`, or equivalent)
3. nested guidance files for the packages, apps, and docs the plan is likely to touch
4. the repository's planning standard, if one exists
5. the repository's design principles or architecture rules, if they exist
6. any repo docs directly referenced by the plan or clearly relevant to the seam being changed
7. any user-provided URLs or upstream docs whose behavior matters to the implementation

If the plan depends on framework or library behavior, read the current installed or official source of truth before delegating. Honor any repository-specific rule about which docs must be read.

## Build the source pack first

Before spawning subagents, gather a source pack that is concrete enough to force a real dry run:

- the exact ExecPlan path
- the repo guidance files listed above
- the minimum concrete file list the implementation would likely touch
- nearby tests, validators, types, callers, and proof surfaces
- any docs or URLs the plan assumes the implementer would know

Do not hand the subagents only the plan. Also do not lazily tell them to "look around the repo." Give them the real starting files and let them expand outward as needed.

## Delegation model

Run exactly 3 parallel subagents unless the user explicitly asks for a different count, and only when the host's delegation policy and available tools permit it. Skill invocation does not create delegation authority that the host or user has withheld.

Give all 3 subagents the same source pack and the same instructions. Do not split them by slice. Do not split them by angle. The point is deliberate duplicated effort: if all 3 agents get confused in the same place, the plan is weak there. If they diverge, the plan is still leaving too much room for invention.

The duplicated work is the evaluation surface. You are not trying to cover more ground by specialization. You are trying to learn what a full independent dry-run implementation reveals when 3 agents all try to land the same plan from start to finish.

If you explicitly choose subagent model settings, use the smartest model available and the highest reasoning effort available.

If delegation is unavailable, do not pretend three independent reports exist. Complete one thorough local read-only dry run, use the same implementation-path and assumption rubric, and label the result `limited local fallback`. Explain that independence and overlap evidence are missing. Do not make unavailable delegation a reason to skip the useful review.

## Non-negotiable subagent instructions

Every subagent must be told all of the following:

- This is a read-only dry run. Do not edit files.
- Study the exact plan first, not just the code.
- Open every real file you believe you would need to touch.
- Follow types, callers, tests, schemas, runtime boundaries, and proof surfaces until you understand the real path.
- If you get confused, do more research. Read more code, docs, or upstream sources if needed.
- Do not stop at the first unanswered question.
- Make the best assumption you can, document it, and continue.
- Continue all the way to a complete fake implementation in your head.
- As you mentally write code, follow that code into the next code it would force you to touch, then keep going until the whole plan is done in your head.
- If you notice missing information, self-answer the question with an assumption and keep implementing.
- Once you have that fake implementation, review it for missing steps, ugly seams, forgotten migrations, dead wrappers, naming drift, validation churn, proof gaps, and places where the plan stayed too abstract.
- Before you return, inspect your fake implementation for what you forgot, nearly missed, or only noticed once you got close to the end.

The point is to behave like an implementer who must finish, not like a reviewer who is allowed to shrug and hand back open questions.

## Required subagent output

Require every subagent to return the same sections:

1. `Pretend implementation path`
2. `Assumptions made along the way`
3. `Confusion points and decisions forced by ambiguity`
4. `What I forgot, nearly missed, or had to clean up in the dry run`
5. `Places likely to go wrong or be forgotten`
6. `Major clarifying questions` (max 3)

Push for second-order questions only. The right questions are the ones that emerge after the agent has already mentally walked the implementation path and committed to concrete assumptions.

## Main-agent workflow

1. Read the ExecPlan and repo guidance yourself.
2. Build the source pack and explicit minimum file list.
3. When delegation is permitted and available, spawn 3 parallel subagents immediately with the same source pack and the same instructions. Otherwise run the limited local fallback described above.
4. While they run, do your own dry run through the plan and touched files so you can judge their reports against repo reality.
5. Wait for all reports.
6. Synthesize the overlap, not the loudest single opinion.
7. Identify:
   - recurring confusion points
   - assumptions multiple agents had to make
   - places where the agents diverged because the plan left room for invention
   - plan sections that stayed too abstract
   - likely implementation traps
   - tempting wrong shapes the plan should explicitly forbid
   - missing proof or validation requirements
8. If the user wants the plan improved in the same pass, update the ExecPlan with those specifics and keep the result concrete enough that a future implementer should need fewer assumptions.

## Synthesis format

Present the synthesis with these headings:

- `What the plan already makes clear`
- `Recurring confusion points`
- `Assumptions the plan currently forces`
- `Where the agents diverged`
- `Likely implementation traps`
- `Plan changes that would remove ambiguity`
- `Open questions worth user input`

If the subagents disagree, explain the disagreement and which direction best matches the repo rules and design docs.

## Stop rules

- Do not let this degrade into generic brainstorming.
- Do not ask the subagents for surface-level questions before they have completed the mental implementation.
- Do not let them stop at "I would need to inspect more files." Make them inspect the files.
- Do not let them recommend implementations they did not actually trace through the codebase.
- Do not split the subagents into different slices or roles unless the user explicitly asks for that variant.
- Do not update the ExecPlan before the scouting reports have come back unless the user explicitly asks for a lightweight first pass.
- Do not widen scope beyond the plan under review; the job is to make the plan clearer and more honest, not to redesign the product.
