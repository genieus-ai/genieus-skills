---
name: ugc-video-fast
description: Generate UGC-native video content from a product URL. Streamlined pipeline producing creator-style TikTok/Reels content with 4 image variants and optional 15s Kling video. Activates on "UGC video", "creator video", "UGC from URL", "TikTok UGC", "authentic video content", "UGC generation".
allowed-tools: Read, WebFetch, AskUserQuestion, Bash(python *), Bash(genieus-generate-image *), Bash(genieus-generate-video *)
user-invocable: true
slug: ugc-video
tagline: "Creator-style TikTok videos. From any product URL."
category: video
icon: "📱"
keywords:
  - UGC video generator
  - TikTok UGC
  - creator video
  - product video from URL
  - Instagram Reels
stats:
  - value: "4"
    label: "Image variants"
  - value: "15s"
    label: "Video length"
  - value: "<8min"
    label: "End to end"
faq:
  - q: "What do I need to get started?"
    a: "Just a product URL. The skill fetches product details, generates topics, images, and optionally a 15-second video."
  - q: "Is this for polished brand ads?"
    a: "No — this creates authentic, lo-fi UGC creator-style content for TikTok and Reels. For polished storyboards, use the storyboard-generator skill."
  - q: "Can I choose the video hook?"
    a: "Yes — the skill generates 4 topic options and lets you pick one before generating images and video."
install:
  skillsmp_url: "https://skillsmp.com/skill/ugc-video"
  github_url: "https://github.com/genieus/genieus-skills/tree/main/skills/ugc-video"
---

# UGC Video Generator — v5.0 (Kling 15s)

Generate UGC-native video content for TikTok and Instagram Reels from a product URL. Redesigned from 3 stops to **2 user-facing stops** with merged creative phases. Target: **4–8 minutes end-to-end**.

## When to Use This Skill

- User provides a product URL and wants UGC video content
- User asks to create TikTok/Reels creator-style videos
- User wants authentic, lo-fi product video content (not polished brand ads)
- User mentions "UGC video", "creator video", "TikTok UGC", "authentic content from URL"

**NOT this skill**: If user wants polished storyboards with 9 scenes and funnel mapping, use `storyboard-generator` instead.

## Pipeline Overview — 2-Stop Flow

| Phase | Operation | What happens |
|-------|-----------|-------------|
| 1+2 | [AUTO] | Fetch URL → product profile + download images. Generate 4 topics. |
| — | **★ STOP 1** | Present top 4 topics. User picks 1. |
| 3-5 | [AUTO — SINGLE CALL] | One LLM call produces: creative direction (with imgPrompt) + shot list (1 hook, 3 beats, 15s). |
| 6 | [AUTO] | 4 image variants from single imgPrompt (async semaphore, ~6-20s wall time). |
| — | **★ STOP 2** | 4 images + shot list (15s, 3 beats). User picks 1 image + approves. Video opt-in inline. |
| 7 | [OPTIONAL] | 15s Kling video generation if user opts in. Auto-fires after selection (no hook selection). |

## Key Principles

- Human-in-the-loop at **2 decision points only**: topic selection, image selection + approval
- Phases 1+2 always run merged — no gate between them
- Phases 3+4+5a+5b merged into **one LLM call** — creative direction (with imgPrompt) and shot list produced together (no brief, no starting_frame.json)
- 4 image variants from single direction — explore visually, not conceptually
- All artifacts saved as markdown/JSON for debuggability and resumability
- UGC-first: lo-fi, creator-native, authentic over polished
- Final video must be indistinguishable from organic creator content

## File Outputs

```
campaigns/{product-slug}/
  product_context.json          # Phase 1+2
  product_images/               # Phase 1+2
  topic_shortlist.md            # Phase 1+2
  creative_direction.json       # Phase 3-5 (includes imgPrompt)
  shot_list.md                  # Phase 3-5
  images/
    starting_frame_1.png        # Phase 6 variant 1
    starting_frame_2.png        # Phase 6 variant 2
    starting_frame_3.png        # Phase 6 variant 3
    starting_frame_4.png        # Phase 6 variant 4
    starting_frame.png          # Selected variant (post STOP 2)
  videos/                       # Phase 7 (optional)
```

