# Phase 1: Product Extraction (Conditional)

> This phase runs ONLY when the user provides a URL. If the user provides manual inputs (product name, audience, pain point), skip directly to Phase 2.

**Goal**: Fetch the product URL and build a lightweight product context for creative testing matrix.

## Input

- Product URL (from `$ARGUMENTS[0]` or user message)

## Output

- `campaigns/{slug}/product_context.json`

## Process

> **PATH RULE** (applies to ALL phases): All file paths use `campaigns/{slug}/`. Before any file write (`mkdir`, `Write`, or Python script), verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

### Step 1: Fetch Product Page

```
WebFetch(
  url: $ARGUMENTS[0],
  prompt: "Extract: business/brand name, industry category, sub-category,
  product name, brand tone (adjectives or style signals),
  target audience (age range, gender, pain points, desires),
  and key differentiators or unique selling points."
)
```

Extract only the 9 core fields. Do NOT download images — `product_images` is always `[]` for this skill.

### Step 2: Build and Save `product_context.json`

Build the product profile from the fetched content. Apply inference rules where the page is sparse:

**Inference rules:**

- `target_persona.age_range`: If category signals a life stage, infer accordingly — 'Baby care' → parents 25-40; 'Activewear + gym' → 18-35; 'Anti-aging skincare' → 35-55.
- `brand_tone`: Infer from language patterns — Exclamation marks + casual language → `"energetic"`; Clinical terms, percentages, study references → `"authoritative"`; Contractions + friendly copy → `"friendly"`; Aspirational imagery + minimal text → `"premium"`.
- `confidence_score` rules:
  - **> 80** — Rich page: product name, clear audience, differentiators, and tone all present.
  - **50–80** — Partial: most fields found but some required inference or were missing.
  - **< 50** — Sparse: fewer than half the fields could be reliably extracted; significant guesswork required.

```json
{
  "business_name": "",
  "product_name": "",
  "industry_category": "",
  "sub_category": "",
  "target_persona": {
    "age_range": "",
    "gender": "",
    "pain_points": [],
    "desires": []
  },
  "brand_tone": [],
  "differentiators": [],
  "product_images": [],
  "url": "",
  "extracted_at": "",
  "confidence_score": 0
}
```

**Notes on schema:**

- `product_images` is always `[]` — present per core schema convention but no images are downloaded in this skill.
- `extracted_at` — ISO 8601 UTC timestamp of extraction (e.g. `"2026-03-23T10:00:00Z"`).
- `url` — the original input URL, copied verbatim.

Save to: `campaigns/{slug}/product_context.json`

### Step 3: Conditional STOP

**If `confidence_score >= 80`:** Proceed directly to Phase 2. No user interaction required.

**If `confidence_score < 80`:** Surface the extracted profile to the user via AskUserQuestion before continuing.

```text
AskUserQuestion(
  question: "I fetched your product page but the profile is incomplete (confidence: {confidence_score}%). Please review and confirm or correct before I generate your creative testing matrix.",
  context: |
    Product: {business_name} — {product_name}
    Category: {industry_category} > {sub_category}
    Persona: {age_range}, {gender}
    Pain points: {pain_points[0]}, {pain_points[1]}
    Desires: {desires[0]}, {desires[1]}
    Tone: {brand_tone}
    Differentiators: {differentiators}
  options:
    1. "Looks good — proceed with hooks"
    2. "Let me correct the profile first"
)
```

If the user selects option 2, accept their corrections, update `product_context.json` with the corrected values, then proceed to Phase 2.

---

## Validation Checklist

- [ ] `product_context.json` saved with valid JSON
- [ ] All 9 core fields + `confidence_score` + `url` + `extracted_at` populated (`product_images = []`)
- [ ] `confidence_score` calculated using the three-tier rule (>80 / 50-80 / <50)
- [ ] If `confidence_score < 80`: user has confirmed or corrected the profile before Phase 2 runs

**Next**: Phase 2 — Dimension Selection
