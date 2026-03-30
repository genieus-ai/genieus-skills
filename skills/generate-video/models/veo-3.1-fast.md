# Veo 3.1 Fast Generate Preview

**Model ID:** `veo-3.1-fast-generate-preview`

Speed-optimized variant of Veo 3.1. Identical feature set — only latency differs.

## When to Use

- Rapid iteration and prompt testing
- Programmatic / batch video generation
- A/B testing creative concepts
- When speed matters more than maximum quality

## Key Features

Same as [Veo 3.1](veo-3.1.md):
- Native audio generation
- Text-to-video and image-to-video modes
- Duration: 4, 6, or 8 seconds
- Aspect ratio: `16:9` or `9:16`
- Resolution: 720p via CLI
- `--person-generation allow_adult` required for image-to-video

## CLI Example

```bash
generate-video \
  --provider google \
  --model veo-3.1-fast-generate-preview \
  --prompt "Quick test: creator holds product and smiles at camera" \
  --output test_video.mp4 \
  --aspect-ratio 9:16 \
  --duration 4
```

## vs. Veo 3.1

| | Veo 3.1 | Veo 3.1 Fast |
|---|---|---|
| **Speed** | Standard (60-120s) | Faster |
| **Quality** | Production | Good (slightly lower) |
| **Features** | Full | Identical |
| **Best for** | Final output | Iteration, testing |
