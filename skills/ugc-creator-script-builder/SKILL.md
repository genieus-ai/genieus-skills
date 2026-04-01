---
name: ugc-creator-script-builder
description: Generate a complete UGC creator brief with first-person script, shot list, and B-roll suggestions from a product URL, manual inputs, existing hooks, or existing scripts. Activates on "ugc script", "creator script", "creator brief", "ugc template", "creator ad template", "filming brief", "shot list", "B-roll".
allowed-tools: WebFetch, AskUserQuestion
user-invocable: true
slug: ugc-creator-script-builder
tagline: "Complete creator brief. Script, shots, B-roll. Done."
category: content
icon: "🎬"
keywords:
  - UGC creator brief
  - creator script generator
  - filming brief
  - shot list generator
  - B-roll suggestions
stats:
  - value: "1"
    label: "Complete brief"
  - value: "3"
    label: "Components"
  - value: "Free"
    label: "No card needed"
faq:
  - q: "Is this for sending to creators or filming myself?"
    a: "Both — the brief is formatted as a professional creator package with all filming instructions. Send it directly to a creator, or use it as your own filming guide."
  - q: "How is this different from the Ad Script Generator?"
    a: "The Ad Script Generator creates 3 short ad scripts optimized for TikTok ad formats. This skill creates a complete filming brief with shot list, B-roll suggestions, and longer-form dialogue — designed for creator handoff."
  - q: "Can I build on existing hooks or scripts?"
    a: "Yes — feed in hooks from the Hook Generator or scripts from the Script Generator. The brief builds on your existing creative direction instead of starting fresh."
install:
  skillsmp_url: "https://skillsmp.com/skill/ugc-creator-script-builder"
  github_url: "https://github.com/quochungto/genieus-skills/tree/main/skills/ugc-creator-script-builder"
display-name: "Build Creator Brief + Shot List"
display-description: |
  Generate a complete creator filming brief with first-person script, shot-by-shot list, and B-roll suggestions. Everything a creator needs to film a product video — ready to send as a brief or use yourself.
sample-output: |
  CREATOR BRIEF — GlowUp Vitamin C Serum

  SCRIPT (first-person, 30s):
  "Real talk — I've tried maybe 15 vitamin C serums and most of them oxidize
  before you even finish the bottle. This one? Still clear after 6 weeks."

  SHOT LIST:
  1. [0:00-0:05] Close-up: creator holding bottle, natural light
  2. [0:05-0:12] Medium: applying serum, mirror visible
  3. [0:12-0:20] Talking head: sharing results, genuine expression
  4. [0:20-0:25] B-roll: product on bathroom shelf with skincare routine
  5. [0:25-0:30] Direct to camera: CTA with product in hand
related-slugs:
  - tiktok-ad-script-generator
  - ugc-video
try-it-command: "/ugc-creator-script-builder https://your-product-url.com"
features:
  - name: "First-person script"
    color: "accent"
    description: "Natural dialogue written in authentic creator voice, not brand copy"
  - name: "Shot list"
    color: "cyan"
    description: "Shot-by-shot filming instructions with timing and framing"
  - name: "B-roll suggestions"
    color: "purple"
    description: "Contextual B-roll ideas that complement the main footage"
case-study:
  title: "Protein Powder · Creator brief"
  input:
    product: "Whey protein isolate"
    format: "Script + shot list + B-roll"
  output: |
    CREATOR BRIEF — Whey Protein Isolate

    SCRIPT (first-person, 30s):
    "Okay real talk — I've gone through maybe 12 protein powders this year
    and most of them taste like chalk dissolved in sadness. This one?
    Actually mixes smooth and doesn't make me gag. Revolutionary, I know."

    SHOT LIST:
    1. [0:00-0:05] Close-up: scooping powder, showing texture
    2. [0:05-0:10] Medium: mixing in shaker, casual kitchen setting
    3. [0:10-0:18] Talking head: genuine reaction to taste
    4. [0:18-0:25] B-roll: gym bag with product visible
    5. [0:25-0:30] Direct to camera: CTA with product in hand

    B-ROLL IDEAS:
    - Shelf with other protein containers (comparison context)
    - Post-workout selfie with shaker in frame
    - Kitchen counter mixing setup (morning routine feel)
