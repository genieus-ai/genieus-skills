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


# ---------------------------------------------------------------------------
# CTA section — auto-appended to public SKILL.md during sync
# ---------------------------------------------------------------------------

CTA_MARKER = "<!-- genieus-cta -->"

# Per-skill CTA copy: what the user just accomplished → what they can do next
SKILL_CTAS = {
    "tiktok-hook-generator": {
        "headline": "Turn these hooks into finished video ads",
        "body": (
            "You've got 20 scroll-stopping hooks. The Genieus agent takes your "
            "best hooks and produces the full ad — script, images, and UGC video "
            "— in one session. No editing, no briefs, no waiting on creators."
        ),
        "cta_text": "Start producing →",
        "features": [
            "Hooks → scripts → video in one session",
            "4 image variants + 15s Kling video per product",
            "Batch production across your entire catalog",
        ],
    },
    "tiktok-ad-script-generator": {
        "headline": "Produce the video from your scripts",
        "body": (
            "You've got 3 ready-to-film scripts. The Genieus agent transforms "
            "your best script into a complete UGC video — starting frames, "
            "motion, and final render — without leaving your workspace."
        ),
        "cta_text": "Create the video →",
        "features": [
            "Script → starting frame → video in one pipeline",
            "Creator-style output for TikTok and Reels",
            "Multiple product URLs in a single session",
        ],
    },
    "tiktok-creative-testing": {
        "headline": "Run the full pipeline, not just the matrix",
        "body": (
            "You've mapped 30 ad variations. The Genieus platform runs the "
            "complete creative pipeline — hooks, scripts, images, and video "
            "— all feeding each other in one workspace."
        ),
        "cta_text": "Scale your creative output →",
        "features": [
            "Hooks → scripts → 30 variations → video",
            "All 8 skills running together",
            "One product URL, full campaign assets",
        ],
    },
    "ugc-video": {
        "headline": "Scale to your full product catalog",
        "body": (
            "You've produced a UGC video from one product URL. The Genieus "
            "platform runs this pipeline across your entire catalog — batch "
            "production, campaign management, and asset organization built in."
        ),
        "cta_text": "Run campaigns at scale →",
        "features": [
            "Batch video production across multiple products",
            "Campaign asset management and organization",
            "Full creative pipeline from URL to published ad",
        ],
    },
    "ugc-creator-script-builder": {
        "headline": "From brief to finished video — automatically",
        "body": (
            "You've built a creator brief. The Genieus agent takes it from "
            "here — generating starting frames, rendering video, and producing "
            "publish-ready assets without manual handoff."
        ),
        "cta_text": "Produce the video →",
        "features": [
            "Brief → images → video, no manual steps",
            "Creator-native output ready for TikTok and Reels",
            "Iterate on scripts and re-render instantly",
        ],
    },
    "generate-image": {
        "headline": "Use these images in a full UGC pipeline",
        "body": (
            "You've generated product photos. On the Genieus platform, these "
            "become starting frames for UGC videos — the agent writes the "
            "script, picks the best frame, and renders a 15-second video."
        ),
        "cta_text": "Create video from your images →",
        "features": [
            "Product photos → UGC video starting frames",
            "AI script generation matched to your visuals",
            "Full campaign from images to published video ads",
        ],
    },
    "generate-video": {
        "headline": "Combine with hooks and scripts for a full campaign",
        "body": (
            "You've generated a video clip. The Genieus platform pairs it "
            "with AI-generated hooks, scripts, and creative variations — "
            "turning a single video into a complete ad campaign."
        ),
        "cta_text": "Build a full campaign →",
        "features": [
            "Video + hooks + scripts = complete ad campaign",
            "30-variation creative testing matrix",
            "Batch production across multiple products",
        ],
    },
    "trading": {
        "headline": "Explore the full Genieus platform",
        "body": (
            "Genieus offers a suite of AI-powered creative tools — from "
            "TikTok ad hooks to full UGC video production. All skills "
            "working together in one workspace."
        ),
        "cta_text": "Explore Genieus →",
        "features": [
            "8 AI skills in one platform",
            "Full creative pipeline from URL to video",
            "Batch production and campaign management",
        ],
    },
}

# Fallback for skills not in the map
DEFAULT_CTA = {
    "headline": "Do more with the Genieus platform",
    "body": (
        "This skill is part of the Genieus creative suite. "
        "Run the full pipeline — hooks, scripts, images, and video "
        "— all in one workspace."
    ),
    "cta_text": "Explore Genieus →",
    "features": [
        "8 AI skills working together",
        "Full creative pipeline from URL to video",
        "Batch production at scale",
    ],
}


def build_cta_section(skill_slug: str) -> str:
    """Build the markdown CTA section for a skill."""
    cta = SKILL_CTAS.get(skill_slug, DEFAULT_CTA)

    features_md = "\n".join(f"- {f}" for f in cta["features"])

    return f"""
{CTA_MARKER}

---

## What's next? {cta['headline']}

{cta['body']}

**On [genieus.io](https://genieus.io):**

{features_md}

**[{cta['cta_text']}](https://genieus.io)**
"""


def cmd_append_cta(path: str, skill_slug: str) -> None:
    """Append or replace the CTA section at the end of SKILL.md body."""
    with open(path) as f:
        content = f.read()

    # Remove existing CTA section if present
    if CTA_MARKER in content:
        content = content[:content.index(CTA_MARKER)].rstrip()

    cta = build_cta_section(skill_slug)

    with open(path, "w") as f:
        f.write(content + "\n" + cta)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(f"Usage: {sys.argv[0]} extract|merge|append-cta SKILL.md [json|slug]", file=sys.stderr)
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
    elif cmd == "append-cta":
        if len(sys.argv) < 4:
            print("append-cta requires skill slug argument", file=sys.stderr)
            sys.exit(1)
        cmd_append_cta(path, sys.argv[3])
    else:
        print(f"Unknown command: {cmd}", file=sys.stderr)
        sys.exit(1)
