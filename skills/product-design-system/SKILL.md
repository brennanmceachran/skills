---
name: product-design-system
description: |
  Apply the repo's workflow-first product and marketing design doctrine. Use
  when designing, reviewing, or refactoring UI in this repo, especially for app
  screens, internal tools, workflows, dashboards, landing pages, hierarchy,
  component behavior, tokens, typography, and when you need to avoid generic
  frontend defaults.
---

# Product Design System

Use this skill as the activation wrapper for the durable design docs. The
source of truth is in the project's durable product-design documentation; do not
duplicate doctrine back into this skill. Use the example paths and script names as search anchors: locate candidates with `rg --files` and `rg`, then read the matching docs or script definitions to confirm their role. Follow the repository's actual layout and commands; examples do not require creating those paths or assuming those scripts exist.

## Required Reads

Always read the project's product-design documentation index (for example, `docs/design-docs/product-design-system/index.md`). If no equivalent doctrine exists, identify that missing dependency and obtain the project's design direction before claiming conformance; the skill does not bundle those documents.

Then read the relevant companion docs:

- Product surfaces: the project's product-interface doctrine (for example, `product-ui.md`)
- Marketing surfaces: the project's marketing-interface doctrine (for example, `marketing-ui.md`)
- Workflow structure: the project's workflow-architecture guidance (for example, `workflow-architecture.md`)
- Tokens and typography: the project's design tokens and typography roles (for example, `tokens-and-roles.md`)
- Opinion reversals and common traps: the project's documented design decisions and common traps (for example, `non-default-opinions.md`)
- Philosophical base: the project's foundational design beliefs (for example, `beliefs.md`)

For hybrid surfaces, read both product and marketing docs and decide which mode
dominates each section.

## Workflow

1. Classify the surface: `product`, `marketing`, or `hybrid`.
2. State the design contract before changing UI:
   - `Surface`
   - `User job`
   - `Primary question`
   - `Workflow order`
   - `Primary object`
   - `Canonical information map`
   - `Local proof vs shared result vs diagnostics`
   - `Token and typography decisions`
   - `Non-default rejections`
3. Diagnose before redesigning. Produce ranked `P1`, `P2`, and `P3` design
   findings for existing UI.
4. Fix workflow order, fact ownership, hierarchy, naming, and diagnostic
   placement before styling.
5. Implement with repo/framework guidance after the design contract is clear.
6. Verify with rendered screenshots for non-trivial UI changes.

## Output

When this skill materially influences the task, include a short note with the
surface classification, beliefs applied, and the non-default choices rejected.