---

# UGC Creator Script Builder — v1.1

Generate a complete UGC creator brief — first-person script, shot list, and B-roll suggestions — from a product URL, manual inputs, existing hooks, or existing scripts.

## When to Use This Skill

**Use this skill when:**
- User wants a UGC creator script or filming brief
- User asks for a shot list or B-roll suggestions
- User mentions "creator brief", "ugc template", "creator script"
- User wants a document to hand to a UGC creator for filming

**NOT this skill:**
- If user only wants hook lines → use `tiktok-hook-generator`
- If user wants strategic ad scripts for media buyers → use `tiktok-ad-script-generator`
- If user wants full video production (images, video) → use `ugc-video`
- If user wants a creative testing matrix → use `tiktok-creative-testing`

## Pipeline Overview

| Phase | Operation | What happens |
|-------|-----------|-------------|
| 1 | [CONDITIONAL] | If URL: fetch → product context. If manual: skip. |
| — | **★ STOP 1** (conditional) | Only if URL mode + confidence < 80: confirm product summary. |
| 2 | [AUTO or STOP] | Source selection: warm-from-scripts (pick 1 of 3), warm-from-hooks (pick 1 of 20), or cold (generate 1 hook). |
| — | **★ STOP 2** (conditional) | Only in warm start: user selects 1 hook or 1 script. |
| 3 | [AUTO] | Product truth mining → arc selection → angle selection → generate creator brief: first-person script + shot list + B-roll. Display + save. |

## Key Principles

- Three input modes: cold (URL/manual), warm from hooks, warm from scripts
- **Arc-first generation** — narrative arc and content angle are selected before any dialogue is written
- **Linguistic fingerprints** — each persona has specific speech patterns applied literally in dialogue, not just described
- **First-person voice throughout** — all directions written as "I do X" not "Creator does X"
- **12–15 second runtime** — 3-section structure (Hook / Bridge / Payoff + CTA), ~30–35 spoken words
- 1 detailed brief per invocation (depth over breadth)
- 3 output sections: script (with emotional/pacing notes) + shot list (5–6 shots) + B-roll (5–7 suggestions)
- Maximum 2 user stops (both conditional)
- All artifacts saved as markdown

## Input Modes

**Cold start (URL):** User provides a product URL → Phase 1 fetches the page and extracts product context (product name, category, target persona, brand tone, differentiators) → Phase 2 generates exactly 1 hook → Phase 3 mines product truth, selects arc + angle, and builds the full creator brief. If confidence is low (< 80), a conditional stop at Phase 1 presents the extracted profile for user confirmation before proceeding.

**Cold start (manual):** User provides product name + target audience + pain point in natural language (optional: tone/vibe). Phase 1 is skipped entirely. Phase 2 generates 1 hook from user-supplied inputs, then Phase 3 builds the brief. If required inputs are missing, ask for them via AskUserQuestion before starting generation.

**Warm from hooks:** `campaigns/{slug}/hooks.md` exists from a prior `/tiktok-hook-generator` run. Phase 1 is skipped. Phase 2 reads the existing hooks file, presents all 20 hooks to the user grouped by type, and asks the user to pick 1 hook. Phase 3 builds the full brief from that hook. If `hooks.md` is corrupted or empty, fall back to cold start.

**Warm from scripts:** `campaigns/{slug}/scripts.md` exists from a prior `/tiktok-ad-script-generator` run. Phase 1 is skipped. Phase 2 reads the existing scripts file, presents all 3 scripts with their metadata, and asks the user to pick 1 script to expand. Phase 3 rewrites the chosen script in first-person creator voice, updates timing to 12–15s, and adds a shot list and B-roll guide. If `scripts.md` is corrupted or empty, fall back to cold start.

## File Outputs

```
campaigns/{product-slug}/
  product_context.json    # Phase 1 (URL mode only)
  creator_brief.md        # Phase 3
```

## Quick Reference

