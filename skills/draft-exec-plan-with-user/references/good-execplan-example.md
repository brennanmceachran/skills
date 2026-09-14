# Example: Preserve A Draft Across Reloads

This is a fictional, shortened execution plan for a notes application. It
illustrates the important decisions and proof; follow the target repository's
actual plan structure and expand implementation details to match the task.

## Purpose

A writer can reload an unfinished note and continue without retyping it. Today
the editor keeps the text only in component state, so a reload loses the draft.
The first milestone persists one draft in this browser; cross-device sync and
multiple simultaneous drafts are outside this change.

## Proof Precondition

Use a normal browser profile with site storage enabled. Private browsing and
storage quota failures are not evidence that the normal persistence path works.
The editor must show a save failure when browser storage rejects a write, while
preserving the current text in memory so the writer can copy it.

## Locked Decisions

The editor owns the current text. A small storage module owns serialization and
the storage key. Restore once before accepting input; never let a late restore
overwrite a newer edit. Save after input settles, and flush on an explicit save
before showing the saved receipt. An empty draft is a real saved value, not an
instruction to restore an older nonempty value.

The example's storage boundary is:

```ts
readDraft(): string | null
writeDraft(text: string): void
```

`null` means no saved draft exists. Storage failures propagate to the editor's
save-status handling. Do not add a generic persistence framework for one caller.

## Milestone 1: Persist And Restore One Draft

Inspect the editor's initial-state and input paths and the existing test harness.
Add the storage boundary, restore before editing begins, and persist settled
changes. Keep save status tied to the actual write result. The completed artifact
is a reloadable draft, including empty text and line breaks.

Prove it with an integration test that types text, lets saving finish, remounts
the editor against the same storage, and observes identical text. Add cases for
an empty saved draft and a rejected write. Use the real storage implementation
with the test browser's storage seam, not a mock of the feature being proved.

## Milestone 2: Verify The Writer's Flow

Boot the application with the project's documented command. Type a multiline
draft, wait for the saved receipt, reload, and continue editing the restored text.
Clear it, save, and reload again to verify the earlier text does not return.
Exercise a denied write and confirm the draft remains visible and the save
status reports failure. Record the tested revision and observations.

## Stop When

Reload restores the saved draft exactly; an empty draft stays empty; rejected
writes cannot produce a false saved receipt; and the project's required checks
pass. Do not expand this into accounts, cloud sync, or a draft history UI.

## Progress And Evidence

At drafting time these milestones are pending. During implementation, record
completed steps, actual commands/results, surprises, and decisions in the
project's required living-plan sections. Never prefill a passing test result.
