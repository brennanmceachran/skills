# Working on these skills

The source of truth is each skill's `SKILL.md` and its bundled resources. Skills
that belong together are in a plugin, `plugins/<plugin>/skills/<name>/`; the rest
are in `skills/<name>/`.

**Everything in `.claude-plugin/marketplace.json` goes to every Factory within
minutes of a push**, and its agents run without a person watching. A skill that
merges, deploys or messages people stays in `skills/`.

A plugin follows [Agent Plugins](https://agent-plugins.org/) 1.0.0 (`plugin.json`,
`skills/`, `mcp.json`). Claude Code reads its own files beside them
(`.claude-plugin/plugin.json`, `.mcp.json`); `scripts/validate.py` fails when the
two disagree. Give a plugin no `version`: with one, Claude Code keeps the copy it
has until the number changes.

Keep user intent and project-local policy authoritative. Preserve distinctive
workflow guidance; remove instructions that assume a private project, a machine
path, a specific account, or a tool the host may not have. Do not infer permission
to publish, message people, or mutate live systems from a read-only request.

Use the skill-creator guidance when available. Read a whole skill and its
references before changing it. Keep references relative to the skill folder and
ship every required resource. Do not execute a skill's external actions just to
validate its prose.

Run `python scripts/validate.py` and `python -m unittest discover -s tests` with
the development requirements installed. For installation changes, verify with
the skills CLI in a disposable project. Review realistic trigger and workflow
behavior for substantial changes. Installed copies in consumer repositories are
updated through the skills CLI; improve their source here first.