## Quick Reference

All options and schemas live in [reference/](reference/):

| Reference | File | Description |
|-----------|------|-------------|
| Creator Personas | [ugc-creator-personas.md](reference/ugc-creator-personas.md) | 5 UGC creator voices |
| Video Formats | [ugc-formats.md](reference/ugc-formats.md) | 6 UGC-native formats |
| Hook Structures | [hook-structures.md](reference/hook-structures.md) | 5 proven hook patterns |
| Content Clusters | [content-clusters.md](reference/content-clusters.md) | 3 creator-oriented clusters |
| Scoring | [scoring-dimensions.md](reference/scoring-dimensions.md) | 5-dim topic + 5-criteria brief scoring |
| Creative Direction | [creative-direction-schema.md](reference/creative-direction-schema.md) | Creative direction JSON schema |
| UGC Brief | [ugc-brief-schema.md](reference/ugc-brief-schema.md) | Brief JSON schema |
| Model Registry | [model-registry.md](reference/model-registry.md) | Image + video model selection |

## Execution Flow

**CRITICAL**: Read phases/01-02-business-strategy.md before Phase 1. Never surface output between auto-run phases.

1. Validate input: check URL is provided
2. Run Phase 1+2 merged (no gate)
3. Surface **STOP 1** — user picks 1 topic
4. Run Phase 3-5 merged (single LLM call) — creative direction + brief + imgPrompt + shot list
5. Run Phase 6 — 4 image variants (async semaphore, concurrency=4)
6. Surface **STOP 2** — user picks 1 of 4 images + reviews shot list + video opt-in
7. If user opts in, auto-fire Phase 7

## Arguments

- **`$ARGUMENTS[0]`** or **`$0`**: Product URL (required)

Example invocations:
```
/ugc-video-fast https://www.gymshark.com/products/vital-seamless-leggings
/ugc-video-fast https://www.honestcompany.com/diapers
```

## Error Handling

| Error | Recovery |
|-------|----------|
| URL fetch fails | Prompt user to provide product details manually |
| confidence_score < 50 | Surface product profile at STOP 1 alongside topics. User confirms or corrects. |
| Image generation fails (some variants) | Surface successful variants at STOP 2. Note failures. |
| All images fail | Retry once. If still failing, present shot list text-only. |
| Video generation fails | Campaign complete with starting frame + shot list. |
| User cancels | Save partial progress. Exit gracefully. |

## Related Skills

- **generate-image**: Standalone image generation skill (uses `genieus-generate-image` CLI)
- **generate-video**: Standalone video generation skill (uses `genieus-generate-video` CLI)
- **storyboard-generator**: For polished 9-scene storyboards (different pipeline)

## Version History

- **v5.0** (2026-03-19): Kling v3.0 Standard replaces Veo 3.1. 15s video (was 8s), 3-beat structure (Hook → Build → Payoff), ~30 word dialogue budget (was ~20). Concise motion-focused prompts (50-150 words, was 200-400).
- **v4.3** (2026-03-11): Merged imgPrompt into creative_direction.json. Eliminated starting_frame.json. Phase 3-5 now produces 2 artifacts (down from 3).
- **v4.1** (2026-03-10): 8s video — single hook (no variants), 2-beat structure (Hook + Reveal). Eliminated hook selection step in Phase 7.
- **v4.0** (2026-03-10): Maximum speed — 3 stops → 2 stops. A/B tracks eliminated (single direction). Phases 3+4+5a+5b merged into one LLM call. 4 image variants replace 2-track comparison.
- **v3.0** (2026-03-08): Speed-optimised flow — 8 checkpoints → 3 stops. Parallel creative tracks.
- **v2.0** (2026-03-07): Deep UGC realism overhaul
- **v1.0** (2026-03-06): Initial release

---

**Next**: Start with [Phase 1+2: Business Analysis + Strategy Research](phases/01-02-business-strategy.md)
