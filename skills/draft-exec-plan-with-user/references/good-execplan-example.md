# Good ExecPlan Example

For a strong repo-local example, read a completed execution plan with a demonstrated end-to-end outcome (for example, a plan under `docs/exec-plans/completed/`). Use the example paths and script names as search anchors: locate candidates with `rg --files` and `rg`, then read the matching docs or script definitions to confirm their role. Follow the repository's actual layout and commands; examples do not require creating those paths or assuming those scripts exist.

Notice what it does well:

- it opens with one concrete business story instead of a vague feature description
- it makes the proof precondition explicit instead of hiding it
- it says what current code is doing today and why that is insufficient
- it freezes durable design constraints in `Locked Rules`
- it writes milestones around real proof units instead of generic plumbing
- it uses tiny code vignettes where the future implementer might otherwise invent the wrong seam
- it makes the final proof bar visible instead of leaving the reviewer to infer it

Do not copy its exact words. Copy the moves it makes.
