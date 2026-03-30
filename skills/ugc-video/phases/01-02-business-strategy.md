# Phases 1+2: Business Analysis + Strategy Research (Merged)

> **CHANGED in v5.1**: Product truth mining added to Step 5 (runs before topic generation). Topics now include content angle + narrative arc. Mid-confidence fallback (50-79) added with 2 targeted questions. STOP 1 display updated to show angle + arc per topic.

**Goal**: Produce a rich product profile and 4 sharply-angled topics in one pass. Surface all 4 at STOP 1.

## Input

- Product URL (from `$ARGUMENTS[0]`)

## Output

- `product_context.json` saved to `campaigns/{slug}/`
- `product_images/` directory with up to 3 product images
- 4 topics held in memory (displayed at STOP 1, not saved to file)

## Process

> **PATH RULE** (applies to ALL phases): All file paths use `campaigns/{slug}/`. Before any file write (`mkdir`, `curl`, `Write`, or Python script), verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

### Step 1: Content Clusters + Angles (Inline — no file read)

> **Canonical sources:** Angles → `reference/content-clusters.md` | Arcs → `reference/narrative-arcs.md`. Tables below are inlined summaries — update canonical files first, then sync here.

**3 Content Clusters:**

| Cluster | What it feels like |
|---------|-------------|
| **1 — Creator Story** | Personal experience, discovery, reaction. Creator is the protagonist. |
| **2 — Social Currency** | Shareable, trending. Myth-busting, unpopular opinions, 'things nobody tells you'. |
| **3 — Product Truth** | Education, proof, credibility. Ingredient breakdowns, comparisons, proof clips. |

**7 Content Angles** (assign one to each topic):

| Angle | Premise | Best cluster |
|---|---|---|
| Contrarian | Goes against category consensus | Social Currency |
| Specific Use Case | Hyper-niche situation the viewer recognises as themselves | Product Truth / Creator Story |
| Reluctant Recommendation | Creator didn't want to like it — posts anyway | Creator Story |
| Comparison Flip | Cheap vs. expensive — cheap won | Social Currency / Product Truth |
| Accidental Discovery | Found it by chance — never went back | Creator Story |
| Mistake → Fix | Creator was doing something wrong — product revealed or fixed it | Social Currency / Product Truth |
| 3-Word Review | Opens with stark verdict, earns it with one piece of evidence | Product Truth |

**5 Narrative Arcs** (assign one to each topic):

| Arc | Emotional movement | Best angles |
|---|---|---|
| Unexpected Convert | Resistance → flip → reluctant conviction | Reluctant Recommendation, Contrarian |
| Accidental Discovery | Passive frustration → surprise encounter → relief | Accidental Discovery, Specific Use Case |
| Before/After Confession | Problem visible → product → resolution visible | Comparison Flip, Specific Use Case |
| The Thing Nobody Told Me | Information gap → revelation → viewer implication | Mistake → Fix, Contrarian |
| 3-Word Review | Flat verdict → single proof → minimal close | 3-Word Review, Comparison Flip |

---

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

---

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

---

### Step 4: Build and Save `product_context.json`

Build the 15-field product profile JSON.

**Confidence score tiers:**
- **> 80** — Rich page: product name, clear audience, differentiators, tone, and price all present. Proceed directly to Step 5.
- **50–79** — Partial: most fields found but 1-2 required fields missing or inferred. Run mid-confidence fallback (see below) before Step 5.
- **< 50** — Sparse: fewer than half the fields reliably extracted. Surface full profile at STOP 1 for user correction before topic generation.

**Key inference rules:**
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

#### Mid-Confidence Fallback (confidence_score 50–79)

When confidence is partial, ask 2 targeted questions before generating topics. The questions are determined by which fields are missing or weakly inferred — ask only about the gaps.

**Field priority for questions (ask about the highest-priority missing field first):**

| Priority | Missing field | Question to ask |
|---|---|---|
| 1 | `target_persona.pain_points` empty or vague | "Who's the main person buying this, and what problem are they trying to solve?" |
| 2 | `differentiators` empty or generic | "What makes this product different from others in the category?" |
| 3 | `target_persona.age_range` missing | "Who's the target age range for this product?" |
| 4 | `products_services[0].price_range` missing | "What's the approximate price of this product?" |
| 5 | `brand_tone` inferred only | "How would you describe the brand's tone — premium, casual, clinical, energetic?" |

Ask maximum 2 questions in a single AskUserQuestion call. Update `product_context.json` with answers. Then proceed to Step 5.

**Format:**
```
AskUserQuestion(
  question: "I need 2 quick details to generate the best topics for {product_name}.",
  fields: [
    { label: "{Question 1 from table above}" },
    { label: "{Question 2 from table above}" }
  ]
)
```

---

### Step 5: Product Truth Mining + Topic Generation

