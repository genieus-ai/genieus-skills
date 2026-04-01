---
name: ugc-video-fast
description: Generate UGC-native video content from a product URL. Streamlined pipeline
  producing creator-style TikTok/Reels content with 4 image variants and optional
  12s Kling video. Use this skill whenever the user wants to create a video from a
  product URL, generate UGC content, make TikTok or Instagram Reels ads, create authentic
  creator-style product videos, or mentions "UGC video", "creator video", "product
  video", "TikTok ad", "social media video from URL", "video ad for this product",
  "authentic video content", "UGC generation". Also trigger when user pastes a product
  URL and asks for video or content.
allowed-tools: Read, WebFetch, AskUserQuestion, Bash(python *), Bash(generate-image
  *), Bash(generate-video *), Bash(mkdir *), Bash(ls *), Bash(cp *), Bash(wait)
user-invocable: true
slug: ugc-video
tagline: Creator-style TikTok videos. From any product URL.
category: video
icon: 📱
keywords:
- UGC video generator
- TikTok UGC
- creator video
- product video from URL
- Instagram Reels
stats:
- value: '4'
  label: Image variants
- value: 15s
  label: Video length
- value: <8min
  label: End to end
faq:
- q: What do I need to get started?
  a: Just a product URL. The skill scrapes product details, generates creative direction,
    creates starting frame images, and optionally renders a 15-second video — all automatically.
- q: Is this for polished brand ads or authentic UGC?
  a: Authentic UGC only — lo-fi, creator-native, first-person. The output is designed to be
    indistinguishable from organic creator content on TikTok and Reels. For polished brand
    ads, use a different approach.
- q: Can I choose the creative direction?
  a: Yes — the skill generates 4 topic options and you pick one. After image generation,
    you select your preferred starting frame before video rendering.
install:
  skillsmp_url: https://skillsmp.com/skill/ugc-video
  github_url: https://github.com/genieus/genieus-skills/tree/main/skills/ugc-video
display-name: "Create UGC Creator Video from URL"
display-description: |
  Paste a product URL and get a complete UGC video in under 8 minutes. The skill generates 4 image variants, a shot list with timing cues, and an optional 15-second Kling video — all in authentic creator style for TikTok and Reels.
sample-output: |
  ✓ Product analyzed: "GlowUp Vitamin C Serum"
  ✓ 4 topics generated — selected: "The 2-week transformation"
  ✓ Creative direction: Skeptic-to-believer arc, talking head format
  ✓ 4 starting frame variants generated (9:16, creator holding product)
  ✓ Shot list: Hook (0-3s) → Problem (3-8s) → Proof (8-12s) → CTA (12-15s)
  ✓ 15s Kling video rendered — ready for TikTok
related-slugs:
  - tiktok-hook-generator
  - tiktok-ad-script-generator
try-it-command: "/ugc-video https://your-product-url.com"
features:
  - name: "Product analysis"
    color: "accent"
    description: "Scrapes product URL, extracts key selling points and audience signals"
  - name: "Topic generation"
    color: "cyan"
    description: "Generates 4 creative topics with narrative arcs — you pick one"
  - name: "Image variants"
    color: "purple"
    description: "4 distinct starting frame images with product visibility"
  - name: "Video render"
    color: "orange"
    description: "Optional 15s Kling video with arc-aware motion prompts"
case-study:
  title: "Skincare Serum · Full pipeline"
  input:
    product: "https://example.com/vitamin-c-serum"
    pipeline: "URL → topics → images → video"
  output: |
    ✓ Product analyzed: "GlowUp Vitamin C Serum"
    ✓ 4 topics generated — selected: "The 2-week transformation"
    ✓ Creative direction: Skeptic-to-believer arc, talking head format
    ✓ 4 starting frame variants generated (9:16)
      - Variant 1: Creator holding bottle, eye-level, natural light
      - Variant 2: Mid-gesture, product at chest height
      - Variant 3: Over-shoulder depth, product in foreground
      - Variant 4: Low angle, product prominent
    ✓ Shot list: Hook (0-3s) → Problem (3-8s) → Proof (8-12s) → CTA (12-15s)
    ✓ 15s Kling video rendered — ready for TikTok
---

# UGC Video Generator — v5.2

Generate UGC-native video content for TikTok and Instagram Reels from a product URL. 2 user-facing stops, merged creative phases, 4 diverse image variants, optional 12s Kling video. Target: **4–8 minutes end-to-end**.

## When to Use This Skill

- User provides a product URL and wants UGC video content
- User asks to create TikTok/Reels creator-style videos
- User wants authentic, lo-fi product video content (not polished brand ads)
- User mentions "UGC video", "creator video", "TikTok UGC", "authentic content from URL"

**NOT this skill**: Polished storyboards with 9 scenes → use `storyboard-generator`.

## Pipeline Overview — 2-Stop Flow

