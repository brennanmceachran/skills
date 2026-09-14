---
name: product-design-system
description: Apply a workflow-first design doctrine to product, internal-tool, dashboard, marketing, and hybrid interfaces. Use when designing, reviewing, or refactoring UI hierarchy, workflow structure, components, typography, tokens, or visual behavior.
---

# Product Design System

First read the project's own design system, UI rules, brand guidance, and component conventions. Local product truth takes precedence. Then read [references/doctrine.md](./references/doctrine.md) and use it to sharpen decisions where local guidance is silent.

## Workflow

1. Classify the surface as `product`, `marketing`, or `hybrid`.
2. Read the existing UI and rendered state before proposing a redesign.
3. Produce ranked `P1`, `P2`, and `P3` findings. Prioritize workflow truth and hierarchy before polish.
4. State the private design contract: user job, primary question, workflow order, dominant object, canonical owner for each fact, local proof/shared result/diagnostics, typography and token roles, and rejected default moves.
5. For non-trivial product screens, sketch the reading order or wireframe when the request includes design or implementation.
6. In review-only scope, stop at findings, evidence, and concrete recommendations; do not edit code or product artifacts.
7. In design, build, refactor, or fix scope, implement through the project's framework, components, and tokens.
8. Inspect rendered desktop and relevant mobile states. For implementation work, iterate while meaningful P1/P2 findings remain; for review-only work, report those findings without applying changes.

Do not render the design contract as explanatory product copy. Embody it through order, naming, proximity, hierarchy, and action flow.

When this skill materially influences the result, report the surface classification, the governing beliefs applied, and the significant default moves deliberately rejected.
