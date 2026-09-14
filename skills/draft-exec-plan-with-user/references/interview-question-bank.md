# Interview Question Bank

Do not ask all of these. Use them to choose the next best narrow question when the code cannot answer something important.

## Business Outcome

- What exact user-visible behavior should be true when this work is done?
- If this worked perfectly, what would a human be able to do that they cannot do now?
- What simple example or story would make the desired behavior obvious?

## Proof

- What proof would make you trust the implementation is correct?
- What outcome would convince you the change is real, not just plausible?
- If the proof failed, what setup assumption would you expect to check first?

## Scope and Non-Goals

- What tempting adjacent work should this plan explicitly exclude?
- What shortcuts or temporary rollout assumptions are acceptable for this slice?
- What would count as overbuilding here?

## Locked Decisions

- Which design choices are already made and should not be reopened?
- Are there key names, boundaries, ownership rules, or temporary constants that are already fixed?
- Is there any current abstraction stack or helper layer that we should feel free to delete?

## Architecture and Ownership

- Which package or route do you believe should own the change?
- What current seam or runtime path matters most for this work?
- Is there an existing boundary we should preserve instead of inventing a new one?

## External Research

- Does this plan depend on framework or library behavior that we should verify from upstream docs or source code?
- Is there an open source library or canonical pattern we should prefer instead of hand-rolling this?
