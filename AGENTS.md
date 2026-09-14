# Working on these skills

The source of truth is `skills/<name>/SKILL.md` and its bundled resources.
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
