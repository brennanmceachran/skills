# Context handoff

Read this before substantial delegation. The initial handoff must let a capable
worker make the intended decisions without reconstructing the parent's conversation.
Follow-ups should carry the changes since that handoff, not repeatedly summarize it.

## What crosses the boundary

| Launch                                                         | Conversation available to worker                                                            | What the new prompt must supply                                                                                            |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| Native conversation fork                                       | History copied through the fork point, subject to the harness's history/compaction behavior | Specific assignment, latest steering not in the fork, scope, authority, deliverable, and current repo/tool state           |
| Fresh CLI worker, including Codex to Claude or Claude to Codex | No parent conversation; only supplied input and independently loaded repo/config context    | Complete initial handoff plus accessible supporting history and evidence                                                   |
| Resume an existing worker                                      | That worker's own previous conversation                                                     | New decisions, corrections, changed files/evidence, remaining work, and any changed authority                              |
| Fresh independent reviewer                                     | Supplied requirements and evidence, without the implementer's entire discussion by default  | Full user intent and constraints, review scope, evidence, and unresolved questions; label the author's theories separately |

A conversation fork is a snapshot, not a live subscription to the parent. A Git
worktree is a filesystem checkout, not conversation history. Neither preserves
browser tabs, shell variables, live processes, connector sessions, or tool access
as usable worker capabilities merely because the conversation mentions them.
Shared files remain live and can change after a fork; record the reviewed revision
and coordinate writers separately.

Our `claude --print` and `codex exec` launches are fresh workers. A Codex thread ID
does not make Claude able to resume that thread, or vice versa. Native fork/resume
features operate on their own supported session stores. Do not imply a cross-agent
fork unless an actual history transfer has been performed and verified.

## Carry intent, evidence, and provenance

Make the handoff exhaustive about task-relevant meaning. Preserve the user's
outcome, reasons, corrections, non-goals, and unresolved choices, including those
that never entered a checked-in plan. Quote exact wording when interpretation or
taste matters. Distinguish user requirements, coordinator decisions, observed
facts, hypotheses, and proposals awaiting approval. Mark superseded decisions.

Use one initial `prompt.md` as the authoritative working brief. Keep supporting
material beside it only when needed: `history.md` for available relevant exchanges,
a diff snapshot, screenshots, logs, or a source index. Include task-critical facts
in the brief itself; links are for depth and evidence, not a substitute for stating
the assignment. Do not impose a small word limit on the context handoff. Bound the
requested response separately without suppressing material findings.

For heavy implementation or consultation, preserve available relevant history as
supporting material so the worker can check the coordinator's interpretation. A
full available task transcript can serve this purpose; index the important turns
and explain which decisions are current. Exclude unrelated conversations and
credentials. Export user-visible discussion and useful evidence, not private
reasoning or a dump of internal tool envelopes. Label summaries and excerpts as
such; disclose omitted/truncated history and do not claim completeness without it.

For independent review, retain every relevant user requirement and correction but
separate them from the implementer's preferred answer. Supply primary evidence
before speculative diagnoses. Independence means freedom to reach a different
conclusion, not withholding the context needed to judge the change.
Include the implementer's result as a labeled author account when useful, not as
the verdict to confirm. Ask the reviewer to assess acceptance criteria directly.

Before dispatch, check: could the worker explain what the user wants, why prior
approaches were rejected, what it may change, and what would count as success?
Verify that linked files exist and are readable with its actual tools. Screenshots
and recordings need accessible artifacts; a browser URL alone does not transfer
an authenticated browser session. Explicitly name missing evidence.
Check access against the actual launch directories and available integrations,
not just the coordinator's ability to open a file. Use the runbook's standard
artifact directories and environment preflight.

Delegate ownership of an outcome: investigation, implementation, local verification,
and iteration within the assigned area. Do not reserve ordinary shell or browser
work to the coordinator by default. State real constraints and shared-resource
ownership, then let the worker choose its approach. Include acceptance details
that affect decisions; let it discover routine dimensions and implementation facts
from the repo instead of expanding every brief into an exhaustive specification.

## Initial handoff template

Fill this with concrete content. Remove inapplicable sections for small tasks; do
not send empty headings or generic instructions in place of the real assignment.
Even a short brief must explain how to ask back: return `NEEDS_INPUT` with the
blocking question and completed work, then end the turn for coordinator reply.

