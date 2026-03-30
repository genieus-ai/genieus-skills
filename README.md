# Genieus Creative Skills

AI-powered content creation skills for Claude Code and other AI coding agents. Generate professional images, videos, and UGC-style product content using Google Gemini, Veo, and Kling models.

## Skills

| Skill | Description |
|-------|-------------|
| **generate-image** | Image generation with Gemini — text-to-image, editing, multi-variant, reference-based composition |
| **generate-video** | Video generation with Veo 3.1 and Kling v3.0 — text-to-video and image-to-video with native audio |
| **ugc-video** | End-to-end UGC product video creation from a product URL — 2-stop pipeline with image variants and optional 15s video |

## Installation

### Claude Code (recommended — auto-installs CLI)

```
/plugin marketplace add genieus-io/genieus-skills
```

The CLI tools are automatically installed on your first session via a `SessionStart` hook.

### Any AI Agent (Claude Code, Cursor, GitHub Copilot, Gemini CLI)

```bash
npx skills add genieus-io/genieus-skills
```

Then install the CLI tools separately:

```bash
pip install genieus-creative-tools
```

### CLI Only (standalone)

```bash
pip install genieus-creative-tools
```

## Prerequisites

Set these environment variables for the providers you want to use:

| Variable | Required For | Get It From |
|----------|-------------|-------------|
| `GOOGLE_API_KEY` | Gemini image generation, Veo video | [Google Cloud Console](https://console.cloud.google.com/) |
| `WAVESPEED_API_KEY` | Kling video generation | [WaveSpeed Dashboard](https://wavespeed.ai/) |

## CLI Commands

After installation, three CLI commands are available:

```bash
# Generate images with Gemini
genieus-generate-image \
  --provider google \
  --model gemini-2.5-flash-image \
  --prompt "A photorealistic product shot" \
  --output image.png

# Generate videos with Veo or Kling
genieus-generate-video \
  --provider wavespeed \
  --model kling-v3.0-std \
  --prompt "Creator holds product and speaks to camera" \
  --image starting_frame.png \
  --output video.mp4 \
  --duration 15

# Retry a failed Veo video download
genieus-download-video \
  --file files/abc123 \
  --output video.mp4
```

## Skill Usage

After installing skills, invoke them in your AI agent:

- `/generate-image` — Generate or edit images
- `/generate-video` — Generate videos from text or images
- `/ugc-video <product-url>` — Create UGC-style product videos from a URL

## Documentation

Each skill includes comprehensive reference documentation:

- **generate-image**: Model comparison, prompting best practices, generation/editing templates, character consistency
- **generate-video**: Veo & Kling model docs, prompt guide, examples
- **ugc-video**: Creator personas, UGC formats, hook structures, content clusters, scoring dimensions, creative direction schemas

## License

MIT — see [LICENSE](LICENSE)
