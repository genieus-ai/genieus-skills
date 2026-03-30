# Phase 2: Hook Generation

**Goal**: Generate 20 viral TikTok hooks organized by hook type (5 types x 4 awareness levels), each with persona and format metadata.

## Input

From Phase 1 (URL mode) or direct user input (manual mode):

- `product_name` — the product being advertised
- `industry_category` — top-level category (e.g. "Beauty", "Fitness", "Baby")
- `sub_category` — specific niche (e.g. "Skincare", "Protein Powder", "Sleep Training")
- `target_persona` — `{ age_range, gender, pain_points[], desires[] }`
- `brand_tone` — list of tone adjectives (e.g. `["friendly", "clinical"]`)
- `differentiators` — unique selling points that separate this product from competitors

When running in URL mode, read these from `campaigns/{slug}/product_context.json`.
When running in manual mode, the user provides them directly in the conversation.

## Output

- 20 hooks displayed inline in the conversation
- `campaigns/{slug}/hooks.md` saved to disk

## Process

> **PATH RULE** (applies to ALL phases): All file paths use `campaigns/{slug}/`. Before any file write (`mkdir`, `Write`, or Python script), verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

### Step 1: Reference Tables (Inline)

Do NOT read reference files at runtime. All tables needed for generation are inlined below.

#### Awareness x Hook Type Matrix

| Awareness Level | Definition | Strongest Hook Types | Weakest Hook Types |
|----------------|------------|---------------------|--------------------|
| **Unaware** | Doesn't know the problem or category exists | Curiosity Gap, Relatability | Direct Address, Proof |
| **Problem-Aware** | Knows the pain point, hasn't found a solution | Relatability, Curiosity Gap, Controversy | Direct Address |
| **Solution-Aware** | Knows the category, comparing options | Proof / Result, Controversy, Direct Address | Curiosity Gap |
| **Ready to Act** | Has decided to buy, needs a nudge | Direct Address, Proof / Result | Curiosity Gap, Controversy |

**How to read this matrix:**
- Unaware audiences need the hook to create the problem in their mind — curiosity and relatability do this without leading with a product.
- Problem-aware audiences are already leaning in — relatability validates them, controversy challenges their current approach.
- Solution-aware audiences want evidence — proof hooks answer their primary objection, controversy disrupts brand loyalty.
- Ready-to-act audiences respond to urgency and authority — direct address removes hesitation, proof confirms the decision.

#### Hook Types

| Hook Type | ID | Pattern | Best Personas |
|-----------|----|---------|---------------|
| Curiosity Gap | `curiosity` | "I can't believe [surprising thing]..." | Raw Reviewer, Quiet Authority |
| Relatability Hook | `relatability` | "If you [shared experience], you need to hear this" | Relatable Bestie, Hot Mess |
| Controversy / Hot Take | `controversy` | "Unpopular opinion: [bold statement]" | Raw Reviewer, Energetic Enthusiast |
| Proof / Result | `proof` | "[Show the result first] — here's how" | Energetic Enthusiast, Before/After format |
| Direct Address | `direct` | "You need to stop [doing X] and try this instead" | Quiet Authority, Raw Reviewer |

#### Creator Personas

| Persona | ID | Voice | Best For |
|---------|-----|-------|----------|
| The Relatable Bestie | `relatable-bestie` | Warm, casual, "omg literally" | Lifestyle, beauty, everyday, affordable |
| The Raw Reviewer | `raw-reviewer` | Honest, direct, slightly skeptical | Products with claims, supplements, tech, skincare |
| The Energetic Enthusiast | `energetic-enthusiast` | Hyped, excitable, caps-energy | Fitness, food, experiences, visual wow factor |
| The Quiet Authority | `quiet-authority` | Measured, knowledgeable, no hype | Wellness, professional tools, parenting, finance |
| The Hot Mess | `hot-mess` | Self-deprecating, funny, chaotic | Parenting, cleaning, meal kits, life hacks |

**Persona Selection Guide:**

