# creating-skills

A repository of agent skills following the [agentskills.io](https://agentskills.io) open format, with support for both Claude Code skills and agent (AGENTS.md) skills.

## What's here

```
creating-skills/
├── AGENTS.md                        # Agent skill discovery file
├── creating-agent-skills/           # Skill: scaffolds new agent skills
│   ├── SKILL.md
│   ├── scripts/
│   │   └── scaffold.py
│   └── references/
│       └── spec.md
└── docs/
    ├── agent-skill-best-practices.md
    └── claude-skill-best-practices.md
```

## Creating a new skill

Use the `creating-agent-skills` skill. It provides a workflow and a scaffold script that creates a spec-compliant skill directory.

```bash
python creating-agent-skills/scripts/scaffold.py \
  --name <skill-name> \
  --description "<description>" \
  --output-dir . \
  [--with-scripts] \
  [--with-references]
```

After scaffolding, fill in the `SKILL.md` body following the workflow in `creating-agent-skills/SKILL.md`.

## Conventions

- Each skill lives in its own directory. The directory name must match the `name` field in `SKILL.md`.
- Skill names: lowercase letters, numbers, and hyphens only (e.g. `analyzing-logs`, `processing-pdfs`).
- Descriptions: third person, include what the skill does and when to use it.
- Keep `SKILL.md` bodies under 500 lines. Use `references/` for overflow.
- Reference files link one level deep from `SKILL.md` only — no nested chains.

## Reference

- Format spec: `creating-agent-skills/references/spec.md`
- Authoring guide: `docs/agent-skill-best-practices.md`
- Claude Code skill guide: `docs/claude-skill-best-practices.md`