| Reference | File | Description |
|-----------|------|-------------|
| Hook Types | [hook-types.md](reference/hook-types.md) | 5 hook patterns with product truth mining step + awareness mapping |
| Creator Personas | [creator-personas-lite.md](reference/creator-personas-lite.md) | 6 UGC creator voices with linguistic fingerprints + primary/modifier system |
| Content Angles | [content-angles.md](reference/content-angles.md) | 7 creative premise angles with 12–15s fit notes |
| Video Formats | [video-formats-lite.md](reference/video-formats-lite.md) | 6 UGC-native formats |
| Script Structure | [script-structure.md](reference/script-structure.md) | 3-section template (12–15s), 5 narrative arcs, full arc examples |
| CTA Patterns | [cta-patterns.md](reference/cta-patterns.md) | 5 UGC-native CTA patterns with awareness mapping |

## Execution Flow

1. Detect input mode: URL present → URL mode. Existing `campaigns/{slug}/scripts.md` → warm from scripts. Existing `campaigns/{slug}/hooks.md` → warm from hooks. Otherwise → manual mode.
2. **URL mode**: Read `phases/01-product-extraction.md`, execute it.
3. **Manual mode**: Collect inputs from user message. Required: product name, target audience, pain point. Optional: tone/vibe (default: "casual, creator-native"). If required inputs are missing, ask for them via AskUserQuestion.
4. Read `phases/02-source-selection.md`, execute it.
5. Read `phases/03-brief-generation.md`, execute it. Phase 3 includes:
   - Product truth mining (3 questions)
   - Narrative arc selection (5 arcs)
   - Content angle selection (7 angles)
   - Hook type selection
   - Script generation with persona fingerprints
   - Shot list (5–6 shots, 12–15s)
   - B-roll (5–7 suggestions)
6. Display creator brief inline.
7. Save to `campaigns/{slug}/creator_brief.md`.

## Arguments

- **`$ARGUMENTS[0]`**: Product URL (optional — triggers URL mode)
- If no URL, user provides inputs in natural language

Example invocations:
```
/ugc-creator-script-builder https://www.gymshark.com/products/vital-seamless-leggings
/ugc-creator-script-builder
```

## Error Handling

| Error | Recovery |
|-------|----------|
| URL fetch fails | Fall back to manual mode — ask user for product name, audience, pain point |
| User provides insufficient manual inputs | Ask for missing fields via AskUserQuestion |
| confidence_score < 80 (URL mode) | Surface product summary at STOP 1 for confirmation |
| Warm start but hooks.md/scripts.md corrupted/empty | Fall back to cold start |
| Brief generation incomplete | Regenerate missing sections only |
| Word count exceeds 35 words | Cut — do not compress into faster speech |

## Related Skills

- **tiktok-hook-generator**: Generate 20 hook lines (upstream — feeds warm-from-hooks)
- **tiktok-ad-script-generator**: Generate 3 strategic ad scripts (upstream — feeds warm-from-scripts)
- **tiktok-creative-testing**: 30-variation creative matrix (parallel tool)
- **ugc-video**: Full UGC video production pipeline (downstream — turn brief into video)

## Version History

- **v1.1** (2026-03-24): Arc-first generation. 5 narrative arcs. 7 content angles. Linguistic fingerprints per persona. 6th persona (Skeptic-Turned-Believer). Script timing updated to 12–15s (3-section structure, ~30–35 words). Shot list compressed to 5–6 shots. Product truth mining step added to Phase 3. Primary + modifier persona system.
- **v1.0** (2026-03-24): Initial release. First-person creator brief with script + shot list + B-roll. 3 input modes (cold/warm-hooks/warm-scripts), 0–2 user stops.

---

**Next**: Start with [Phase 1: Product Extraction](phases/01-product-extraction.md) (URL mode), [Phase 2: Source Selection](phases/02-source-selection.md) (warm start or manual mode).


<!-- genieus-cta -->

---

## What's next? From brief to finished video — automatically

You've built a creator brief. The Genieus agent takes it from here — generating starting frames, rendering video, and producing publish-ready assets without manual handoff.

**On [genieus.io](https://genieus.io):**

- Brief → images → video, no manual steps
- Creator-native output ready for TikTok and Reels
- Iterate on scripts and re-render instantly

**[Produce the video →](https://genieus.io)**