```markdown
# Assignment: <specific outcome for this worker>

## User intent

<The broader task, why it matters, and this assignment's contribution.>
<Relevant exact user requests and corrections, in order.>
<Success from the user's perspective; non-goals and constraints.>

## Current understanding

<Accepted decisions and their reasons; who decided them.>
<Rejected/superseded approaches and why; unresolved choices.>
<Separate verified facts from hypotheses and proposals.>

## State at handoff

<Current cwd, HEAD SHA, branch or detached HEAD, relevant dirty/untracked files.>
<Work completed, work remaining, and ownership of existing edits.>
<Relevant runtime state, URLs, services/processes already running.>
<History included: source session/turn range if available, capture point,
summary vs exact messages, known truncation or missing history.>

## Your assignment and authority

<Consult, review, or implement; concrete questions or behavioral requirements.>
<Writable scope, read-only scope, non-goals, and decisions you may make.>
<Decisions requiring a response from the coordinator before proceeding.>
<Other active workers and file/command ownership that affects this assignment.>
Perform this assignment directly; do not delegate it onward or back.
<Applicable restrictions on commits, branches, publishing, and external actions.>

## Source material and evidence

<Ordered source index: absolute path or usable URL, what it proves,
whether current, and which portions must be read before acting.>
<Root/owning-area AGENTS.md, relevant plan/ticket, design docs and skills.>
<Diff/base scope, untracked files, reproductions, actual command results.>
<History, screenshots/interaction captures, unresolved evidence gaps.>

## Acceptance and verification

<Observable behavior or decision criteria, with concrete examples.>
<Exact checks assigned to you and checks owned by the coordinator.>
<UI states/viewports/interactions or real runtime boundary where applicable.>
<What evidence the result must include; do not claim unrun checks passed.>

## Tools and coordination

<Auto mode and normal tools by default; actual directories and integrations.>
<Runtime/browser/verification ownership and any real capability gaps.>
<Parent capabilities you do not inherit; how requested evidence is supplied.>
<For a blocking question or denied required dependency: return NEEDS_INPUT with
the question, why it matters, and completed work. The coordinator relays the answer.>

## Deliverable

<Start by stating the assigned outcome and important assumptions in your own
words. Then provide the concrete output and evidence at the requested detail.
Surface mistaken premises, unresolved questions, and evidence limits.>
```

For **consultation**, make the question decisive: which boundary, contract, or
design should we choose and why? Give alternatives and decision criteria without
requiring agreement with the coordinator. Ask for consequences and what evidence
would change the recommendation.

For **review**, identify the requested behavior and exact change being assessed.
Ask for demonstrated defects, file references, impact, and missing verification;
separate risks from proven failures. Do not ask the reviewer to justify approval.

For **implementation**, describe end-state behavior, contracts, integration points,
and examples of acceptance. Give the worker room to solve within those boundaries;
do not replace the problem with an unexplained list of edits. Include earlier
failed attempts so it does not repeat them.

Ask the worker to state its understanding before substantial work and include it
with the result so misinterpretation is visible. This is not an automatic approval
pause. When a major decision is unresolved, use a read-only consultation first and
resume with the decision before authorizing the implementation stage.

## Follow-up template

Resume the explicit worker session. It remembers its own conversation but does
not know what happened in the parent or shared files since it last ran.

```markdown
Continue assignment <name> from handoff <capture point>.
User/coordinator decision: <new direction, with source and reason>.
This supersedes: <specific earlier instruction or assumption, if any>.
Changes since your last turn: <files, evidence, runtime, other workers>.
Remaining assignment: <the exact next outcome>.
Scope/authority changes: <changes, or explicitly unchanged>.
Return: <result/evidence required, including unresolved blockers>.
```

If compaction lost material context, restore it in the existing worker. If resume
fails and a fresh session is needed, give it the complete current handoff, not
only the last correction.

## Reading the parent and asking back

Use a supported read-only history API in the coordinating harness when available.
In Codex desktop, `read_thread` can retrieve messages; follow pagination and inspect
coverage/truncation. Export relevant user/assistant text and evidence to the handoff
files. Include current steering explicitly even if it is missing from stored history.
Do not resume or fork the live parent merely to inspect it.

Do not assume the child has the coordinator's parent-history connector. Inspect
available integrations before claiming access. A source session ID is provenance,
not an access mechanism. A shell helper can transform an explicitly
exported transcript into indexed context, but it cannot manufacture that access.
Do not scrape guessed application databases/session paths or add a message service
as a substitute for a verified interface. If history retrieval is unavailable,
provide available context and say what is missing.

The current CLI command consumes a prompt file and closes input. Streamed output
provides progress, not bidirectional messaging. When blocked, the worker returns
`NEEDS_INPUT` with a concrete question and stops. The coordinator answers in a
follow-up and resumes the same worker. A required missing reference or denied
required operation blocks dependent work; an incidental convenience denial does
not. Report it and complete unaffected work without repeated denied calls.

The coordinator's tracked wait returns when the worker ends its turn. Resolve the
question from existing authorization/context first. If a user decision is needed,
relay the question through the parent's user-input tool or conversation, with the
worker's reason and relevant evidence. Keep the worker's explicit session ID and
resume after the answer; elapsed time is not an answer. This does not require
creating another user-facing task or asking the user to operate the child CLI.

If the parent receives a correction that
invalidates ongoing edits, stop the affected worker through its tracked process,
inspect partial work, and resume with the new instruction before editing its files.
Routine additions can wait for the next turn. Do not type plain text into closed
stdin and assume it reached the model.

Record user steering received during each active assignment. At collection,
compare the result against current intent, not just the launch brief. Correct
limited drift by resume; if the assignment itself changed, issue a fresh complete
handoff and reconcile partial edits before starting another writer. Do not blindly
delete worker changes or accept a successful result for a superseded assignment.

Native subagents may have supported send-message tools; use those only when they
can actually address the intended coordinator. Claude's own session messaging is
not automatically Codex messaging. The CLI relay above is the default. A host using
Claude Agent SDK user-input callbacks and Codex app-server turn/input APIs could
support live interaction, but this skill does not install or claim that bridge.

Reference: [Codex app-server thread read/fork/resume APIs](https://learn.chatgpt.com/docs/app-server#api-overview).
