#!/usr/bin/env python3
"""Merge SKILL.md frontmatter: preserve display fields across syncs.

Display fields are the ones added for website skill pages that don't exist
in the backend SKILL.md. This script extracts them before a sync and
re-applies them after.

Usage:
    # Extract display fields as JSON
    python3 merge-frontmatter.py extract SKILL.md

    # Merge display fields back into SKILL.md
    python3 merge-frontmatter.py merge SKILL.md '{"slug": "...", ...}'
"""

import json
import re
import sys

# Fields that belong to the public repo layer, not the backend.
# These are preserved during sync (backend SKILL.md doesn't have them).
DISPLAY_FIELDS = {
    "user-invocable",
    "slug", "tagline", "category", "icon",
    "keywords", "stats", "faq", "install",
    "display-name", "display-description", "sample-output",
    "related-slugs", "try-it-command",
    "features", "case-study",
}


def parse_frontmatter(content: str) -> tuple[dict, str]:
    """Split SKILL.md into frontmatter dict and body string."""
    match = re.match(r"^---\n(.*?\n)---\n?(.*)", content, re.DOTALL)
    if not match:
        return {}, content

    import yaml
    fm = yaml.safe_load(match.group(1)) or {}
    body = match.group(2)
    return fm, body


def serialize_frontmatter(fm: dict, body: str) -> str:
    """Recombine frontmatter dict and body into SKILL.md content."""
    import yaml

    # Control field ordering: technical fields first, then display fields
    technical = {k: v for k, v in fm.items() if k not in DISPLAY_FIELDS}
    display = {k: v for k, v in fm.items() if k in DISPLAY_FIELDS}

    lines = ["---"]
    if technical:
        lines.append(yaml.dump(technical, default_flow_style=False, sort_keys=False, allow_unicode=True).rstrip())
    if display:
        lines.append(yaml.dump(display, default_flow_style=False, sort_keys=False, allow_unicode=True).rstrip())
    lines.append("---")

    return "\n".join(lines) + "\n" + body


def cmd_extract(path: str) -> None:
    """Extract display fields from SKILL.md as JSON to stdout."""
    with open(path) as f:
        content = f.read()

    fm, _ = parse_frontmatter(content)
    display = {k: v for k, v in fm.items() if k in DISPLAY_FIELDS}

    if display:
        print(json.dumps(display, ensure_ascii=False))


def cmd_merge(path: str, display_json: str) -> None:
    """Merge display fields back into SKILL.md."""
    display = json.loads(display_json)
    if not display:
        return

    with open(path) as f:
        content = f.read()

    fm, body = parse_frontmatter(content)
    fm.update(display)

    with open(path, "w") as f:
        f.write(serialize_frontmatter(fm, body))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} extract|merge SKILL.md [json]", file=sys.stderr)
        sys.exit(1)

    cmd = sys.argv[1]
    path = sys.argv[2]

    if cmd == "extract":
        cmd_extract(path)
    elif cmd == "merge":
        if len(sys.argv) < 4:
            print("merge requires JSON argument", file=sys.stderr)
            sys.exit(1)
        cmd_merge(path, sys.argv[3])
    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)