**Run product truth mining before generating topics.** The 3 questions below extract the product's sharpest raw material. Answers inform the hook lines in each topic — not generic category hooks, but product-truth-derived hooks.

#### Product Truth Mining (answer internally, do not surface to user)

**Q1: What is the most surprising or counterintuitive true thing about this product?**
A result, price point, ingredient, provenance detail, or comparison that defies expectations. If nothing is surprising, find the most *specific* true thing.

**Q2: What is the most viscerally recognisable pain point?**
Not a general category (*"skin problems"*) but a specific, slightly embarrassing or frustrating moment the target viewer has experienced and hasn't heard named out loud before. More specific = better hook material.

**Q3: What would make the target viewer feel like this video was made for them specifically?**
The hyper-specific situation, niche frustration, or rarely-articulated feeling that creates *"how did they know"* viewer identification.

#### Generate 4 Topics

Generate exactly 4 topics using the mining answers above. Each topic must be built from a specific product truth, not a generic category pattern.

**Topic assignment rules:**
- Topic 1: Cluster 1 (Creator Story) — assign the angle + arc with the strongest fit for Q2 (pain point)
- Topic 2: Cluster 2 (Social Currency) — assign the angle + arc with the strongest fit for Q1 (surprising thing)
- Topic 3: Cluster 3 (Product Truth) — assign the angle + arc with the strongest fit for Q3 (viewer identification)
- Topic 4: Wildcard — use whichever cluster/angle/arc combination produces the sharpest topic from the remaining answers. No two topics should use the same angle.

**For each topic define:**
- `title` — specific and ownable, not generic (*"Why I Switched"* = reject; *"I Bought This Because the Other One Was Sold Out"* = keep)
- `cluster` — 1, 2, or 3
- `angle` — one of the 7 angles (no repeats across 4 topics)
- `arc` — one of the 5 arcs (matched to angle using arc + angle compatibility table)
- `hookLine` — derived from product truth mining answers, under 15 words, no brand name, specific not generic
- `format` — one of the 6 video formats

**Hook line quality check (apply before finalising each topic):**
- Under 15 words ✓
- No brand name ✓
- Single tension — one idea, not compound ✓
- Specific enough that it could only be about this product in this category ✓
- Would a real person stop scrolling for this line? If no — rewrite ✓

No file write — topics held in memory and displayed at STOP 1.

---

## ★ STOP 1 — Topic Selection

> **First checkpoint.** Present top 4 topics + product summary. User picks 1.

### Always Display

```text
Product: {business_name} — {products_services[0].name}
Category: {industry_category} > {sub_category} | Confidence: {confidence_score}%
Persona: {age_range}, {gender} — {pain_points[0]}, {desires[0]}
Platform: TikTok {tiktok}/100 | Instagram {reels}/100 | YouTube Shorts {shorts}/100
```

**If confidence_score < 50**, also display condensed profile: business name, product, category, confidence score, top 2 pain points, top 2 desires. Add option: 'Correct this profile before proceeding.'

### Topic Selection — Present Top 4

Use AskUserQuestion. Display angle + arc for each topic so the user understands the creative direction they're choosing.

```text
question: "Pick 1 topic to develop into a full UGC video."
options:
  1. {Topic 1 title} — {cluster name}
     Angle: {angle} | Arc: {arc} | Hook: "{hookLine}" | Format: {format}

  2. {Topic 2 title} — {cluster name}
     Angle: {angle} | Arc: {arc} | Hook: "{hookLine}" | Format: {format}

  3. {Topic 3 title} — {cluster name}
     Angle: {angle} | Arc: {arc} | Hook: "{hookLine}" | Format: {format}

  4. {Topic 4 title} — {cluster name}
     Angle: {angle} | Arc: {arc} | Hook: "{hookLine}" | Format: {format}

  5. Give me a different direction
```

User selects exactly **1**. Pass the selected topic's angle, arc, and hookLine to Phase 3-5. Immediately run Phase 3-5. Do NOT ask for further confirmation.

---

## Validation Checklist

- [ ] `product_context.json` saved with valid JSON and required fields
- [ ] `confidence_score` calculated using three-tier rule (>80 / 50-79 / <50)
- [ ] If confidence 50-79: mid-confidence fallback run, 2 questions asked, answers incorporated
- [ ] If confidence < 50: full profile surfaced at STOP 1 with correction option
- [ ] Product truth mining run (3 questions answered internally)
- [ ] 4 topics generated — each with cluster, angle, arc, hookLine, format
- [ ] No two topics share the same angle
- [ ] All hook lines are product-truth-derived and pass the 5-point quality check
- [ ] User has selected 1 topic at STOP 1
- [ ] Selected topic's angle, arc, and hookLine passed to Phase 3-5

**Next**: Phase 3-5 — Creative Package (single LLM call)
