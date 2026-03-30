# Gemini 3 Pro Image Preview (Nano Banana Pro)

**Model ID:** `gemini-3-pro-image-preview`

Professional-grade image generation. Best for complex instructions, text-in-image accuracy, and high-resolution assets.

## Key Features

- Up to 4K resolution via `--image-size` flag
- Up to 14 reference images (5 high-fidelity)
- Built-in Thinking mode (automatic reasoning for complex prompts)
- Google Search grounding for real-time information
- Advanced text rendering in images
- SynthID watermark on all generated images

## CLI Example

```bash
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "A creator holds the product naturally toward camera, casual indoor lighting, 9:16 vertical" \
  --output creator_shot.png \
  --aspect-ratio 9:16 \
  --references product_1.png --references product_2.png \
  --image-size 2K
```

## Resolution Table

Use `--image-size` to select resolution. Use uppercase `K` (e.g., `"2K"` not `"2k"`).

| Aspect Ratio | 1K | 2K | 4K |
|---|---|---|---|
| 1:1 | 1024x1024 | 2048x2048 | 4096x4096 |
| 2:3 | 848x1264 | 1696x2528 | 3392x5056 |
| 3:2 | 1264x848 | 2528x1696 | 5056x3392 |
| 3:4 | 896x1200 | 1792x2400 | 3584x4800 |
| 4:3 | 1200x896 | 2400x1792 | 4800x3584 |
| 4:5 | 928x1152 | 1856x2304 | 3712x4608 |
| 5:4 | 1152x928 | 2304x1856 | 4608x3712 |
| 9:16 | 768x1376 | 1536x2752 | 3072x5504 |
| 16:9 | 1376x768 | 2752x1536 | 5504x3072 |
| 21:9 | 1584x672 | 3168x1344 | 6336x2688 |

**Token cost:** 1K/2K = 1,120 tokens per image. 4K = 2,000 tokens per image.

## Best For

- Professional asset production
- Complex, multi-step instructions
- Accurate text rendering in images
- High-resolution output (2K/4K)
- Product photography with many reference images
- Character consistency across angles
- Sequential art / comic panels
