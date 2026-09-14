# Common Plan Failure Modes

Watch for these while drafting. Use these examples as search anchors; confirm matching files, scripts, routes, and workflow states in the current project before using them.

## Business Story Is Too Thin

Bad:
The plan says we are “adding channel continuity” or “supporting dealer-scoped actors” but never gives one simple story that makes the behavior obvious.

Good:
The plan says something like: Bob emails the application, then later sends a Slack message, and the application should answer from the same dealer-scoped contact because both ingress paths resolve through the same actor boundary.

The problem is not missing polish. The problem is that a thin business story leaves the implementer with no human-scale proof to anchor the rest of the plan.

## Current Architecture Is Vague

Bad:
The draft jumps straight to “wire the actor through the channel flow” without saying which route, package, or current call path is actually involved.

Good:
The draft explains what is true today in the real code, names the files on the current path, and says exactly why that path is insufficient for the intended proof.

If the implementer has to rediscover the runtime path from scratch, the plan is not doing enough work.

## Milestones Are Plumbing-Shaped

Bad:
“Extend the shared actor ingress path.”

Good:
“Make the real `caller.agent.stream({ text, actor })` call site visible in the app's server-side chat handler (for example, `apps/web/src/server/chat-bot.ts`), remove helper-chasing wrappers that hide it, and leave one direct path a future reader can understand in one file.”

The smell is not the verb alone. The smell is a milestone that never makes the end state concrete enough to review.

## Proof Conditions Are Hidden

Bad:
The validation says “prove continuity works” but never says that the same contact must already carry both lookup keys for the proof to succeed.

Good:
The plan says plainly that the proof depends on one pre-linked dealer-scoped contact, and that a failed proof may mean the setup is incomplete rather than the implementation being wrong.

When the proof conditions are hidden, every failure becomes ambiguous.

## Wrong Shape Is Never Named

Bad:
The plan says what to build, but never says what nearby overbuilt version should not survive.

Good:
The plan says the intended end state is not “preserve the current wrapper stack and extend it a bit”; it is “delete whatever is not buying clarity and make the real boundary obvious.”

Good plans often need that contrastive sentence because it prevents plausible but wrong implementations.

## Upstream Knowledge Is Not Embedded

Bad:
The draft says “use the Chat SDK directly” or “follow the Next.js docs” without translating the relevant upstream truth into repo-local language.

Good:
The draft explains which documented upstream seam matters, why it is the right seam here, and what the implementation should preserve or avoid because of that.

The implementer should not have to repeat the same research to understand the plan.

## Design Beliefs Are Ignored

Bad:
The draft quietly normalizes extra wrappers, duplicated request shapes, helper layers invented for later, or defensive scaffolding that survives past the change.

Good:
The draft names those shapes as anti-goals and uses the repo’s design docs to push the implementation toward direct, auditable code.

If the plan does not actively resist entropy, the implementation usually will not either.
