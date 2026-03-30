# Phase 6: Image Generation (4 Variants — Async Semaphore)

> **CHANGED in v4.0**: Single creative direction, 4 image variants from the same imgPrompt. All 4 fire concurrently via `asyncio.Semaphore(4)`. No additional wall time vs generating 1 image. Hold all until complete, then surface at STOP 2.

**Goal**: Generate 4 diverse starting frame variants from the single imgPrompt. User picks the best one at STOP 2.

## Input

- `creative_direction.json` (from Phase 3-5 — contains `imgPrompt` field)
- `product_context.json` + `product_images/`

## Output

- `images/starting_frame_1.png` through `images/starting_frame_4.png`

**Model**: `gemini-3-pro-image-preview` (hardcoded — 2K resolution, up to 14 reference images)

## Process

**PATH CHECK**: Before writing the generation script, run `ls campaigns/` to confirm you are in the correct directory. If it fails, navigate back to the directory that contains `campaigns/`.

### Step 1: Load imgPrompt + Validate

Read `imgPrompt` from `creative_direction.json`:

```python
import json
with open(f"campaigns/{slug}/creative_direction.json") as f:
    creative = json.load(f)
img_prompt = creative["imgPrompt"]
```

Validate before generating:

- Prompt is 80-150 words
- Ends with required closing modifiers
- Contains no banned words (cinematic, professional, studio, hero, ultra-HD, 4K, attractive, beautiful, flawless, model, perfect skin, stunning, gorgeous)
- If any check fails: fix before calling the image API

### Step 3: Load Product Reference Images

**CRITICAL**: Product reference images MUST be included in every generation call. They are the only way the model knows what the actual product looks like.

Identify product reference images from `product_context.json`:

```bash
# List available product images
ls campaigns/{slug}/product_images/
```

```python
import json
with open(f"campaigns/{slug}/product_context.json") as f:
    product_context = json.load(f)

product_image_paths = []
if product_context.get("product_images"):
    for img in product_context["product_images"][:3]:
        img_path = f"campaigns/{slug}/{img['path']}"
        product_image_paths.append(img_path)

# Enforce: if product_context has images declared but none found, abort
if product_context.get("image_count", 0) > 0 and len(product_image_paths) == 0:
    raise RuntimeError("Product images declared but not found on disk. Re-download before generating.")
```

### Step 4: Generate 4 Variants

Use the `genieus-generate-image` CLI tool. It handles concurrent generation of all 4 variants automatically.

```bash
genieus-generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "{img_prompt}" \
  --output campaigns/{slug}/images/starting_frame.png \
  --aspect-ratio 9:16 \
  --references campaigns/{slug}/product_images/product_1.png \
  --references campaigns/{slug}/product_images/product_2.png \
  --references campaigns/{slug}/product_images/product_3.png \
  --variants 4
```

The tool generates `starting_frame_1.png` through `starting_frame_4.png` concurrently and prints a JSON result:

```json
{
  "status": "success",
  "output_files": ["campaigns/{slug}/images/starting_frame_1.png", "..."],
  "elapsed_seconds": 12.5,
  "metadata": {"variants": 4}
}
```

**Fallback (no product images):** If `product_context["image_count"] == 0`, omit the `--references` flags:

```bash
genieus-generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "{img_prompt}" \
  --output campaigns/{slug}/images/starting_frame.png \
  --aspect-ratio 9:16 \
  --variants 4
```

> **HOLD — DO NOT SURFACE UNTIL ALL 4 COMPLETE**
>
> Do not present any image until all 4 variants have completed. Then surface STOP 2.

If some variants fail, the tool still returns successful ones. If all fail, it returns an error — retry once, then present shot list text-only at STOP 2.

---

## Performance Notes

- Gemini Flash (3 product refs): ~6-12 seconds per image
- Gemini Pro (6 product refs): ~10-20 seconds per image
- With async semaphore (concurrency=4): all 4 variants fire concurrently — wall time = slowest single call (~6-20s total)
- No additional time cost vs generating 1 image

## Validation Checklist

- Product reference images loaded — `len(reference_images) > 0` (or `image_count == 0` confirmed)
- `reference_images` passed explicitly to every `generate_one()` call
- `images/starting_frame_1.png` through `starting_frame_4.png` exist (or marked as failed)
- All images are vertical 9:16 format
- All images feel UGC-native (not studio quality)
- Product is clearly visible — label readable, not obscured, not folded
- Product matches reference images with high fidelity
- At least 1 successful variant exists

**Next**: STOP 2 — Image Selection + Approval