| Product Category | Recommended Persona |
|------------------|-------------------|
| Beauty/Skincare (affordable) | Relatable Bestie |
| Skincare (clinical/premium) | Raw Reviewer |
| Fitness/Active | Energetic Enthusiast |
| Baby/Parenting | Hot Mess |
| Tech/Gadgets | Raw Reviewer |
| Wellness/Health | Quiet Authority |
| Food/Cooking | Hot Mess or Energetic Enthusiast |
| Fashion/Lifestyle | Relatable Bestie |
| Professional Tools | Quiet Authority |

#### Video Formats

| Format | ID | Best For |
|--------|-----|----------|
| Talking Head | `talking-head` | Reviews, opinions, recommendations |
| Get Ready With Me | `grwm` | Beauty, skincare, fitness prep, morning routines |
| POV / Storytime | `pov-story` | Discovery stories, transformation, emotional connection |
| Before/After Proof | `before-after` | Skincare, cleaning, fitness, anything with visible results |
| Unboxing / First Impressions | `unboxing` | New products, subscription boxes, premium packaging |
| Challenge / Test | `challenge` | Products with bold claims, durability, performance |

**Format Selection Guide:**

| Goal | Recommended Format |
|------|-------------------|
| Build trust quickly | Talking Head |
| Show in daily life | GRWM |
| Emotional connection | POV / Storytime |
| Prove results | Before/After Proof |
| Generate excitement | Unboxing |
| Validate claims | Challenge / Test |

---

### Step 2: Generate 20 Hooks

Generate **5 groups of 4 hooks** — one group per hook type. Within each group, the 4 hooks MUST target different awareness levels:

1. **Unaware** — viewer doesn't know the problem or category exists
2. **Problem-Aware** — viewer knows the pain point, hasn't found a solution
3. **Solution-Aware** — viewer knows the category, is comparing options
4. **Ready to Act** — viewer has decided to buy, needs a final nudge

This produces a complete 5x4 matrix: 5 hook types x 4 awareness levels = 20 hooks.

**Per-hook output fields:**

- `hook_line` — the actual TikTok opening line (1-2 sentences max)
- `hook_type` — one of: `curiosity`, `relatability`, `controversy`, `proof`, `direct`
- `awareness_level` — one of: `unaware`, `problem-aware`, `solution-aware`, `ready-to-act`
- `persona` — one of: The Relatable Bestie, The Raw Reviewer, The Energetic Enthusiast, The Quiet Authority, The Hot Mess
- `format` — one of: Talking Head, Get Ready With Me, POV / Storytime, Before/After Proof, Unboxing / First Impressions, Challenge / Test

**Content cluster variety:** Across the 20 hooks, ensure representation from all 3 content clusters. Do not let all hooks fall into a single cluster.

| Cluster | Description | Hook Angles |
|---------|-------------|-------------|
| **Creator Story** | Personal experience, discovery, reaction | "I tried this and...", "My [person] told me about...", "I wasn't going to post this but..." |
| **Social Currency** | Shareable, trending, myth-busting | "Nobody talks about...", "Unpopular opinion...", "The [category] girlies are lying..." |
| **Product Truth** | Education, proof, credibility | "30 days with this...", "I tested every...", "The science behind..." |

Aim for roughly 7-7-6 distribution across clusters, but prioritize natural fit over forced balance.

**Persona and format assignment rules:**

1. Use the Persona Selection Guide to pick the primary persona for the product category. Assign this persona to ~8-10 of the 20 hooks.
2. Assign 2-3 secondary personas to the remaining hooks for variety. Choose personas whose voice naturally fits the hook type (see the "Best Personas" column in the Hook Types table).
3. Match format to hook type and awareness level:
   - Curiosity + Unaware → POV / Storytime or Talking Head
   - Relatability + Problem-Aware → GRWM or Talking Head
   - Controversy → Talking Head or Challenge / Test
   - Proof + Solution-Aware → Before/After Proof or Challenge / Test
   - Direct + Ready-to-Act → Talking Head
4. Use at least 4 different formats across the 20 hooks. Never assign the same format to all hooks within a type.