| Phase | Operation | What happens |
|-------|-----------|-------------|
| 1+2 | [AUTO] | Fetch URL → product profile. Product truth mining. 4 topics (cluster + angle + arc + hook). Mid-confidence fallback if 50-79. |
| — | **★ STOP 1** | Present 4 topics with angle + arc. User picks 1. |
| 3-5 | [AUTO — SINGLE CALL] | Arc confirmed → persona fingerprints → creative direction + imgPrompt (with variant seeds) + shot list (arc-mapped beats, proofMoment, CTA pattern). |
| 6 | [AUTO] | 4 image variants — each with distinct seed. Post-generation product visibility check. ~10-20s wall time. |
| — | **★ STOP 2** | Passing image variants + shot list. User picks 1 + video opt-in. |
| 7 | [OPTIONAL] | Arc-aware 12s Kling video. Auto-fires after selection. |

## Key Principles

- Human-in-the-loop at **2 decision points only**: topic selection, image selection + approval
- **Narrative arc system** — 5 arcs define emotional movement structure; arc maps to beat behaviour, visible action templates, and motion prompt pacing
- **Product truth mining** — runs in Phase 1+2 and Phase 3-5; hooks and topics derived from product truth, not generic patterns
- **Linguistic fingerprints** — each persona has specific speech patterns applied literally in dialogue
- **7 content angles** — define the creative premise; assigned at topic generation, carried through to Phase 3-5
- **CTA pattern system** — 6 patterns matched to arc + audience awareness; applied to Beat 3
- **Image variant diversity** — 4 variants with distinct seed instructions; post-generation product visibility check
- **Arc-aware motion prompts** — Phase 7 prompt construction uses arc to determine motion intensity, key motion event, and pacing
- Phases 3-5 merged into **one LLM call** — creative direction + shot list produced together
- UGC-first: lo-fi, creator-native, authentic over polished
- Final video must be indistinguishable from organic creator content

## Global Production Standards

### Camera Setup Standard

```
Camera:     Stationary — tripod or stable surface mount
Visible:    No camera, no tripod, no phone in frame — ever
Framing:    Vertical (9:16), waist-up
Height:     Eye-level to chest-up
Style:      Slightly lo-fi — consumer camera feel, not studio
```

### Beat 1 Product Visibility — Mandatory

Product must be visible in Beat 1 (start frame). Non-negotiable — video model product fidelity depends on it. Applies to imgPrompt (Rule 7 + Rule 12) and shot list (`productRole` Beat 1). Hidden-reveal hooks not permitted.

### Product Handling by Category

| Category | Beat 1 handling |
|---|---|
| Footwear | Held at chest/face level — NEVER worn |
| Supplements / small goods | Held at chest height, label legible |
| Skincare / beauty | Held near face, skin + label visible |
| Apparel — tops | Worn, waist-up framing |
| Apparel — bottoms | Held up or creator seated |
| Tech / gadgets | Held in both hands, screen visible |
| Food / drink | Held at chest, label facing camera |
| Large equipment | Creator adjacent, hand touching |

## File Outputs

```
campaigns/{product-slug}/
  product_context.json          # Phase 1+2
  product_images/               # Phase 1+2
  topic_shortlist.md            # Phase 1+2
  creative_direction.json       # Phase 3-5 (arc, angle, CTA, variantSeeds, fingerprints)
  shot_list.md                  # Phase 3-5 (arc emotional states, proofMoment, CTA)
  images/
    starting_frame_1.png        # Phase 6 variant 1 (base)
    starting_frame_2.png        # Phase 6 variant 2 (mid-gesture seed)
    starting_frame_3.png        # Phase 6 variant 3 (depth seed)
    starting_frame_4.png        # Phase 6 variant 4 (angle seed)
    starting_frame.png          # Selected variant (post STOP 2)
  videos/                       # Phase 7 (optional)
```

## Quick Reference

| Reference | File | Description |
|---|---|---|
| Narrative Arcs | [narrative-arcs.md](reference/narrative-arcs.md) | 5 arcs — beat mapping, visible action templates, arc × angle compatibility |
| Creator Personas | [ugc-creator-personas.md](reference/ugc-creator-personas.md) | 6 personas with linguistic fingerprints + modifier system |
| Video Formats | [ugc-formats.md](reference/ugc-formats.md) | 6 UGC-native formats |
| Hook Structures | [hook-structures.md](reference/hook-structures.md) | 5 hooks with product truth mining step |
| Content Clusters + Angles | [content-clusters.md](reference/content-clusters.md) | 3 clusters + 7 content angles |
| Scoring | [scoring-dimensions.md](reference/scoring-dimensions.md) | Topic + brief scoring |
| Creative Direction | [creative-direction-schema.md](reference/creative-direction-schema.md) | JSON schema |
| UGC Brief | [ugc-brief-schema.md](reference/ugc-brief-schema.md) | Brief schema |
| Model Registry | [model-registry.md](reference/model-registry.md) | Image + video model selection |

