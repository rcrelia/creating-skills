#!/usr/bin/env python3
"""
Scaffold a new agent skill directory following the agentskills.io spec.

Usage:
  python scaffold.py --name <skill-name> --description "<description>" [options]

Options:
  --output-dir DIR     Parent directory to create the skill in (default: current dir)
  --with-scripts       Create a scripts/ subdirectory
  --with-references    Create a references/ subdirectory
"""

import argparse
import re
import sys
from pathlib import Path

NAME_PATTERN = re.compile(r'^[a-z0-9]([a-z0-9-]*[a-z0-9])?$')
MAX_NAME_LEN = 64
MAX_DESC_LEN = 1024

SKILL_MD_TEMPLATE = """\
---
name: {name}
description: {description}
metadata:
  version: "1.0"
---

# {title}

## Instructions

[Describe what this skill does and how to use it. Be concise — assume the agent
knows general concepts. Focus on what is specific to this skill: exact commands,
required formats, decision rules, and step-by-step workflows for complex tasks.]

## Quick start

[Provide the most common usage pattern here. For code-heavy skills, include a
minimal working example.]

## Notes

[Optional: edge cases, known limitations, or important caveats.]
"""


def validate_name(name: str) -> str:
    if not name:
        raise ValueError("Name cannot be empty.")
    if len(name) > MAX_NAME_LEN:
        raise ValueError(f"Name exceeds {MAX_NAME_LEN} characters (got {len(name)}).")
    if '--' in name:
        raise ValueError("Name cannot contain consecutive hyphens (--).")
    if not NAME_PATTERN.match(name):
        raise ValueError(
            f"Name '{name}' is invalid. Use only lowercase letters, numbers, and "
            "hyphens. Must not start or end with a hyphen."
        )
    return name


def validate_description(description: str) -> str:
    if not description.strip():
        raise ValueError("Description cannot be empty.")
    if len(description) > MAX_DESC_LEN:
        raise ValueError(
            f"Description exceeds {MAX_DESC_LEN} characters (got {len(description)})."
        )
    return description.strip()


def title_from_name(name: str) -> str:
    return name.replace('-', ' ').title()


def scaffold(name: str, description: str, output_dir: Path,
             with_scripts: bool, with_references: bool) -> None:
    skill_dir = output_dir / name

    if skill_dir.exists():
        print(f"Error: directory already exists: {skill_dir}", file=sys.stderr)
        sys.exit(1)

    skill_dir.mkdir(parents=True)

    skill_md = skill_dir / "SKILL.md"
    skill_md.write_text(
        SKILL_MD_TEMPLATE.format(
            name=name,
            description=description,
            title=title_from_name(name),
        ),
        encoding="utf-8",
    )
    print(f"Created: {skill_md}")

    if with_scripts:
        scripts_dir = skill_dir / "scripts"
        scripts_dir.mkdir()
        readme = scripts_dir / "README.md"
        readme.write_text(
            "# Scripts\n\nAdd executable scripts here. Each script should:\n"
            "- Handle errors with clear messages\n"
            "- Print what it did on success\n"
            "- Be self-contained or document its dependencies\n",
            encoding="utf-8",
        )
        print(f"Created: {scripts_dir}/")

    if with_references:
        ref_dir = skill_dir / "references"
        ref_dir.mkdir()
        readme = ref_dir / "README.md"
        readme.write_text(
            "# References\n\nAdd reference files here for content the agent loads on demand.\n"
            "Link to these files from SKILL.md — one level deep only.\n",
            encoding="utf-8",
        )
        print(f"Created: {ref_dir}/")

    print()
    print(f"Skill scaffolded at: {skill_dir}")
    print(f"Next: fill in the body of {skill_md}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Scaffold a new agent skill directory.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--name", required=True,
                        help="Skill name (lowercase letters, numbers, hyphens)")
    parser.add_argument("--description", required=True,
                        help="Skill description (what it does and when to use it)")
    parser.add_argument("--output-dir", default=".", type=Path,
                        help="Parent directory to create the skill in (default: .)")
    parser.add_argument("--with-scripts", action="store_true",
                        help="Create a scripts/ subdirectory")
    parser.add_argument("--with-references", action="store_true",
                        help="Create a references/ subdirectory")

    args = parser.parse_args()

    try:
        name = validate_name(args.name)
        description = validate_description(args.description)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

    output_dir = args.output_dir.resolve()
    if not output_dir.is_dir():
        print(f"Error: output directory does not exist: {output_dir}", file=sys.stderr)
        sys.exit(1)

    scaffold(name, description, output_dir,
             with_scripts=args.with_scripts,
             with_references=args.with_references)


if __name__ == "__main__":
    main()