---

### Step 3: Quality Rules

These 6 rules are non-negotiable. Every hook must pass all 6 before inclusion. If a hook fails any rule, rewrite it.

#### Rule 1: Product-specific, never generic

Every hook must reference the specific product, category, or pain point. Generic hooks that could apply to any product are rejected.

- REJECT: "This changed my life"
- REJECT: "You need to try this product"
- REJECT: "I found the best thing ever"
- ACCEPT: "This changed my 4am pumping routine"
- ACCEPT: "I found the sunscreen that doesn't leave a white cast on dark skin"
- ACCEPT: "The protein powder that doesn't taste like chalk mixed with regret"

**Test:** Could this hook be copy-pasted into an ad for a completely different product? If yes, it's too generic. Rewrite.

#### Rule 2: Platform-native language

Write how TikTok creators actually talk. Not how brands write. Not how copywriters write. How a 24-year-old talks to their phone camera at 11pm.

- REJECT: "Discover the revolutionary skincare solution that transforms your routine"
- REJECT: "Are you tired of products that don't deliver results?"
- ACCEPT: "okay so I literally was not going to post this but my skin is doing something"
- ACCEPT: "not me spending $200 on skincare just to find out the answer was a $12 bottle from Target"
- ACCEPT: "POV: you finally find a protein powder that doesn't make you wanna gag"

**Markers of platform-native language:** Filler words ("okay so", "literally", "honestly"), trailing thoughts ("and I'm still processing"), POV format, "not me [doing X]" format, lowercase energy, run-on sentences, rhetorical questions to camera.

#### Rule 3: No brand voice

The hook should sound like it comes from a creator, not from the brand's marketing team. Ban these patterns entirely:

- BAN: Superlatives without proof — "the best", "the most amazing", "incredible"
- BAN: Calls to action — "link in bio", "use code", "shop now", "click below"
- BAN: Feature lists — "with vitamin C, hyaluronic acid, and niacinamide"
- BAN: Marketing jargon — "revolutionary", "game-changing", "innovative formula"
- BAN: Trademark signals — registering the product name with TM, using "official" language

**Test:** Would a brand's social media manager post this? If yes, it's brand voice. Rewrite it as something a creator would say to their friend.

#### Rule 4: Scroll-stop in 2 seconds

The hook must create one of three responses in the viewer within the first 2 seconds:

1. **Information gap** — "Wait, what? I need to know more." (curiosity)
2. **Emotional trigger** — "That's literally me." (relatability) or "No way, that's wrong." (controversy)
3. **Pattern interrupt** — Something visually or verbally unexpected that breaks the scroll rhythm.

- REJECT: "Here's my honest review of this product" (no gap, no emotion, no interrupt)
- REJECT: "I want to talk about something" (too vague, no hook)
- ACCEPT: "I wasn't going to post this but my dermatologist said I had to stop using my entire routine" (information gap + emotional stakes)
- ACCEPT: "POV: you've spent more on skincare this year than your car payment" (pattern interrupt + relatability)

**Test:** Read the hook out loud. Does it make you want to know what comes next? If you feel nothing, the hook is flat. Rewrite.

#### Rule 5: Vary the energy

The 20 hooks must NOT all sound the same. Each hook type has a distinct emotional register:

- **Curiosity** — quiet intrigue, "lean in" energy, unfinished thought
- **Relatability** — warm, knowing, "I see you" energy
- **Controversy** — confident, slightly combative, "fight me" energy
- **Proof** — calm authority, "let me show you" energy
- **Direct** — urgent, commanding, "listen to me" energy

If all 20 hooks read like the same person in the same mood, the set lacks range. Specifically: curiosity hooks should NOT sound assertive (that's direct address), and proof hooks should NOT sound combative (that's controversy).

#### Rule 6: No duplicates

Each hook must take a distinct angle. Two hooks are duplicates if:

- They make the same claim with different wording ("This serum changed my skin" vs "My skin has never looked like this since I found this serum")
- They target the same pain point with the same emotional approach
- They could be used interchangeably in the same ad without the viewer noticing a difference

