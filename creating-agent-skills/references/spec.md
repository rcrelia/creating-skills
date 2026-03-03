# Agent Skills Spec Reference

Quick reference for the [agentskills.io](https://agentskills.io/specification) format.

## Contents
- Frontmatter fields
- Naming rules
- Directory structure
- Body authoring guidelines

---

## Frontmatter fields

```yaml
---
name: skill-name           # required
description: ...           # required
license: Apache-2.0        # optional
compatibility: ...         # optional — only if specific env is required
metadata:                  # optional — arbitrary key/value
  author: your-org
  version: "1.0"
allowed-tools: Bash Read   # optional, experimental
---
```

| Field | Required | Limit |
|---|---|---|
| `name` | Yes | 64 chars, lowercase/numbers/hyphens |
| `description` | Yes | 1024 chars, non-empty |
| `license` | No | — |
| `compatibility` | No | 500 chars |
| `metadata` | No | key-value map |
| `allowed-tools` | No | space-delimited tool names |

## Naming rules

- Lowercase letters, numbers, hyphens only
- No consecutive hyphens (`--`)
- Cannot start or end with a hyphen
- Must match the parent directory name exactly

Valid: `analyzing-logs`, `pdf-processing`, `code-review`
Invalid: `PDF-Processing`, `-pdf`, `pdf--processing`, `my_skill`

## Directory structure

```
skill-name/
├── SKILL.md              # required
├── scripts/              # optional — executable scripts
├── references/           # optional — docs loaded on demand
└── assets/               # optional — templates, data files
```

The directory name must match the `name` field.

## Body authoring guidelines

**Conciseness**: Only include what the agent doesn't already know. Explain the specific, not the general.

**Degrees of freedom**:
- Low (fragile tasks): provide the exact command or script, no variation
- Medium: provide a pattern with parameters
- High (contextual): provide direction and heuristics

**Workflows**: Use numbered steps for multi-part tasks. For complex workflows, provide a checklist the agent can track.

**References**: Link to files in `references/` from SKILL.md — one level of depth only. Files are loaded on demand so there is no token cost until accessed.

**Token budget**: Keep SKILL.md body under 500 lines. Use `references/` for overflow.

**Feedback loops**: For quality-critical tasks, include a validate-fix-repeat loop (run validator → fix errors → re-run).

**Templates**: For strict output formats, provide an exact template. For flexible outputs, provide a default with a note that it can be adapted.