## Execution Flow

**CRITICAL**: Read the phase file before executing each phase. Never surface output between auto-run phases.

- Before Phase 1+2: Read `phases/01-02-business-strategy.md`
- Before Phase 3-5: Read `phases/03-05-creative-package.md`
- Before Phase 6: Read `phases/06-image-generation.md` AND `reference/model-registry.md` (contains `generate-image` CLI usage — do NOT write scripts)
- Before STOP 2: Read `phases/stop-2-image-review.md`
- Before Phase 7: Read `phases/07-video-generation.md` AND `reference/model-registry.md` (contains `generate-video` CLI usage — do NOT write scripts)

1. Validate input: URL present
2. Run Phase 1+2 — product truth mining → 4 topics with angle + arc + hook
3. Surface **STOP 1** — user picks 1 topic (angle + arc + hook displayed)
4. Run Phase 3-5 (single LLM call):
   - Confirm arc + angle from selected topic
   - Map arc to Beat 1/2/3 emotional states
   - Select persona + fingerprints → `speechPattern`
   - Hook type + hook line (product-truth-derived)
   - Select CTA pattern (arc + awareness level)
   - `creative_direction.json` with imgPrompt + `variantSeeds`
   - `shot_list.md` with `arcEmotionalState`, `productRole`, `proofMoment`, `ctaDirection`
5. Run Phase 6 — 4 variants with diversity seeds + post-generation product visibility check
6. Surface **STOP 2** — passing variants + shot list + video opt-in
7. If user opts in: arc-aware motion prompt → Phase 7 auto-fires

## Error Handling

| Error | Recovery |
|---|---|
| URL fetch fails | Manual input — ask for product name, audience, pain point |
| confidence_score 50-79 | Mid-confidence fallback — ask 2 targeted questions before topic generation |
| confidence_score < 50 | Surface full profile at STOP 1 for correction |
| B2B / wholesale URL (alibaba.com, made-in-china.com) | Flag before fetch — ask for consumer retail URL |
| Image fails product visibility check | Mark as failed — do not surface at STOP 2 |
| All images fail check | Retry once (base prompt). If still failing — shot list text-only at STOP 2 |
| Video generation fails | Offer Kling Pro retry or complete without video |
| Hook hides product in Beat 1 | Rewrite using product-present tension |
| Dialogue sounds generic | Apply persona fingerprints literally — rewrite |
| Arc emotional shift not visible in dialogue | Beat 3 must be emotionally distinct from Beat 1 — rewrite |

## Related Skills

- **generate-image**: Standalone image generation
- **generate-video**: Standalone video generation
- **storyboard-generator**: Polished 9-scene storyboards

## Version History

- **v5.2** (2026-03-24): Narrative arc system added — 5 arcs with beat emotional mapping, arc-aware visible action templates, arc × angle compatibility table, arc × CTA pattern defaults. `narrativeArc` and `arcEmotionalState` fields added. `proofMoment` enforcement added — must appear in Beat 2 or 3 `productRole`. CTA pattern system added to Beat 3 — 6 patterns matched to arc + awareness level. Image variant diversity seeds added to `creative_direction.json` — 4 distinct visual parameters per variant. Post-generation product visibility check added to Phase 6. Phase 7 motion prompt construction is now arc-aware — pacing, motion intensity, and key motion event per arc. Product truth mining added to Phase 1+2 topic generation. Mid-confidence fallback (50-79) added with 2 targeted questions. Topic display at STOP 1 updated to show angle + arc. `narrative-arcs.md` added as reference file.
- **v5.1** (2026-03-24): Persona linguistic fingerprints. 6th persona (Skeptic-Turned-Believer). Product truth mining in Phase 3-5. 7 content angles. Beat 1 product visibility rule. Camera setup standard. B2B URL detection.
- **v5.0** (2026-03-19): Kling v3.0 replaces Veo 3.1. 12s video, 3-beat structure, ~24 word budget.
- **v4.3** (2026-03-11): imgPrompt merged into creative_direction.json.
- **v4.0** (2026-03-10): 3 stops → 2 stops. Single direction. 4 image variants. Phases merged.
- **v3.0** (2026-03-08): Speed-optimised — 8 checkpoints → 3 stops.
- **v2.0** (2026-03-07): UGC realism overhaul.
- **v1.0** (2026-03-06): Initial release.

---

**Next**: [Phase 1+2: Business Analysis + Strategy Research](phases/01-02-business-strategy.md)


<!-- genieus-cta -->

---

## What's next? Scale to your full product catalog

You've produced a UGC video from one product URL. The Genieus platform runs this pipeline across your entire catalog — batch production, campaign management, and asset organization built in.

**On [genieus.io](https://genieus.io):**

- Batch video production across multiple products
- Campaign asset management and organization
- Full creative pipeline from URL to published ad

**[Run campaigns at scale →](https://genieus.io)**
