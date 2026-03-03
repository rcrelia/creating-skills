---
name: creating-agent-skills
description: Creates a new agent skill from scratch following the agentskills.io spec. Use when asked to create, build, or scaffold a new agent skill, SKILL.md, or skill directory.
metadata:
  version: "1.0"
---

# Creating Agent Skills

Scaffolds and writes a complete, spec-compliant agent skill directory.

## Workflow

### Step 1: Gather requirements

Before running anything, determine:

- **Name**: lowercase, hyphens only, matches the directory (e.g. `analyzing-logs`)
- **Description**: what it does + when to trigger it (max 1024 chars, third person)
- **Complexity**: does it need scripts? reference files?

See [references/spec.md](references/spec.md) for naming rules and field constraints.

### Step 2: Scaffold the directory

```bash
python creating-agent-skills/scripts/scaffold.py \
  --name <skill-name> \
  --description "<description>" \
  --output-dir <parent-directory> \
  [--with-scripts] \
  [--with-references]
```

The script creates the directory structure and a SKILL.md stub with frontmatter filled in.

### Step 3: Write the SKILL.md body

Open the generated SKILL.md and replace the placeholder body. Write instructions that are:

- **Concise** — assume the agent already knows general concepts
- **Specific** — include exact commands, formats, or patterns the agent needs
- **Actionable** — use workflows with clear steps for multi-part tasks
- **Under 500 lines** — move detailed content to `references/` if needed

For low-freedom tasks (fragile, must run exactly): provide the exact command.
For high-freedom tasks (contextual, many valid approaches): provide direction and heuristics.

### Step 4: Add scripts and references (if needed)

**scripts/**: Write self-contained scripts that handle errors and print clear output. Prefer execution over generation — a pre-written script is more reliable than asking the agent to generate one each time.

**references/**: Move content here when the SKILL.md body approaches 500 lines, or when reference material is only needed for specific subtasks. Link from SKILL.md with one level of depth only.

### Step 5: Validate

```bash
skills-ref validate ./<skill-name>
```

If `skills-ref` is not installed: manually verify the frontmatter name matches the directory name, description is non-empty, and no field exceeds its character limit.
