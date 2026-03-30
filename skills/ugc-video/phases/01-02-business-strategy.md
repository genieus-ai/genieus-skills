# Phases 1+2: Business Analysis + Strategy Research (Merged)

> **CHANGED in v4.0**: Phases 1 and 2 run as a single merged operation. Shortlist expanded to top 4 topics. User picks 1 (not 2). No parallel tracks — single direction flows into merged Phase 3-5.

**Goal**: Produce a rich product profile and 4 topics in one pass. Surface all 4 at STOP 1.

## Input

- Product URL (from `$ARGUMENTS[0]`)

## Output

- `product_context.json` saved to `campaigns/{slug}/`
- `product_images/` directory with up to 3 product images
- 4 topics held in memory (displayed at STOP 1, not saved to file)

## Process

> **PATH RULE** (applies to ALL phases): All file paths use `campaigns/{slug}/`. Before any file write (`mkdir`, `curl`, `Write`, or Python script), verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

### Step 1: Content Clusters (Inline — no file read)

| Cluster | Description |
|---------|-------------|
| **1 — Creator Story** | Personal experience, discovery, reaction. Creator is the protagonist. |
| **2 — Social Currency** | Shareable, trending. Myth-busting, unpopular opinions, 'things nobody tells you'. |
| **3 — Product Truth** | Education, proof, credibility. Ingredient breakdowns, comparisons, proof clips. |

### Step 2: Fetch Product Page

```
WebFetch(
  url: $ARGUMENTS[0],
  prompt: "Extract: business/brand name, type, industry, sub-category,
  product name, price range, purchase frequency, emotional value level,
  brand tone, target audience (age, gender, pain points, desires),
  differentiators, platform fit signals, ALL product image URLs."
)
```

### Step 3: Download and Filter Product Images

Extract image URLs. Download up to 3. Keep: product packaging, hero shots, product in-use. Remove: logos, lifestyle banners without product, duplicates. If image_count == 0, proceed without images.

```bash
mkdir -p campaigns/{slug}/product_images

# Download up to 3 images in parallel
curl -o campaigns/{slug}/product_images/product_1.jpg "{url_1}" &
curl -o campaigns/{slug}/product_images/product_2.jpg "{url_2}" &
curl -o campaigns/{slug}/product_images/product_3.jpg "{url_3}" &
wait

# Verify files are non-empty (≥1KB) — no visual review needed
ls -la campaigns/{slug}/product_images/
```

Delete any file under 1KB. Do NOT use the Read tool to view images — file size check is sufficient.

### Step 4: Build and Save `product_context.json`

Build the 15-field product profile JSON. Confidence score: >80 = rich page, <50 = sparse. Key inference rules:

- `target_persona.age_range`: 'Baby care' → parents 25-40. 'Activewear + gym' → 18-35
- `brand_tone`: Exclamation marks → 'energetic'. Clinical terms → 'authoritative'. Contractions → 'friendly'

```json
{
  "business_name": "",
  "business_type": "",
  "industry_category": "",
  "sub_category": "",
  "products_services": [{ "name": "", "price_range": "", "purchase_frequency": "", "emotional_value_level": "" }],
  "brand_tone": [],
  "target_persona": { "age_range": "", "gender": "", "pain_points": [], "desires": [] },
  "differentiators": [],
  "platform_fit": { "tiktok": 0, "reels": 0, "shorts": 0 },
  "confidence_score": 0,
  "product_images": [{ "path": "", "url": "" }],
  "image_count": 0,
  "url": "",
  "extracted_at": ""
}
```

Save to: `campaigns/{slug}/product_context.json`

### Step 5: Generate 4 Topics

**Generate exactly 4 topics** — one strong candidate from each cluster, plus one wildcard from any cluster.

**3 Content Clusters:**

- **Cluster 1 — Creator Story**: Personal experience, discovery, reaction. Creator is the protagonist.
- **Cluster 2 — Social Currency**: Shareable, trending. Myth-busting, unpopular opinions, 'things nobody tells you'.
- **Cluster 3 — Product Truth**: Education, proof, credibility. Ingredient breakdowns, comparisons, proof clips.

Pick the single best topic from each cluster (3 topics), then add 1 wildcard from whichever cluster has the strongest second option (4 total).

For each topic define: title, cluster, hook, format. No file write — topics are held in memory and displayed directly at STOP 1.

---

## ★ STOP 1 — Topic Selection

> **First checkpoint.** Present top 4 topics + product summary. User picks 1. If confidence_score < 50, also show full profile for correction.

### Always Display

```text
Product: {business_name} — {products_services[0].name}
Category: {industry_category} > {sub_category} | Confidence: {confidence_score}%
Persona: {age_range}, {gender} — {pain_points[0]}, {desires[0]}
Platform: TikTok {tiktok}/100 | Instagram {reels}/100 | YouTube Shorts {shorts}/100
```

**If confidence_score < 50**, also display condensed profile: business name, product, category, confidence score, top 2 pain points, top 2 desires. Add option: 'Correct this profile before proceeding.'

### Topic Selection — Present Top 4

Use AskUserQuestion:

```text
question: "Pick 1 topic to develop into a full UGC video."
options:
  1. {Topic 1 title} — {cluster}
     Hook: "{hook}" | Format: {format}
  2. {Topic 2 title} — {cluster}
     Hook: "{hook}" | Format: {format}
  3. {Topic 3 title} — {cluster}
     Hook: "{hook}" | Format: {format}
  4. {Topic 4 title} — {cluster}
     Hook: "{hook}" | Format: {format}
  5. Give me a different direction
```

User selects exactly **1**. Immediately run Phase 3-5 with the selected topic. Do NOT ask for further confirmation.

---

## Validation Checklist

- [ ] `product_context.json` with valid JSON and required fields
- [ ] `confidence_score` calculated
- [ ] 4 topics generated (1 per cluster + 1 wildcard)
- [ ] User has selected 1 topic at STOP 1

**Next**: Phase 3-5 — Creative Package (single LLM call)
