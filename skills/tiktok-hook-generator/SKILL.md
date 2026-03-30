---
name: tiktok-hook-generator
description: Generate 20 viral TikTok ad hooks from a product URL or manual inputs. Produces scroll-stopping hooks across 5 proven patterns with creator persona and video format suggestions. Activates on "tiktok hooks", "ad hooks", "viral hooks", "hook generator", "ugc hooks", "tiktok ad hooks", "scroll-stopping hooks".
allowed-tools: WebFetch, AskUserQuestion
user-invocable: true
slug: tiktok-hook-generator
tagline: "20 viral TikTok hooks. Any product. Instant."
category: content
icon: "🎣"
keywords:
  - TikTok ad hooks
  - viral hooks generator
  - UGC hooks free
  - scroll-stopping hooks
  - hook formula TikTok ads
stats:
  - value: "20"
    label: "Hooks per run"
  - value: "5"
    label: "Hook patterns"
  - value: "<10s"
    label: "To first output"
faq:
  - q: "What hook patterns are included?"
    a: "POV moment, curiosity/intrigue, proof/result, relatable problem, and bold claim — each structurally different."
  - q: "Do I need a product URL?"
    a: "No — you can paste a URL for auto-detection or enter product details manually."
  - q: "Can I use these hooks for paid ads?"
    a: "Yes — hooks are structured for both organic UGC and paid TikTok/Meta ad formats."
install:
  skillsmp_url: "https://skillsmp.com/skill/tiktok-hook-generator"
  github_url: "https://github.com/quochungto/genieus-skills/tree/main/skills/tiktok-hook-generator"
---

# TikTok Hook Generator — v1.0

Generate 20 viral TikTok ad hooks instantly from a product URL or manual inputs.

## When to Use This Skill

- User asks for TikTok ad hooks or viral hooks
- User wants hook ideas for a product
- User mentions "hook generator", "ad hooks", "scroll-stopping hooks"
- User wants to brainstorm TikTok ad openings

**NOT this skill:**
- If user wants full UGC video production → use `ugc-video`
- If user wants a complete ad script → use `tiktok-ad-script-generator` (planned)
- If user wants hooks for YouTube or Instagram specifically

## Pipeline Overview

| Phase | Operation | What happens |
|-------|-----------|-------------|
| 1 | [CONDITIONAL] | If URL provided: fetch → product context (8 fields). If manual inputs: skip. |
| — | **★ STOP 1** (conditional) | Only if URL mode + confidence < 80: confirm product summary. |
| 2 | [AUTO] | Generate 20 hooks (5 types × 4 awareness levels). Display + save. |

## Key Principles

- Dual input mode: URL extraction OR manual text inputs (product name, audience, pain point)
- Maximum 1 user stop (conditional — only for low-confidence URL extractions)
- Text-only output — no images, no video generation
- 20 hooks organized by hook type, each with persona + format metadata
- UGC-first language: hooks sound like real TikTok creators, not marketing copy
- All artifacts saved as markdown for debuggability

## Input Modes

**URL mode:** User provides a product URL → Phase 1 fetches the page and extracts product context (product name, category, target persona, brand tone, differentiators) → Phase 2 generates 20 hooks directly from extracted context. If confidence is low (< 80), a single conditional stop presents the extracted profile for user confirmation before proceeding.

**Manual mode:** User provides product name + target audience + pain point in natural language (optional: tone/vibe). Phase 1 is skipped entirely — Phase 2 generates 20 hooks from the user-supplied inputs directly. If required inputs are missing from the message, ask for them via AskUserQuestion before starting generation.

Required manual inputs: product name, target audience, pain point.
Optional manual input: tone/vibe (default: "casual, creator-native").

## File Outputs

```
campaigns/{product-slug}/
  product_context.json    # Phase 1 (URL mode only)
  hooks.md                # Phase 2
```

## Quick Reference

| Reference | File | Description |
|-----------|------|-------------|
| Hook Types | [hook-types.md](reference/hook-types.md) | 5 hook patterns with awareness mapping |
| Creator Personas | [creator-personas-lite.md](reference/creator-personas-lite.md) | 5 UGC creator voices (lite) |
| Video Formats | [video-formats-lite.md](reference/video-formats-lite.md) | 6 UGC-native formats (lite) |

## Execution Flow

1. Detect input mode: URL present in arguments or message → URL mode. Otherwise → manual mode.
2. **URL mode**: Read `phases/01-product-extraction.md`, execute it.
3. **Manual mode**: Collect inputs from user message. Required: product name, target audience, pain point. Optional: tone/vibe (default: "casual, creator-native"). If required inputs are missing, ask for them via AskUserQuestion.
4. Read `phases/02-hook-generation.md`, execute it.
5. Display 20 hooks inline.
6. Save to `campaigns/{slug}/hooks.md`.

## Arguments

- **`$ARGUMENTS[0]`** or **`$0`**: Product URL (optional — triggers URL mode)
- If no URL, user provides inputs in natural language

Example invocations:
```
/tiktok-hook-generator https://www.gymshark.com/products/vital-seamless-leggings
/tiktok-hook-generator
```

Second example: user provides product details in conversation after invocation.

## Error Handling

| Error | Recovery |
|-------|----------|
| URL fetch fails | Fall back to manual mode — ask user for product name, audience, pain point |
| User provides insufficient manual inputs | Ask for missing required fields via AskUserQuestion |
| confidence_score < 80 (URL mode) | Surface product summary at conditional STOP for user confirmation |
| Generation produces < 20 hooks | Regenerate the incomplete groups only |

## Related Skills

- **ugc-video**: Full UGC video production pipeline (hooks → creative direction → images → video)
- **tiktok-ad-script-generator**: Complete ad scripts with hook, problem, solution, CTA (planned)
- **generate-image**: Standalone image generation (separate pipeline)

## Version History

- **v1.0** (2026-03-23): Initial release. 20 hooks (5 types × 4 awareness levels), dual input mode (URL/manual), 0-1 user stops.

---

**Next**: Start with [Phase 1: Product Extraction](phases/01-product-extraction.md) (URL mode) or [Phase 2: Hook Generation](phases/02-hook-generation.md) (manual mode)
