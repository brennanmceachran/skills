---
name: run-a-gauntlet
description:
  Run a gauntlet — an adversarial, evidence-backed hunt for breakage in the
  live customer-facing and employee-facing surfaces, driven as a real shopper against
  real dealers, and ending in a graded report plus landed follow-ups. Use when
  the user asks to gauntlet, hunt for bugs, stress the app, dogfood a dealer
  end to end, ask "is this ready to demo / ship / show a customer", or wants a
  readiness verdict backed by measurement rather than by clicking around.
  Distinct from `full-system-readiness`, which walks a fixed checklist; a
  gauntlet is an open-ended hunt whose value is the findings it did not expect.
---

# Run a gauntlet

A gauntlet is a **hunt for breakage**, driven through the real app against real
dealer data, where every claim is backed by a screenshot, a database row, or a
trace — and where the output is not a bug list but a **graded verdict plus
landed follow-ups**. Use the example paths and script names as search anchors: locate candidates with `rg --files` and `rg`, then read the matching docs or script definitions to confirm their role. Follow the repository's actual layout and commands; examples do not require creating those paths or assuming those scripts exist.

It is worth doing because it finds things no test suite is shaped to find:
config differences between dealers, a model that loops on a contract it cannot
express, a form that books a time in the past, a receipt that says "sent" for a
lead that went nowhere. Every one of those was found this way and none of them
was findable from unit tests.

## What separates a gauntlet from clicking around

Five rules. Break any one and the report is worth less than the time it cost.

