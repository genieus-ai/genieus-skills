---
name: generate-video
description: Generate videos using the generate-video CLI and retry failed downloads
  with download-video. Use when creating videos with Veo models (veo-3.1-generate-preview,
  veo-3.1-fast-generate-preview) or Kling models (kling-v3.0-pro, kling-v3.0-standard),
  text-to-video, image-to-video, or retrying video downloads.
user-invocable: true
slug: generate-video
tagline: Text to video. Image to video. Any model.
category: video
icon: 🎬
keywords:
- text to video
- AI video generation
- Veo video model
- Kling video
- image to video
stats:
- value: '2'
  label: Model providers
- value: <60s
  label: Generation time
- value: Free
  label: Open source
faq:
- q: What video models are supported?
  a: Google Veo 3.1 (standard and fast variants with native audio) and WaveSpeed Kling
    3.0 (pro and standard). Veo excels at quality, Kling is great for longer clips up to 15 seconds.
- q: Can I generate video from an existing image?
  a: Yes — both Veo and Kling support image-to-video generation. Pass a starting frame
    and the model animates it with your text prompt guiding the motion.
- q: What if my video download fails?
  a: Use the companion download-video CLI to retry failed Veo downloads. Generated
    videos expire after 2 days on Google's servers, so retry before then.
install:
  skillsmp_url: https://skillsmp.com/skill/generate-video
  github_url: https://github.com/genieus/genieus-skills/tree/main/skills/generate-video
display-name: "Generate Video from Text or Image"
display-description: |
  Create videos from text prompts or starting images using Google Veo and WaveSpeed Kling models. Text-to-video, image-to-video, with native audio support and up to 15-second clips — ideal for product videos, ad creatives, and social content.
sample-output: |
  ✓ Model: Veo 3.1 (standard)
  ✓ Prompt: "Creator holds skincare product, speaks to camera, warm indoor lighting"
  ✓ Starting image: images/starting_frame.png
  ✓ Duration: 8s | Aspect: 9:16 | Audio: native
  ✓ Generation time: 87s
  ✓ Output: videos/creator_shot.mp4 (12.4 MB)
related-slugs:
  - generate-image
  - ugc-video
try-it-command: "/generate-video --prompt 'your video description' --model veo-3.1-generate-preview"
features:
  - name: "Text-to-video"
    color: "accent"
    description: "Create video from text descriptions with native audio"
  - name: "Image-to-video"
    color: "cyan"
    description: "Animate a starting frame image with motion guided by your prompt"
  - name: "Multi-model"
    color: "orange"
    description: "Choose between Veo 3.1 (quality) and Kling 3.0 (speed, longer clips)"
case-study:
  title: "Product Demo · Veo 3.1"
  input:
    prompt: "Creator holds skincare product, speaks to camera"
    model: "veo-3.1-generate-preview"
    starting_image: "starting_frame.png"
  output: |
    ✓ Model: Veo 3.1 (standard)
    ✓ Starting image: starting_frame.png (9:16)
    ✓ Duration: 8s | Audio: native
    ✓ Generation time: 87s
    ✓ Output: videos/creator_shot.mp4 (12.4 MB)

    Video shows creator naturally speaking while holding product,
    warm indoor lighting, slight camera motion.
    Audio: ambient room tone with natural speech cadence.
---

# generate-video CLI

Generate videos using Google Veo or WaveSpeed Kling models. The CLI handles API calls, async polling, video download, and JSON output. A companion `download-video` CLI retries failed Veo downloads.

## When to Use This Skill

- User asks to generate or create a video
- User needs text-to-video or image-to-video generation
- User mentions Veo, Kling, video generation, or specific model IDs
- User needs to retry a failed video download (`download-video`)

## generate-video CLI Usage

```bash
generate-video \
  --provider google \
  --model <model-id> \
  --prompt "your prompt" \
  --output path/to/output.mp4 \
  [--image path/to/starting_frame.png] \
  [--aspect-ratio 9:16] \
  [--negative-prompt "what to exclude"] \
  [--person-generation allow_adult] \
  [--duration 8]
```

### Flags

| Flag | Required | Default | Description |
|------|----------|---------|-------------|
| `--provider` | Yes | — | Provider name: `google` (Veo) or `wavespeed` (Kling) |
| `--model` | Yes | — | Model ID (see Model Comparison below) |
| `--prompt` | Yes | — | Generation prompt (200-400 words recommended for quality) |
| `--output` | Yes | — | Output `.mp4` file path |
| `--image` | No | — | Starting frame image for image-to-video mode |
| `--aspect-ratio` | No | `9:16` | `16:9`, `9:16`, or `1:1` (Kling only supports these three) |
| `--negative-prompt` | No | — | Describe what NOT to include |
| `--person-generation` | No | — | `allow_all` (text-to-video) or `allow_adult` (required for image-to-video) |
| `--duration` | No | — | Duration in seconds. **Veo:** `4`, `6`, or `8` (default: 8). **Kling:** any integer 3–15 (default: 5) |

### Async Behavior

The command **blocks until complete** — it handles polling internally. Typical time: 60-120 seconds, up to 6 minutes at peak. Progress messages appear on stderr. Do NOT run in background.

### Video Retention

Generated videos expire after **2 days** on Google's servers. The CLI downloads immediately after generation. If download fails, use `download-video` to retry before expiry.

## download-video CLI Usage

Retry downloading a previously generated Veo video when `generate-video` succeeded at generation but failed at download. **Veo only** — Kling downloads are handled directly and do not support retry.

```bash
download-video \
  --file <file-name> \
  --output path/to/output.mp4
```

