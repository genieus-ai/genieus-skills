# Model Registry

Model reference for image and video generation phases. **IMPORTANT**: Always use the `generate-image` and `generate-video` CLI tools shown below. Do NOT write Python scripts to call APIs directly.

## Image Generation — `generate-image` CLI (Phase 6)

### Models

| Model | ID | Max Refs | Resolution | Speed | Use When |
|-------|-----|----------|-----------|-------|----------|
| **Gemini 3 Pro** | `gemini-3-pro-image-preview` | 14 | 2K | ~10-20s | **Default.** Best composition, up to 14 refs. |
| Gemini 2.5 Flash [FALLBACK] | `gemini-2.5-flash-image` | 3 | Default | ~6-12s | Fallback only. Faster but lower quality. |

### CLI Usage

```bash
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "your prompt here" \
  --output path/to/output.png \
  --aspect-ratio 9:16 \
  --references path/to/ref1.png \
  --references path/to/ref2.png \
  --variants 4
```

| Flag | Required | Description |
|------|----------|-------------|
| `--provider` | Yes | Always `google` |
| `--model` | Yes | Model ID from table above |
| `--prompt` | Yes | Image generation prompt (80-150 words for UGC) |
| `--output` | Yes | Output path. With `--variants`, appends `_1`, `_2`, etc. |
| `--aspect-ratio` | No | e.g. `9:16`, `16:9`, `1:1`. Default: `1:1` |
| `--references` | No | Product reference images. Repeat flag for multiple. Max 3 for Flash, 14 for Pro. |
| `--variants` | No | Number of variants to generate concurrently (default: 1) |
| `--image-size` | No | `2K` for high resolution (Pro only) |

**Output**: JSON result with `status`, `output_files`, `elapsed_seconds`, `metadata`.

**No product images?** Omit `--references` flags entirely.

## Video Generation — `generate-video` CLI (Phase 7)

### Models

| Model | ID | Duration | Audio | Mode | Use When |
|-------|-----|----------|-------|------|----------|
| **Kling v3.0 Standard** | `kling-v3.0-std` | 3-15s | Yes (default on) | image-to-video | **Default.** Best balance of quality and speed. |
| Kling v3.0 Pro | `kling-v3.0-pro` | 3-15s | Yes (default on) | image-to-video | Higher quality. Use when Standard is insufficient. |

### CLI Usage

```bash
generate-video \
  --provider wavespeed \
  --model kling-v3.0-std \
  --prompt "motion description here" \
  --image path/to/starting_frame.png \
  --output path/to/output.mp4 \
  --duration 12
```

| Flag | Required | Description |
|------|----------|-------------|
| `--provider` | Yes | Always `wavespeed` for Kling |
| `--model` | Yes | Model ID from table above |
| `--prompt` | Yes | Arc-aware motion description (50-150 words) |
| `--image` | Yes | Starting frame image (I2V mode). Aspect ratio inherited. |
| `--output` | Yes | Output `.mp4` path |
| `--duration` | Yes | Always `12` for UGC pipeline. Valid range: 3-15. |

**Not needed**: `--aspect-ratio` (inherited from image), `--person-generation` (Kling handles automatically), `--negative-prompt` (not supported by Kling).

**Output**: JSON result with `status`, `output_files`, `elapsed_seconds`, `metadata`. Tool handles polling internally (typically 60-180s, up to 6 minutes).

**CRITICAL**: `generate-video` blocks until complete. Do NOT run in background.

### Deprecated Models

| Model | ID | Status | Notes |
|-------|-----|--------|-------|
| Veo 3.1 [DEPRECATED] | `veo-3.1-generate-preview` | Replaced by Kling v3.0 | Max 8s, required `--person-generation`, `--negative-prompt` |
| Veo 3.1 Fast [DEPRECATED] | `veo-3.1-fast-generate-preview` | Replaced by Kling v3.0 | Speed variant of Veo 3.1 |

## Update Instructions

To add/update/disable models:
1. Edit this file only — no changes to phase prompts required
2. Phase 6 and Phase 7 read this file and use the model ID and CLI from here
3. Mark deprecated models with `[DEPRECATED]` — do not delete entries