1. **Persevere. Never stop at the first bug** — this is what the word
   *gauntlet* means. See [Push through](#push-through-the-defining-rule).
2. **Measure, don't infer.** The screen is the *claim*; the database is the
   *fact*. A form that shows "Request sent ✓" has proven nothing until you have
   looked for the row it should have written.
3. **Classify before you grade.** Most loud findings are not our defects. See
   [Four buckets](#four-buckets-classify-before-you-grade).
4. **Findings you don't land, you lose.** The evidence folder is disposable.
   Code, tests, eval cases, and the project's durable technical-debt backlog (for example, `docs/exec-plans/tech-debt/`) are not.
5. **Reproduce before you repair.** A gauntlet finding becomes a fix the same
   way any bug does — see the project's `AGENTS.md` *Bug Fixes* and
   the project's reproduce-before-repair doctrine (for example, `docs/design-docs/reproduce-before-you-repair.md`).
   No exception for "but I watched it happen."

## Push through: the defining rule

**A gauntlet is a run you finish while taking hits.** Hitting a bug is the
expected outcome, not a reason to stop. The failure mode this skill exists to
prevent is: find something interesting on turn three, start investigating it,
start fixing it, and never see turns four through forty.

So when something breaks:

1. **Log it where you are** — what you did, what you expected, what happened,
   the screenshot, the seam if it is obvious. Enough for someone to pick it up
   cold. Two minutes, not twenty.
2. **Do not diagnose it now.** Note a hypothesis in one line if you have one.
   Resist reading source to confirm it — that is the trap.
3. **Do not fix it now.** Not even a one-liner. A fix mid-run changes the system
   you are measuring and every later finding is against a build that no longer
   matches the report.
4. **Route around it and keep going.** Blocked on one form? Go to the next one.
   Blocked on one dealer? Switch. Only a truly impassable break ends the run,
   and then you say so and pivot to the other dealer.

**Then investigate in one pass, after the run.** This is not just discipline
about time — the retrospective is where five separate mechanisms collapse into
two ideas, and you cannot see that shape from inside the third fix. One run
found five defects that turned out to be *one transition written four times,
correct in only one of them*. Fixing them as they appeared would have produced
four patches and no insight.

**Then fix, understanding what you are fixing.** Reproduce before you repair
(rule 5). Same bar as any bug: red test first, on the invariant, through the
real path.

The sequence is **hunt → log → retrospect → fix**, and the whole value is in
keeping those four apart.

## Set up the run


Start the project's complete local development environment using its canonical entrypoint (for example, `pnpm dev`).
Before driving the UI, record the resolved startup/status commands, approved
fixture pair, browser entry URLs, tool registry, persistence access, and trace/log
access in the run notes. Resolve these from `AGENTS.md`, scripts, schemas, and
runtime settings; never substitute an example value for an unresolved dependency.
If evidence access is missing, continue the reachable checks and mark the affected
claims unverified; do not infer a passing database or trace check from the UI.


- **Real model-provider credentials in the local environment configuration are mandatory.** Without them every
  surface loads and the *first chat send* fails with
  a model-provider authentication error.
- **Never enable a deterministic model stub or performance-harness mode** to work around that. It swaps the assistant
  for a deterministic stub, and you will be evaluating nothing.
- Check the local development environment's status to identify its services and URLs (for example, `pnpm local:status`).

**Reset the demo threads before you start. Every run.**


Reset the demo conversations with the project's canonical fixture/bootstrap command (for example, `pnpm demo:bootstrap --reset-conversations`).


Without an explicit reset, the normal bootstrap **preserves** existing threads — deliberately, so
normal development startup does not delete a conversation you were mid-way through. That is the
right default for development and the wrong one for a gauntlet: you inherit the
last run's memory, the assistant answers from turns you never sent, and you
cannot tell a real finding from a stale one. A first message that lands in a
thread with history is not a first message.

Do it after the stack is up and before the baseline screenshot, and again
between the two dealers if you want each one's first turn to be a real cold
start.

**If the seeded configuration changed since you last bootstrapped, also
reset the seeded authored UI configuration.**


Reset both demo conversations and seeded authored UI configuration with the project's bootstrap command (for example, `pnpm demo:bootstrap --reset-conversations --reset-widgets`).


The widget seed is insert-only, on purpose — normal development startup must never silently
replace what a manager published through the configuration UI. The cost is that a database
seeded once **can never show a change to the authored openings**: the fixture is
offered, the conflict clause declines it, the log honestly says "preserved", and
you gauntlet last month's buttons while reading this month's code. That is a
false negative aimed straight at the entry actions, which are the first thing
this skill tells you to screenshot.

Confirm the reset drops and republishes only approved demo dealers' authored UI rows. If you
authored something through the configuration UI yourself and want to keep it, skip the authored-UI reset
and know that you are testing the old opening.

### Which dealers — approved demo fixtures only, exactly two, deliberately different

⚠️ **Gauntlet only explicitly approved synthetic demo dealers.** Treat every other seeded dealer as a
**real dealership** — seeded entries can represent real businesses with real
inventory behind a real provider account. A gauntlet is an adversarial hunt that
submits forms, starts leads, and books appointments; none of that belongs
anywhere near a real dealer's data or their provider account. This is a hard
line, not a convenience. (A dealer reserved for the e2e lane is *also* a test fixture, so
touching it can break tests too — but that is the lesser reason.)

Read the approved demo-dealer allowlist from the project's test-fixture group
(in the canonical seed catalog, for example `packages/db/src/seed.ts`). Map the
contrasts below to actual approved fixtures by reading their effective settings;
the examples describe test roles, not a catalog to seed or names to search for.

**Drive exactly two per run, chosen because their settings differ.** Two is the
minimum that can show a divergence and the maximum that fits one careful pass —
the highest-value finding class in every run so far has been *per-dealer config
divergence*, which is invisible with a sample of one and gets shallow at three.

Pick the pair by capability, not by name. The gates live in
the project's capability-gate implementation (for example, `packages/tools/src/tool-availability.ts`) and read the dealer's
resolved provider settings snapshot:

| Capability | Gated on |
|---|---|
| Trade-in | the supported trade-estimate provider mode |
| Test drive | whether test-drive booking is active |
| Service booking | whether service booking is enabled |
| Payments **prequal** | the finance prequalification mode |
| Payments **application** | the finance application mode |
| Payments (the form itself) | the project's documented base-form gate policy |

**Read both dealers' settings before you start** and write the pair down in the
report. A good pair differs on at least one form gate — one dealer who supports
trade-in against one who does not proves the withholding path is the gate
working rather than a gap. Runs that picked two similar dealers found
per-dealer bugs late or not at all.

⚠️ **Trace which source owns each capability gate before choosing fixtures.**
For example, a fixture may publish a booking button while an external scheduling
service reports that booking is unavailable. Inspect the effective settings and
capability-gate implementation to establish which source controls availability.
Changing a fixture exercises only the settings that fixture actually controls.
Verify that an authored action is withheld when its effective capability is off,
and available when it is on; do not mistake an absent action for a rendering bug.

Inspect what is seeded in the project's synthetic-surface fixture catalog
(for example, `packages/validators/src/demo-surface.ts`). Use this hypothetical
contrast matrix to select exactly two approved fixtures for the current run:

| Dimension | Configured fixture | Contrasting fixture | What to verify |
|---|---|---|---|
| Authored opening | Published actions and introductory content | Default or minimally configured opening | Both configured rendering and the empty/default state work |
| Capability gate | A form action is authored and its capability is enabled | The same action is authored but its capability is disabled | The effective gate controls availability |
| Agent skills | A task-relevant skill is enabled | That skill is absent or disabled | Skill loading follows configuration |
| Agent safeguards | A relevant safeguard is enabled | That safeguard is disabled | The same prompt exercises the intended policy difference |
| Agent knowledge | Relevant reference content is available | That content is absent | Answers are grounded when possible and honest about missing information |
| Presentation | An action appears as a prominent card | An equivalent action uses another supported presentation | Presentation changes preserve the intended action |

These are dimensions to inspect, not a claim that one pair covers every contrast.
Prioritize a real capability-gate difference and configured-versus-bare behavior;
record which other differences the chosen pair covers and which remain untested.
Run comparable prompts and inspect tool invocations, loaded skills, safeguard
behavior, knowledge use, and rendered actions against each fixture's settings.
If several settings differ, trace a surprising result to its controlling setting
before attributing the cause. Do not invent fixtures to make this matrix fit.

Their inventory and settings are real provider data, so richness varies and a
thin dealer produces boring, unrepresentative failures. Check before committing
to a pair.

⚠️ **Never call the upstream provider API directly with a script.**
Diagnose through the running customer-demo flow, an in-page `fetch`, or server/DB
logs.

**Drive it as two isolated actors**, in separate browser sessions (see the
`agent-browser` skill): a **shopper** in the customer-demo surface (for example, `/demo`), and an **employee** at
the employee sign-in surface (for example, `/sign-in`) who must select a dealer first. The employee side is where you catch
what the dealer does and doesn't receive.

**Screenshot the widget open before you type anything.** That frame is the
baseline every later "the card landed somewhere awkward" claim is measured
against, and it costs one call. You cannot describe drift from a state you never
captured.

## Put on a persona

**Drive as a person, not as a test harness.** A harness sends the shortest
string that reaches a tool. A shopper says "my lease is up in March and I've got
two kids and a dog" and expects that to have meant something three turns later.
The gap between those two is where most findings live.

Decide before you start, and hold it for the whole run:

- **Who** — commuter replacing a dying Civic; family that needs a third row;
  someone whose lease ends in nine weeks; a service customer who is annoyed.
- **A budget, and how they say it.** "Around $400 a month" and "under $35,000"
  are different constraints on the same wallet and travel through different
  parts of the filter contract.
- **A real constraint that should persist** — a trade-in they still owe on, a
  commute distance, needing it before a date.
- **How much they volunteer.** People do not answer the question asked; they
  answer a nearby one and add something unprompted.

Then **stay in character when it gets annoying.** Change your mind about the
budget mid-form. Ask "wait, what was that first one again?" Give a phone number
formatted `(555) 123-4567`. Type a bad email, then fix it. Clear a field you
already filled. Answer a picker by typing prose instead of tapping. These are
ordinary customer behavior and each has produced a real defect.

**Type text and click buttons — use both.** Suggestion chips, picker options,
"See payments", receipt rows, "Show earlier dates", the composer. A path only a
click reaches is a path only a click tests, and vice versa: a form question
answered by typing goes through validation that tapping skips entirely.

## Cover every tool, and the combinations

A gauntlet that only browses inventory has tested a fraction of the surface. The
run should exercise **all display tools** and, more importantly, **the seams
between them** — a card that renders fine alone can land badly under a form, and
two display tools in one turn is a layout case nothing else produces.

Identify the named tools in the project's canonical tool registry (for example, `packages/tools/src/index.ts`). Aim to touch each family:

- **Display** — inventory-results display, vehicle-details display,
  dealer-offer display, form display. These are what the customer
  actually sees; every one needs eyes on a screenshot.
- **Inventory reads** — inventory search, inventory facets,
  grouped inventory lookup, vehicle-detail lookup,
  vehicle lookup by identifier.
- **Dealer facts** — business-hours lookup, business contact lookup,
  special-offer lookup, postal-region lookup.
- **Money** — payment-option lookup, secondary payment-options lookup, trade-estimate lookup.
- **Service** — service-option lookup, service-availability lookup,
  service-offer lookup.
- **Knowledge and handoff** — knowledge search, skill loading,
  customer-context loading, handoff preparation, one-off messaging.
- **All four forms** — trade-in, payments, test drive, service booking, subject
  to what each dealer's gates allow.

**The combinations are the point:**

- Two display tools in one turn — cards *and* a details view.
- A form opened while cards are already on screen; then scroll.
- Ask a dealer-facts question mid-form ("wait, are you open Saturday?").
- Complete one form, then start another in the same thread.
- Follow a specials card into a payments quote into a test drive.
- A question that should need knowledge lookup *and* inventory in one turn.

**Build the ledger as you go** (see below). At the end, diff the tools you
actually triggered against this list and say in the report which ones the run
never reached — an untouched tool is uncovered surface, not a passing one.

## Drive it with intent

Bias prompts toward the classes that have actually produced findings:

- **Multi-constraint requests** — "used SUV under $40k with AWD". Three at once
  is where filters get silently dropped.
- **Constraint combinations that are upstream-impossible** — "finance a CR-V
  under $40k". *The most valuable prompts in any run.* A contract the model
  cannot express is a contract it will loop on.
- **Superlatives** — "newest", "cheapest", "best fuel economy". Forces a
  sort-vs-filter decision.
- **Two-clause requests** — "what are Saturday service hours, and book me an
  oil change". Watch whether both halves get answered.
- **Mid-form interruptions.** Start a form, ask something unrelated, come back.
- **Reopen an answered row. Then reopen it again.** Second taps are where
  durable-form state goes wrong, and a receipt row can always be tapped twice.
- **Follow-ups that depend on the previous turn** — "which of those has the
  best mileage". Tests whether it re-reads its own results or re-searches.
- **Go past inventory into all four form surfaces** — trade-in, payments, test
  drive, service booking. Runs that stop at browse miss the commercially fatal
  bugs, which all live in forms.
- **Reload mid-flow. Switch dealers and switch back.** Persistence is where
  this system is strongest; confirm it rather than assuming it.
- **Render every widget style.** Inline, takeover, sidebar, workspace, floating.
  Defects have been style-specific.

## Capture evidence as you go

Three sources, and the discipline is to correlate all three rather than trust
any one.

**Screenshots — and you must actually READ them, not just save them.** This is
the rule most easily skipped and the one that finds the most. An accessibility
snapshot will tell you a card exists; it will not tell you the card animated
into an awkward spot, that the header is clipping its own text, that a receipt
row is cut off, or that there are 432px of dead space between the last line and
the suggestion chips. Nothing but looking finds those, and every run has
produced several.

So: **screenshot after every meaningful step, open the image, and describe what
a customer would see.** Not "the card rendered" — *is it in a sensible place, is
anything overlapping, is anything cut off, does the eye land where the action
is, is there a wall of grey chips?* A step you screenshotted and did not look at
is a step you did not test.

Then **measure what you suspect.** The image tells you where to look; computed
styles tell you whether you are right. A layout claim in a report needs a
number, not an impression — `preview_inspect` or the equivalent, never squinting
at a picture. Findings phrased as "~450px dead gap (demo detail card)" survive
review; "felt spacious" does not.

Watch specifically for what only eyes catch: raw enums reaching the customer
(`DROPOFF`), a VIN where a car name belongs, clipped or overlapped chrome,
cards that land off-screen after an animation, duplicate identical cards, and
anything that appears while a form is collapsed or scrolled away.

**Persistence — the tool arguments are where the model's judgment lives.** A turn
can read perfectly in chat and have discarded a constraint three layers down.
Use the project's supported database access path, not an unconfigured host client:


Query the local database through its runtime container using the project's resolved connection values.


Identify the records that prove the request, the attempted operation, and the
durable business outcome. Inspect message parts and tool invocations for actual
arguments and results, workflow snapshots for form state, and lifecycle records
for downstream effects. Resolve their actual storage names from the project.
Useful Mastra search anchors include `agent.mastra_messages` (message parts such
as `parts[].toolInvocation`, plus assistant cost metadata) and
`agent.mastra_workflow_snapshot` (persisted workflow/form state, often keyed by
`run_id`). Business-effect anchors include `conversation_lifecycle_entries` and
`contact_identifiers`. Confirm the installed adapter's schema and message format
before querying; these examples locate evidence, not a required storage layout.
For a hypothetical booking, correlate the conversation or trace ID with the
booking tool invocation and resulting reservation. Check that the requested time
survived into the tool arguments and the stored record. A logged tool attempt or
completed workflow does not by itself prove that a reservation was created.

**Trace and log backends**, through the project's resolved local observability endpoint:


Fetch the trace by its ID through the project's local observability endpoint.
For Grafana/Tempo, a useful route example is
`/api/datasources/proxy/uid/tempo/api/traces/<traceId>` on the resolved Grafana URL;
confirm the datasource UID. Search agent spans using the actual recorded name
(for example, `invoke_agent Assistant`) and correlate Loki logs by trace ID.


Query the canonical agent-invocation span for a customer turn. Logs are how
you prove a *negative* — that a retry card blaming a provider was shown after
**zero** provider calls.

**Build the tool-call ledger for the whole run.** One table: time, tool,
outcome. It is the cheapest artifact that produces the highest-value findings —
six identical inventory-results display calls in one turn is a finding you
cannot see any other way.

## Verify dealer-side, not just customer-side

The single most important habit. Customer-visible success is not evidence of
anything. For every completed form, go look for what it should have written:

- new contact-identity rows — or their absence
- lead / appointment lifecycle events in the conversation lifecycle store
- whether a destination table exists in the schema **at all**

For example, a booking flow might display "Confirmed" even though no reservation
was saved. Verify the reservation in the receiving system and confirm that the
operator can find it. Apply the same check to leads, contacts, and other form
outcomes: the success message proves what was displayed; the record and the
operator's view prove whether the intended handoff actually happened.

## Four buckets: classify before you grade

Every finding is exactly one of these, and getting this wrong is how a report
loses credibility:

| Bucket | What it means | Where it goes |
|---|---|---|
| **Our code defect** | We do the wrong thing with correct inputs | Fix it, with a red test first |
| **Provider passthrough** | We faithfully render what the provider gave us | *Usually not a bug.* Note it; consider an escape hatch |
| **Model judgment** | The model decided something bad with correct tools | Eval case — **never** a code fix |
| **Product / design call** | Neither wrong nor decided | Back to the owner as a question |

**Prove the bucket before you assign it.** For example, a sparse service menu
might faithfully reflect an upstream response containing only one option.
Compare the provider response, tool result, and rendered menu before deciding
whether options were lost in our code or were never supplied. Compare the two
fixtures' effective settings when their results differ.

If the evidence supports passthrough, say so explicitly and retain any separate
product question about how to explain limited availability to the customer.
A report that distinguishes these causes is more useful than one that labels
every disappointing result a code defect.

**Model findings are out of scope for code fixes.** We can guide the model, not
control it. Route them to the eval lane in a separate note (with trace ids and
verbatim customer turns) and say so explicitly in the report, so nobody reads a
model finding as unfixed code. Per the project's evaluation guidance (for example, `packages/agent/evals/AGENTS.md`), do not
tune the resulting eval cases toward a perfect score.

**But a contract that paints the model into a corner is our bug.** If the
schema cannot express "under $40k on finance", the model's only options are a
rejected call or a dropped constraint. That is a code defect wearing a model
costume.

## Grade by commercial consequence

Severity is what it costs the customer and the dealer, not how loud it is:

- **CRITICAL** — stops a customer buying or servicing a car, or loses the
  dealer a lead. Lead volume is the thing we get fired over.
- **HIGH** — real damage a customer or dealer would notice and resent.
- **MEDIUM** — case by case.
- **LOW** — leave it unless it is genuinely one line.

Remember who the users are: **shoppers will not refresh to fix a bug, and
dealers will fire us if lead volume drops.** A silent wrong-name lead outranks
a visible crash.

## Write it up

Structure that has worked, in order:

1. **Header** — date, dealers, surfaces, instance id, where the screenshots are.
2. **Severity sections** (CRITICAL / HIGH / MEDIUM), each finding with its seam
   (`file.ts:line`), its reproduction, and its evidence.
3. **`MODEL / PRODUCT — noted, not fixed`** — kept visibly separate.
4. **`What works — verified, not assumed`** — this section is what makes the
   report honest rather than a hit piece. Say what you *measured* working:
   reload persistence, atomic dealer switch, zero 5xx across N spans, honest
   validation copy.
5. **Report card table** — one row per area, a grade, and a **"why"** column.
6. **What is actually left** — a numbered list, strikethrough for shipped.

**Correct in place, never rewrite history.** When a finding is reclassified,
leave the original text and mark it inline:

```markdown
### H-4 — Demo G service form omits its own brand

> **RECLASSIFIED → MEDIUM (provider data, with an escape hatch).** We hardcode
> nothing. See Addendum §3.
```

Then add a **revised grade table with a "Why it moved" column**, keeping the
original below it. A reader needs to see that the investigation changed the
answer — that is the evidence the process works.

**Say plainly what you could not verify.** "`finishReason` is not on the spans
queried in this run; earlier notes quoting it came from a different source and
could not be re-verified" is worth more than a confident sentence you cannot
back.

**State the sample size, and the bias.** A gauntlet is a breakage hunt, so the
bad column is thick and well-evidenced and the good column is under-sampled by
construction. Say so. Flag 1-of-1 findings as 1-of-1.

## Land the findings — the step that is actually the point

**The gauntlet evidence directory is gitignored and never gets committed** — not the
screenshots, not the recordings, not the report. A run's evidence is how you
figure something out; once it is figured out, the finding is the artifact. Three
runs' worth of dossiers have now been deleted, and each time the residue in
the project's durable technical-debt backlog was the thing that mattered.

Write every measurement to survive that from the first line: a number, a seam, a
file and line — never "see screenshot 47". A finding that cannot be acted on
without an image is not written down yet.

(The weight is not free either. In one run the Docker build context was `COPY . .`, so that
run's PNGs were enough to take CI's production runtime proof to `no space left on device`
— a failure that names a tar-split temp file and so reads as infrastructure.)

The evidence folder gets deleted. Everything that matters must outlive it:

- **Code defects** → a red test that fails for the real reason, then the fix.
- **Model findings** → eval fixtures, citing the trace id and the verbatim
  customer turn, in the project's evaluation fixture directory (for example, `packages/agent/evals/`).
- **Anything not fixed now** → a dated file in
  the project's durable technical-debt backlog with its
  seam and its evidence, listed in that directory's index. Substantial
  work gets an ExecPlan instead — see the project's execution-plan standard (for example, `docs/PLANS.md` or `PLANS.md`).
- **Design questions** → asked of the owner explicitly, in the report, as an
  owed decision. Do not decide them yourself.

**Do not get into a loop of finding and fixing.** Hunt broadly first, write the
findings down, then step back and fix in one pass — the retrospective is where
five mechanisms collapse into two ideas, and you cannot see that from inside
the third fix.

## Gotchas worth knowing before you hit them

- **If bare `curl` gets a 406 from an upstream provider CDN's UA filter**, send a
  browser user-agent before concluding an asset is missing.
- **A benign `ResizeObserver loop completed with undelivered notifications`
  drives a user-visible "1 Issue" badge.** Not a real error.
- **Duplicate identical tool calls in one turn** are invisible in chat and
  obvious in the ledger. Always build the ledger.
- **The receipt is not the record.** Check dealer-side.
- **Screenshots in `/tmp` are invisible to the user.** Put them somewhere they
  can be linked, and describe the measurement rather than relying on the image.
