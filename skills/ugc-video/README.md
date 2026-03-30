# UGC Video Generator Skill — v5.0 (Kling 12s)

Generate UGC-native video content for TikTok and Instagram Reels from a product URL. Redesigned from 3 stops to **2 stops**, with merged creative phases and 4 image variants. Target: **4-8 minutes end-to-end**.

## File Structure

```text
ugc-video-fast/
├── SKILL.md                              # Orchestrator — 2-stop flow
├── README.md                             # This file
├── phases/
│   ├── 01-02-business-strategy.md        # Merged: URL → profile + 4 scored topics
│   ├── 03-05-creative-package.md         # Merged: creative direction + brief + imgPrompt + shot list (1 LLM call)
│   ├── 06-image-generation.md            # 4 variants, async semaphore, concurrency=4
│   ├── stop-2-image-review.md            # Pick 1 of 4 images + shot list review + video opt-in
│   └── 07-video-generation.md            # Kling motion prompt (50-150 words), auto-fires after STOP 2
└── reference/
    ├── ugc-creator-personas.md           # 5 UGC creator voices
    ├── ugc-formats.md                    # 6 UGC-native video formats
    ├── hook-structures.md                # 5 proven hook patterns
    ├── content-clusters.md               # 3 creator-oriented clusters
    ├── scoring-dimensions.md             # Topic + brief scoring dimensions
    ├── creative-direction-schema.md      # Creative direction JSON schema
    ├── ugc-brief-schema.md               # UGC brief JSON schema
    └── model-registry.md                 # Image + video model selection
```

## Usage

```text
/ugc-video-fast https://www.example.com/product-page
```

## User Journey (2 Stops)

| Stop | What the User Sees | Decision | Time |
|------|-------------------|----------|------|
| **STOP 1** | Product summary + top 4 topics | Pick 1 topic | ~30s |
| **STOP 2** | 4 image variants + shot list (12s, 3 beats, 1 hook) | Pick 1 image + video opt-in | ~30-60s |

**Between stops**: Everything runs automatically. Phase 3-5 runs as a single LLM call. Phase 6 generates 4 images concurrently.

## What Changed (v3 → v4)

| Component | v3.0 (3 stops, ~12-22 min) | v4.0 (2 stops, ~4-8 min) |
|-----------|--------------------------|----------------------|
| Stops | 3 | 2 |
| Creative tracks | 2 parallel (A/B) | 1 single direction |
| Phases 3+4+5a+5b | 4 sequential LLM calls | 1 merged LLM call |
| Topic selection | Pick 2 from 3 | Pick 1 from 4 |
| Image variants | 2 (one per track) | 4 (same direction, visual diversity) |
| Shot list timing | After STOP 2 (sequential blocker) | Generated in Phase 3-5 merge (no blocker) |
| STOP 2 | Brief + image comparison (A vs B) | 4 images + shot list + video opt-in |
| STOP 3 | Shot list review + video opt-in | Eliminated (absorbed into STOP 2) |
| Hook variants | 3 (user picks at video gen) | 1 (no selection needed) |
| Video duration | 30s (4 beats) | 12s (3 beats: Hook → Build → Payoff) |
| Video trigger | After STOP 3 approval | Auto-fires after STOP 2 selection |

## Campaign Output Structure

```text
campaigns/{product-slug}/
├── product_context.json          # Phase 1+2
├── product_images/               # Phase 1+2
├── topic_shortlist.md            # Phase 1+2
├── creative_direction.json       # Phase 3-5 (includes imgPrompt)
├── shot_list.md                  # Phase 3-5
├── images/
│   ├── starting_frame_1.png      # Phase 6 variant 1
│   ├── starting_frame_2.png      # Phase 6 variant 2
│   ├── starting_frame_3.png      # Phase 6 variant 3
│   ├── starting_frame_4.png      # Phase 6 variant 4
│   └── starting_frame.png        # Selected variant (post STOP 2)
└── videos/
    └── ugc_video.mp4             # Phase 7 (optional)
```

## Key Design Decisions

1. **2 stops, not 3**: Merged shot list review + video opt-in into image selection stop.
2. **Single creative direction**: Explore visually (4 images) not conceptually (A/B tracks). Faster and simpler.
3. **Merged Phase 3-5**: One LLM call produces creative direction (with imgPrompt inline) + shot list. No brief, no starting_frame.json.
4. **4 image variants**: Same imgPrompt, different visual interpretations. Async semaphore means no additional wall time.
5. **Auto-fire video**: No extra approval gate between image selection and video generation.
6. **Model registry**: Model IDs read from file, not hardcoded in phases.

## Dependencies

- `generate-image` CLI — Gemini image generation (Phase 6, inlined in skill)
- `generate-video` CLI — Kling video generation (Phase 7, optional, inlined in skill)
- Google AI API key — required for Phase 6
- WaveSpeed API key — required for Phase 7

## Version History

- **v5.0** (2026-03-19): Kling v3.0 Standard replaces Veo 3.1. 12s video (optimised for lip sync), 3-beat structure, concise motion prompts.
- **v4.3** (2026-03-11): Merged imgPrompt into creative_direction.json. Eliminated starting_frame.json. Phase 3-5 now produces 2 artifacts (down from 3). One fewer JSON file write and read per run.
- **v4.2** (2026-03-11): Eliminated ugc_brief.json + platform_captions.md. Dropped topic/brief scoring. Trimmed creative_direction.json. Starting frame derives directly from creative direction. Phase 3-5 reference files 6→3.
- **v4.1** (2026-03-10): 8s video — single hook (no variants), 2-beat structure (Hook + Reveal), eliminated hook selection step
- **v4.0** (2026-03-10): Maximum speed — 3 stops → 2, A/B tracks → single direction, 4 merged phases → 1 LLM call, 4 image variants
- **v3.0** (2026-03-08): Speed-optimised — 8 checkpoints → 3 stops, parallel creative tracks
- **v2.0** (2026-03-07): Deep UGC realism overhaul
- **v1.0** (2026-03-06): Initial release
