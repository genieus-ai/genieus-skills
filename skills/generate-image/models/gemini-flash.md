# Gemini 2.5 Flash Image (Nano Banana)

**Model ID:** `gemini-2.5-flash-image`

Speed-optimized image generation model. Best for high-volume tasks, rapid iteration, and prototyping.

## Key Features

- 1024px output resolution (all aspect ratios)
- Up to 3 input/reference images
- Fast generation (~6-12 seconds)
- Text + image or image-only output modes

## CLI Example

```bash
generate-image \
  --provider google \
  --model gemini-2.5-flash-image \
  --prompt "A kawaii-style sticker of a happy red panda wearing a bamboo hat" \
  --output sticker.png \
  --aspect-ratio 1:1
```

## Resolution Table

All aspect ratios output at 1,290 tokens.

| Aspect Ratio | Resolution |
|---|---|
| 1:1 | 1024x1024 |
| 2:3 | 832x1248 |
| 3:2 | 1248x832 |
| 3:4 | 864x1184 |
| 4:3 | 1184x864 |
| 4:5 | 896x1152 |
| 5:4 | 1152x896 |
| 9:16 | 768x1344 |
| 16:9 | 1344x768 |
| 21:9 | 1536x672 |

## Best For

- Rapid iteration and prototyping
- High-volume generation (multiple variants)
- Stickers, stylized illustrations
- Quick product mockups
- Image editing (add/remove elements, style transfer)

## Not Supported

- `--image-size` flag (always 1024px)
- Google Search grounding
- Thinking mode
- More than 3 reference images