| Flag | Required | Description |
|------|----------|-------------|
| `--file` | Yes | File name from error metadata (e.g., `files/abc123`) |
| `--output` | Yes | Output file path |

**When to use:** The `generate-video` error response has `error_code: "download_failed"` and `metadata.file_name` is present:

```json
{
  "status": "error",
  "error_code": "download_failed",
  "error_message": "Connection reset",
  "metadata": {"file_name": "files/abc123"}
}
```

Retry with: `download-video --file files/abc123 --output video.mp4`

## Model Comparison

| Model | Provider | ID | Audio | Speed | Best For |
|-------|----------|----|-------|-------|----------|
| **Veo 3.1** | `google` | `veo-3.1-generate-preview` | Native | Standard (60-120s) | Full-featured generation, native audio, production quality |
| **Veo 3.1 Fast** | `google` | `veo-3.1-fast-generate-preview` | Native | Faster | Rapid iteration, programmatic use, A/B testing |
| **Kling v3.0 Pro** | `wavespeed` | `kling-v3.0-pro` | Yes (default on) | Standard | High-quality generation, complex scenes |
| **Kling v3.0 Standard** | `wavespeed` | `kling-v3.0-std` | Yes (default on) | Faster | Quick iteration, simpler scenes |

See [models/veo-3.1.md](models/veo-3.1.md), [models/veo-3.1-fast.md](models/veo-3.1-fast.md), and [models/kling-v3.md](models/kling-v3.md) for details.

## JSON Output

All output goes to **stdout** as JSON. Progress messages go to **stderr**.

### Success

```json
{
  "status": "success",
  "provider": "google",
  "model": "veo-3.1-generate-preview",
  "output_files": ["videos/ugc_video.mp4"],
  "elapsed_seconds": 94.2,
  "metadata": {"aspect_ratio": "9:16", "mode": "image-to-video"}
}
```

### Error

```json
{
  "status": "error",
  "provider": "google",
  "model": "veo-3.1-generate-preview",
  "error_code": "download_failed",
  "error_message": "Connection reset",
  "elapsed_seconds": 85.3,
  "metadata": {"file_name": "files/abc123"}
}
```

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Success |
| `1` | Generation or download failed |
| `2` | Invalid provider or model |
| `3` | Proxy unreachable |

## Error Handling

| `error_code` | Meaning | Recovery |
|--------------|---------|----------|
| `generation_failed` | General failure | Check prompt, retry |
| `content_policy` | Prompt violates policy | Adjust prompt |
| `timeout` | Generation took >6 min | Retry once |
| `download_failed` | Generation OK, download failed | Use `download-video --file <metadata.file_name>` to retry |
| `quota_exceeded` | Rate limit hit | Wait 30s, retry |
| `proxy_unreachable` | GenAI proxy is down | Cannot proceed, skip generation |

## Examples

### Text-to-video

```bash
generate-video \
  --provider google \
  --model veo-3.1-generate-preview \
  --prompt "A cinematic drone shot over a coastal cliff at golden hour, waves crashing below" \
  --output videos/drone_shot.mp4 \
  --aspect-ratio 16:9
```

### Image-to-video (UGC style)

```bash
generate-video \
  --provider google \
  --model veo-3.1-generate-preview \
  --prompt "The creator leans forward and speaks directly to camera..." \
  --image images/starting_frame.png \
  --output videos/ugc_video.mp4 \
  --aspect-ratio 9:16 \
  --person-generation allow_adult \
  --negative-prompt "professional lighting, studio setup, cinematic, polished"
```

### Download retry

```bash
# After generate-video returns error_code "download_failed" with metadata.file_name
download-video \
  --file files/abc123 \
  --output videos/ugc_video.mp4
```

### Fast model for iteration

```bash
generate-video \
  --provider google \
  --model veo-3.1-fast-generate-preview \
  --prompt "Quick test: creator holds product and smiles" \
  --output videos/test.mp4 \
  --aspect-ratio 9:16 \
  --duration 4
```

### Kling text-to-video

```bash
generate-video \
  --provider wavespeed \
  --model kling-v3.0-pro \
  --prompt "A product rotating on a turntable with soft studio lighting" \
  --output videos/product_spin.mp4 \
  --aspect-ratio 1:1
```

## Prompting

Descriptive detail elevates video output. Include audio cues for Veo 3.1's native audio. See:

- **[Prompt guide](prompting/guide.md)** — Writing basics, audio cues, negative prompts, prompt elements
- **[Examples](prompting/examples.md)** — Curated prompt examples with expected output descriptions

## Limitations

### Veo

- All generated videos include a SynthID watermark
- Latency: 11 seconds to 6 minutes (peak hours)
- Video retention: 2 days on server — download before expiry
- Resolution: 720p via CLI (1080p/4K are API-only, not exposed in CLI)
- **Not exposed in CLI** (API-only features): video extension, interpolation, reference images, resolution selection

### Kling

- Resolution: 720p (fixed per aspect ratio)
- Audio generated by default (no flag needed)
- CLI sends a default `negative_prompt` automatically (text, captions, distortion). Override with `--negative-prompt` if needed.
- `--person-generation` flag is accepted but not used by WaveSpeed API


<!-- genieus-cta -->

---

## What's next? Combine with hooks and scripts for a full campaign

You've generated a video clip. The Genieus platform pairs it with AI-generated hooks, scripts, and creative variations — turning a single video into a complete ad campaign.

**On [genieus.io](https://genieus.io):**

- Video + hooks + scripts = complete ad campaign
- 30-variation creative testing matrix
- Batch production across multiple products

**[Build a full campaign →](https://genieus.io)**
