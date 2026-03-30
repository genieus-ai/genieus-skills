# Veo 3.1 Generate Preview

**Model ID:** `veo-3.1-generate-preview`

Full-featured video generation model with native audio. Best for production-quality video content.

## Key Features

- Native audio generation from prompt cues (dialogue in quotes, ambient sound descriptions)
- Text-to-video and image-to-video modes
- Duration: 4, 6, or 8 seconds
- Aspect ratio: `16:9` (landscape) or `9:16` (portrait)
- Resolution: 720p via CLI
- SynthID watermark on all generated videos

## Modes

### Text-to-Video

Generate video from a text prompt only.

```bash
generate-video \
  --provider google \
  --model veo-3.1-generate-preview \
  --prompt "A cinematic drone shot over coastal cliffs at golden hour" \
  --output video.mp4 \
  --aspect-ratio 16:9
```

`--person-generation`: Use `allow_all` when generating people.

### Image-to-Video

Animate a starting image. The image becomes the first frame of the video.

```bash
generate-video \
  --provider google \
  --model veo-3.1-generate-preview \
  --prompt "The creator leans forward and speaks to camera" \
  --image starting_frame.png \
  --output video.mp4 \
  --aspect-ratio 9:16 \
  --person-generation allow_adult
```

**REQUIRED:** `--person-generation allow_adult` is mandatory for image-to-video mode.

## Person Generation Constraints

| Mode | Allowed Values |
|------|---------------|
| Text-to-video | `allow_all` |
| Image-to-video | `allow_adult` (required) |

## Audio

Veo 3.1 generates **native audio** from the prompt. Use these cue types:

| Cue Type | Technique | Example |
|----------|-----------|---------|
| Dialogue | Use quotes for speech | *"This must be the key," he murmured.* |
| Sound effects | Describe sounds explicitly | *tires screeching loudly, engine roaring* |
| Ambient | Describe the soundscape | *A faint, eerie hum resonates in the background.* |

More audio detail = richer soundtrack.

## Latency

- Typical: 60-120 seconds
- Peak hours: up to 6 minutes
- The CLI handles polling internally — command blocks until complete

## Not Exposed in CLI (API-Only Features)

These features are available in the raw Veo API but not in the `generate-video` CLI:

- **Resolution selection** (`1080p`, `4k`) — CLI outputs 720p
- **Video extension** — Extend existing Veo videos
- **Interpolation** — Specify first and last frames
- **Reference images** — Guide style/content with up to 3 reference images
