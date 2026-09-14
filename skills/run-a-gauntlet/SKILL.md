---
name: run-a-gauntlet
description: Run an adversarial, evidence-backed hunt for unexpected breakage across a live product, then classify findings, grade readiness, and preserve actionable follow-ups. Use for dogfooding, demo or ship confidence, and open-ended bug hunts; use full-system-readiness for a fixed checklist.
---

# Run A Gauntlet

A gauntlet is an open-ended hunt for breakage. Drive the real product like a human, correlate visible claims with system facts, finish the run before repairing defects, and produce a graded verdict whose findings survive the disposable evidence folder.

## Five Rules

1. Persevere past the first bug.
2. Measure rather than infer: the screen is a claim; persistence, events, logs, traces, and downstream effects establish facts.
3. Classify before grading.
4. Preserve findings in the report, and in code, tests, evaluation cases, tickets, or durable project notes only when the task authorizes those changes.
5. When repair is authorized, reproduce through the real path before changing code, following project policy.

Keep the sequence `hunt -> log -> retrospect`, followed by `fix` only when the user requested repair or the gauntlet is part of an already-authorized implementation flow. During the hunt, log enough to reproduce, add at most a one-line hypothesis, route around the failure, and continue. Mid-run fixes change the system being measured and hide cross-cutting patterns.

## Prepare Safely

Read repository instructions and discover the canonical runtime command, safe fixtures, reset procedure, test accounts, observability access, data inspection path, product capabilities, and evidence location. Never substitute a fake model, stub provider, or test mode when the purpose is to evaluate real behavior unless the user explicitly asks for that mode.

Use only environments and entities explicitly safe for adversarial testing. A gauntlet may submit forms, trigger messages, schedule actions, or write records; never aim those actions at real customers, businesses, accounts, providers, or production data without explicit authorization. Prefer fictional fixtures such as `Northstar Bikes` and `Harbor Books`.

Choose at least two deliberately different configurations when configuration divergence is a risk and the environment supports it. Select by capability differences, not by name. Record the tested matrix and verify the fixture state is fresh enough for a cold-start claim. Drive distinct roles in isolated browser sessions.

Capture the initial rendered state before interaction so later layout and state changes have a baseline.

## Drive As A Person

Adopt a coherent persona with a budget or goal, a constraint that should persist, and a natural level of volunteered context. Stay in character when the flow becomes awkward:

- change a constraint mid-flow
- refer back to an earlier result
- enter invalid data, then correct it
- clear a completed field
- interrupt one workflow with a related question
- reload, navigate away, and return
- use both typed input and clickable controls

Exercise every important capability family and the seams between them. Build a coverage ledger from the product's actual route, action, tool, or API catalog. Untouched capability is `uncovered`, never `passed`.

High-yield prompts and interactions combine constraints, ask superlatives, include two clauses, request a combination the system may not represent, interrupt durable forms, reopen completed state twice, and depend on prior-turn context.

## Evidence Ledger

After every meaningful step:

1. Capture and inspect the rendered result. Describe what a user actually sees.
2. Measure suspected layout or timing problems; include numbers rather than impressions.
3. Inspect the relevant persistence, event, trace, log, or downstream record when the UI claims work completed.
4. Add tool/action, time, inputs, outcome, and evidence to the ledger.

Look specifically for clipped or overlapping UI, raw internal values, duplicate output, off-screen content, stale state, silently dropped constraints, repeated calls, false success receipts, and disagreement between customer-facing and operator-facing surfaces.

Use the project's supported data and observability access. Do not bypass product boundaries or call third-party provider APIs directly unless project guidance and user authorization permit it.

## Classify Findings

Every finding belongs in one bucket:

| Bucket                   | Meaning                                                  | Durable response                                                         |
| ------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------ |
| Product code defect      | Correct inputs produce wrong repository-owned behavior   | Reproduction and proposed fix; implement when authorized                 |
| Dependency passthrough   | The product faithfully exposes upstream data or behavior | Document impact; consider an escape hatch                                |
| Model or policy judgment | Available tools were correct but an agent chose poorly   | Proposed evaluation case or policy adjustment; implement when authorized |
| Product/design decision  | Behavior is coherent but desired behavior is undecided   | Explicit owner decision                                                  |

Prove the bucket with evidence. A model-looking failure may be a missing contract; an app-looking failure may be correct passthrough.

Grade by consequence rather than visual loudness:

- `CRITICAL`: blocks the core transaction or silently loses a valuable outcome.
- `HIGH`: material harm a user or operator would notice and resent.
- `MEDIUM`: real friction or incorrectness with a workable path around it.
- `LOW`: minor issue with limited consequence.

## Report And Preserve

Write the report in this order:

1. Tested revision, date, environment, actors, configuration matrix, surfaces, sample size, and evidence location.
2. Findings by severity, each with reproduction, seam, classification, and evidence.
3. Model/product decisions kept separate from code defects.
4. What worked, based on measurement.
5. Report-card table with area, grade, and why.
6. Remaining follow-ups.

State sampling bias and anything not verified. Mark one-of-one observations as such. When investigation reclassifies a finding, correct it in place and add a revised grade with the reason it moved rather than rewriting history.

Disposable screenshots and reports are discovery aids. The report must contain enough reproduction detail and evidence to preserve every finding within testing/report scope.

When the user requested fixing or preserving findings, or the gauntlet runs inside an implementation scope that already authorizes it, preserve the actionable residue through repository conventions: regression tests and fixes for code defects, evaluation fixtures for model behavior, durable backlog items or planning notes for deferred work, and explicit owner questions for product decisions. Otherwise return concrete proposed follow-ups without editing code, tests, evaluations, or project records. External tickets, comments, uploads, and state changes always require authorization covering those writes.
