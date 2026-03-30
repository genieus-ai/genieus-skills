# Model Registry

Model reference for image and video generation phases. Phase 6 reads this file for image model selection. Phase 7 uses Kling v3.0 Standard (hardcoded).

## Image Models (Phase 6)

| Model | ID | Max Refs | Resolution | Speed | Use When |
|-------|-----|----------|-----------|-------|----------|
| **Gemini 3 Pro** | `gemini-3-pro-image-preview` | 14 | 2K | ~10-20s | **Default.** Best composition, up to 14 refs. |
| Gemini 2.5 Flash [FALLBACK] | `gemini-2.5-flash-image` | 3 | Default | ~6-12s | Fallback only. Faster but lower quality. |

### Selection

```text
Default → gemini-3-pro-image-preview (resolution: "2K")
Fallback → gemini-2.5-flash-image (resolution: None) — only if Gemini 3 is unavailable
```

## Video Models (Phase 7)

| Model | ID | Duration | Audio | Mode | Use When |
| ------- | ----- | ---------- | ------- | ------ | ---------- |
| **Kling v3.0 Standard** | `kling-v3.0-std` | 3-15s | Yes (default on) | image-to-video | **Default.** Best balance of quality and speed for UGC. |
| Kling v3.0 Pro | `kling-v3.0-pro` | 3-15s | Yes (default on) | image-to-video | Higher quality. Use when Standard output is insufficient. |

### Video Model Parameters

| Parameter | Value | Notes |
|-----------|-------|-------|
| `--provider` | `wavespeed` | WaveSpeed API |
| `--duration` | `15` | Always 15s for UGC pipeline. Valid range: 3-15 (integer). |
| `--image` | Path to starting frame | I2V mode. Aspect ratio inherited from image. |

No `--aspect-ratio` needed (inherited from starting frame). No `--person-generation` needed (Kling handles automatically). No `--negative-prompt` supported by Kling.

### Deprecated Models

| Model | ID | Status | Notes |
| ------- | ----- | -------- | ------- |
| Veo 3.1 [DEPRECATED] | `veo-3.1-generate-preview` | Replaced by Kling v3.0 | Max 8s, required `--person-generation`, `--negative-prompt` |
| Veo 3.1 Fast [DEPRECATED] | `veo-3.1-fast-generate-preview` | Replaced by Kling v3.0 | Speed variant of Veo 3.1 |

## Update Instructions

To add/update/disable models:
1. Edit this file only — no changes to phase prompts required
2. Phase 6 and Phase 7 read this file and use the model ID from here
3. Mark deprecated models with `[DEPRECATED]` — do not delete entries
