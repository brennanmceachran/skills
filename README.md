# Agent skills

Reusable engineering workflows maintained by Brennan McEachran. These skills
cover planning, independent review, Git publishing, readiness testing, product
design, and Linear coordination. They discover the current project's rules,
commands, and conventions rather than carrying one project's configuration.

## Install

Install selected skills into a project with the [skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add brennanmceachran/skills --skill final-shape-review deslop --agent codex
```

Install the full collection:

```sh
npx skills add brennanmceachran/skills --skill '*' --agent codex claude-code
```

Choose the agents you use. The default installation is project-scoped; add
`--global` for personal skills available across projects. Avoid installing the
same skill both globally and locally. Commit project skill files and
`skills-lock.json` so teammates can review and share the installed version.

## Plugins

Some skills also come as [Agent Plugins](https://agent-plugins.org/), listed in
`.claude-plugin/marketplace.json`. Claude Code, Codex and Factory read the same list.

| Plugin            | What it has                                                                                              |
| ----------------- | -------------------------------------------------------------------------------------------------------- |
| `review`          | `deslop`, `final-shape-review`, `manage-review`, `principled-pull-request-review`, `run-a-gauntlet`       |
| `git`             | `commit`, `push`, `pull`                                                                                 |
| `frontend-design` | Anthropic's design skill, read from [their repository](https://github.com/anthropics/claude-plugins-official) |
| `granola`         | The Granola MCP server: your meeting notes, after you sign in                                            |

```sh
claude plugin marketplace add brennanmceachran/skills
claude plugin install review@brennan
```

```sh
codex plugin marketplace add brennanmceachran/skills
codex plugin add review@brennan
```

## Skills

| Skill                            | Purpose                                                                       |
| -------------------------------- | ----------------------------------------------------------------------------- |
| `commit`                         | Create a focused commit with an accurate rationale and validation record.     |
| `pull`                           | Integrate remote/base changes and resolve conflicts deliberately.             |
| `push`                           | Publish a branch and prepare a reviewer-readable PR.                          |
| `land`                           | Merge an authorized PR against verified checks, review, and head SHA.         |
| `manage-review`                  | Triage feedback for the current PR scope and head.                            |
| `principled-pull-request-review` | Separate code findings, behavioral proof, and merge readiness.                |
| `deslop`                         | Review rule conformance, type safety, and unnecessary complexity in parallel. |
| `final-shape-review`             | Simplify contracts, control flow, and ownership after implementation settles. |
| `draft-exec-plan-with-user`      | Research and interview toward an executable implementation plan.              |
| `review-exec-plan`               | Dry-run a plan independently to expose hidden assumptions.                    |
| `execplan-to-linear-ticket`      | Turn a reviewed plan into a concrete implementation ticket.                   |
| `linear`                         | Work with issues, workpads, states, attachments, and evidence.                |
| `project-updates`                | Draft and publish evidence-backed project status updates.                     |
| `ready-for-human-review`         | Assemble a concise review package with credible evidence.                     |
| `full-system-readiness`          | Drive a fixed readiness checklist and report a qualified verdict.             |
| `run-a-gauntlet`                 | Explore live workflows for unexpected breakage and classify findings.         |
| `product-design-system`          | Apply workflow-first interface doctrine and local design conventions.         |
| `cross-agent-collaboration`      | Coordinate bounded work across Codex and Claude with explicit handoffs.       |

Some review workflows call for parallel agents; GitHub helpers need `gh` and
`jq`; Linear workflows need an authenticated connector or GraphQL capability.
The CLI does not provision those tools. Skills should report missing capabilities
rather than inventing them. User instructions and project-local policy govern
scope, verification, models, publishing, and live-system actions.

## Updates and local changes

```sh
npx skills update final-shape-review deslop --project
```

The CLI supports selective updates, but **installation replaces skill files; it
does not perform a three-way merge of your local edits**. Verified against
`skills@1.5.26`. Keep project-specific rules in the project's `AGENTS.md` and
linked documentation. Improve reusable behavior here, push it, then update
consumers and inspect their Git diffs. Save or commit intentional local edits
before reinstalling; do not rely on an overwrite prompt as a merge strategy.

`skills-lock.json` records source paths and content hashes. Treat it as source
tracking, not a promise that every CLI operation installs an immutable Git
revision. Committed installed files capture the reviewed project snapshot.

## Maintain

Edit a skill's `SKILL.md` and its required resources in this repository
(`plugins/<plugin>/skills/<name>/` or `skills/<name>/`).
Keep skills self-contained and retain useful methods while removing project
names, fixed workspace paths, credentials, private URLs, and assumed workflow
states. Mark illustrative examples as fictional. Avoid wrapping ordinary tasks
in extra approvals or silently expanding permission to publish or mutate data.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests
```

Validation checks the plugins, skill metadata, bundled links, and shell syntax. The tests
exercise the real review helpers through a deterministic GitHub CLI fixture;
they do not make live GitHub or Linear writes. Before releasing substantial
changes, also test discovery and installation with the skills CLI in a disposable
project and review the workflow behavior against realistic requests.

MIT licensed. Third-party skills should continue to be installed from their
original upstream repositories rather than copied into this collection.