**Test:** Place any two hooks side by side. If swapping them wouldn't change the ad's impact, one is redundant. Replace it with a hook that attacks from a different angle, targets a different pain point, or uses a different content cluster.

---

### Step 4: Display Results

Display the hooks inline in the conversation using this exact format:

```
## 🎯 20 TikTok Hooks for {product_name}

**Target**: {age_range} {gender} · Pain: {pain_points[0]} · Desire: {desires[0]}

---

### Curiosity Gap

1. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

2. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

3. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

4. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

---

### Relatability Hook

5. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

6. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

7. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

8. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

---

### Controversy / Hot Take

9. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

10. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

11. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

12. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

---

### Proof / Result

13. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

14. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

15. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

16. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

---

### Direct Address

17. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

18. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

19. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

20. **"{hook_line}"**
    Awareness: {awareness_level} · Persona: {persona} · Format: {format}

---

💡 **Next step**: Turn these hooks into full UGC ad scripts → use `/ugc-video {url}`
```

**Display rules:**
- Number hooks 1-20 sequentially across all groups.
- Within each group of 4, order by awareness level: unaware → problem-aware → solution-aware → ready-to-act.
- The conversion CTA at the bottom (`/ugc-video`) MUST always be present. If the input was a URL, include it. If manual mode, omit the URL argument.

---

### Step 5: Save to File

Save the hooks to `campaigns/{slug}/hooks.md` with a YAML metadata header.

Before writing, verify the directory exists:
```
ls campaigns/{slug}/
```
If it does not exist, create it:
```
mkdir -p campaigns/{slug}/
```

**File format:**

```markdown
---
product: {product_name}
url: {url or "manual input"}
generated_at: {ISO 8601 UTC timestamp}
hook_count: 20
industry_category: {industry_category}
sub_category: {sub_category}
target_age: {age_range}
target_gender: {gender}
---

## 🎯 20 TikTok Hooks for {product_name}

**Target**: {age_range} {gender} · Pain: {pain_points[0]} · Desire: {desires[0]}

---

### Curiosity Gap

1. **"{hook_line}"**
   Awareness: {awareness_level} · Persona: {persona} · Format: {format}

[... same content as displayed inline ...]

---

💡 **Next step**: Turn these hooks into full UGC ad scripts → use `/ugc-video {url}`
```

The saved file content should be identical to the inline display, with the YAML frontmatter prepended.

---

## Validation Checklist

- [ ] Exactly 20 hooks generated (no more, no fewer)
- [ ] 5 groups of 4 hooks, one group per hook type (`curiosity`, `relatability`, `controversy`, `proof`, `direct`)
- [ ] 4 hooks within each group target 4 different awareness levels (`unaware`, `problem-aware`, `solution-aware`, `ready-to-act`)
- [ ] Every hook has all 5 metadata fields: `hook_line`, `hook_type`, `awareness_level`, `persona`, `format`
- [ ] Persona names match exactly: The Relatable Bestie, The Raw Reviewer, The Energetic Enthusiast, The Quiet Authority, The Hot Mess
- [ ] Format names match exactly: Talking Head, Get Ready With Me, POV / Storytime, Before/After Proof, Unboxing / First Impressions, Challenge / Test
- [ ] All 3 content clusters represented across the 20 hooks (Creator Story, Social Currency, Product Truth)
- [ ] At least 4 different formats used across the 20 hooks
- [ ] At least 3 different personas used across the 20 hooks
- [ ] All 6 quality rules applied — no generic hooks, no brand voice, no duplicates
- [ ] Display format matches the template in Step 4 (numbered 1-20, grouped by type)
- [ ] Conversion CTA present at the bottom: `/ugc-video {url}`
- [ ] `campaigns/{slug}/hooks.md` saved with YAML frontmatter (product, url, generated_at, hook_count, industry_category, sub_category, target_age, target_gender)
- [ ] Reference tables are fully inlined in Step 1 — no file reads at runtime

**Next**: Phase 3 — Refinement (optional)
