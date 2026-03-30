# Phase 6: Image Generation (4 Variants — Async Semaphore)

> **CHANGED in v5.2**: Variant diversity seeds applied per variant (from `creative_direction.json.variantSeeds`). Post-generation product visibility check added before STOP 2. Each variant now has a meaningfully distinct visual parameter while sharing the same creator, product, and environment.

**Goal**: Generate 4 diverse starting frame variants. User picks the best one at STOP 2.

## Input

- `creative_direction.json` — contains `imgPrompt` field and `variantSeeds` field
- `product_context.json` + `product_images/`

## Output

- `images/starting_frame_1.png` through `images/starting_frame_4.png`

**Model**: `gemini-3-pro-image-preview` (default — 2K resolution, up to 14 reference images)

---

## Process

**PATH CHECK**: Before writing the generation script, run `ls campaigns/` to confirm you are in the correct directory.

### Step 1: Load imgPrompt + variantSeeds

```python
import json
with open(f"campaigns/{slug}/creative_direction.json") as f:
    creative = json.load(f)

img_prompt = creative["imgPrompt"]
variant_seeds = creative.get("variantSeeds", {})
```

Validate imgPrompt before generating:
- Prompt is 80-150 words
- Ends with required closing modifiers
- Contains no banned words (cinematic, professional, studio, hero, ultra-HD, 4K, attractive, beautiful, flawless, model, perfect skin, stunning, gorgeous)
- If any check fails: fix before calling the image API

**Build 4 variant prompts** by applying the seed instruction to the base prompt:

```python
variant_prompts = {
    1: img_prompt,  # Base — no modification
    2: img_prompt + f" {variant_seeds.get('v2', '')}".strip(),
    3: img_prompt + f" {variant_seeds.get('v3', '')}".strip(),
    4: img_prompt + f" {variant_seeds.get('v4', '')}".strip(),
}
```

Each variant seed modifies a single visual parameter (pose, depth, angle) without changing the creator, product, or environment. If `variantSeeds` is missing or empty, generate all 4 variants from the base prompt — 4 identical prompts will produce 4 slightly different interpretations naturally.

### Step 2: Load Product Reference Images

**CRITICAL**: Product reference images MUST be included in every generation call.

```python
with open(f"campaigns/{slug}/product_context.json") as f:
    product_context = json.load(f)

product_image_paths = []
if product_context.get("product_images"):
    for img in product_context["product_images"][:3]:
        img_path = f"campaigns/{slug}/{img['path']}"
        product_image_paths.append(img_path)

if product_context.get("image_count", 0) > 0 and len(product_image_paths) == 0:
    raise RuntimeError("Product images declared but not found on disk. Re-download before generating.")
```

### Step 3: Generate 4 Variants

Generate all 4 variants concurrently. Each variant uses its own prompt from Step 1.

```bash
# Variant 1 — base prompt
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "{variant_prompts[1]}" \
  --output campaigns/{slug}/images/starting_frame_1.png \
  --aspect-ratio 9:16 \
  --references campaigns/{slug}/product_images/product_1.png \
  --references campaigns/{slug}/product_images/product_2.png \
  --references campaigns/{slug}/product_images/product_3.png &

# Variant 2 — mid-gesture seed
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "{variant_prompts[2]}" \
  --output campaigns/{slug}/images/starting_frame_2.png \
  --aspect-ratio 9:16 \
  --references campaigns/{slug}/product_images/product_1.png \
  --references campaigns/{slug}/product_images/product_2.png \
  --references campaigns/{slug}/product_images/product_3.png &

# Variant 3 — background depth seed
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "{variant_prompts[3]}" \
  --output campaigns/{slug}/images/starting_frame_3.png \
  --aspect-ratio 9:16 \
  --references campaigns/{slug}/product_images/product_1.png \
  --references campaigns/{slug}/product_images/product_2.png \
  --references campaigns/{slug}/product_images/product_3.png &

# Variant 4 — angle seed
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "{variant_prompts[4]}" \
  --output campaigns/{slug}/images/starting_frame_4.png \
  --aspect-ratio 9:16 \
  --references campaigns/{slug}/product_images/product_1.png \
  --references campaigns/{slug}/product_images/product_2.png \
  --references campaigns/{slug}/product_images/product_3.png &

wait
```

**Fallback (no product images):** Omit `--references` flags. Same variant prompts apply.

> **HOLD — DO NOT SURFACE UNTIL ALL 4 COMPLETE AND CHECKED**

### Step 4: Post-Generation Product Visibility Check

Before surfacing any variant at STOP 2, run a lightweight check on each successful image to confirm the product is visible and legible.

```python
# For each successful variant, ask the model to describe what it sees
for variant_num, path in successful_variants.items():
    check_prompt = (
        f"Look at this image. Is the product clearly visible, uncropped, and recognizable? "
        f"Is the label or logo legible? Is the creator's face fully visible? "
        f"Answer with: PASS (product visible, label readable, face visible) or "
        f"FAIL (reason: product obscured / label not readable / face cropped). "
        f"One line only."
    )
    result = describe_image(path, check_prompt)  # Use available vision tool
    if "FAIL" in result:
        failed_variants[variant_num] = result
        # Mark as failed — do not surface at STOP 2
```

If a variant fails the check, mark it as failed and note the reason. Surface only passing variants at STOP 2. If all 4 fail: retry once with the base prompt only (no variant seeds). If still failing, present shot list text-only at STOP 2.

> **HOLD — DO NOT SURFACE UNTIL ALL 4 COMPLETE**

All variants (and checks) must complete before surfacing STOP 2. Then proceed.

---

## Performance Notes

- Gemini Pro (3 product refs): ~10-20 seconds per image
- With async concurrency=4: all 4 variants fire simultaneously — wall time = slowest single call (~10-20s total)
- Variant seeds add no additional generation time

## Validation Checklist

- [ ] `variantSeeds` loaded from `creative_direction.json` — 4 distinct prompts built
- [ ] Product reference images loaded (or `image_count == 0` confirmed)
- [ ] 4 variants generated concurrently
- [ ] Post-generation product visibility check run on all successful variants
- [ ] Only PASS variants surfaced at STOP 2
- [ ] All images are vertical 9:16
- [ ] At least 1 successful, passing variant exists
- [ ] `images/starting_frame_1.png` through `starting_frame_4.png` exist or marked failed

**Next**: STOP 2 — Image Selection + Approval
