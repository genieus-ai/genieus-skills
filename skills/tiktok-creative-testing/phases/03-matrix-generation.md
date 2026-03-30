# Phase 3: Matrix Generation

**Goal**: Build 30 creative brief cards from the 5x3x2 matrix (5 hooks x 3 angles x 2 CTAs).

## Input

From Phase 2: 5 hooks, 3 angles, 2 CTAs.
Product context from Phase 1 or manual inputs.

## Output

- Summary matrix + 30 brief cards displayed inline
- `campaigns/{slug}/creative_matrix.md` saved to disk

## Process

> **PATH RULE** (applies to ALL phases): All file paths use `campaigns/{slug}/`. Before any file write (`mkdir`, `Write`, or Python script), verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

### Step 1: Reference Tables (Inline)

Use the following reference tables when generating brief cards. These define valid personas, formats, angle types, and CTA patterns.

#### Creator Personas

| Persona | ID | Voice | Best For |
|---------|-----|-------|----------|
| The Relatable Bestie | `relatable-bestie` | Warm, casual, "omg literally" | Lifestyle, beauty, everyday, affordable |
| The Raw Reviewer | `raw-reviewer` | Honest, direct, slightly skeptical | Products with claims, supplements, tech, skincare |
| The Energetic Enthusiast | `energetic-enthusiast` | Hyped, excitable, caps-energy | Fitness, food, experiences, visual wow factor |
| The Quiet Authority | `quiet-authority` | Measured, knowledgeable, no hype | Wellness, professional tools, parenting, finance |
| The Hot Mess | `hot-mess` | Self-deprecating, funny, chaotic | Parenting, cleaning, meal kits, life hacks |

#### Video Formats

| Format | ID | Best For |
|--------|-----|----------|
| Talking Head | `talking-head` | Reviews, opinions, recommendations |
| Get Ready With Me | `grwm` | Beauty, skincare, fitness prep, morning routines |
| POV / Storytime | `pov-story` | Discovery stories, transformation, emotional connection |
| Before/After Proof | `before-after` | Skincare, cleaning, fitness, anything with visible results |
| Unboxing / First Impressions | `unboxing` | New products, subscription boxes, premium packaging |
| Challenge / Test | `challenge` | Products with bold claims, durability, performance |

#### Angle Types

| Angle | ID | Core Argument | Best Paired With (Hook Types) | Best Paired With (Personas) |
|-------|-----|---------------|-------------------------------|----------------------------|
| Pain Agitation | `pain` | Your current situation is worse than you think | `relatability`, `direct` | Relatable Bestie, Hot Mess |
| Aspiration | `aspiration` | Here's what life looks like on the other side | `proof`, `curiosity` | Energetic Enthusiast, Quiet Authority |
| Social Proof | `social-proof` | Everyone else already knows about this | `curiosity`, `relatability` | Relatable Bestie, Energetic Enthusiast |
| Authority | `authority` | The experts agree — here's why | `controversy`, `direct` | Quiet Authority, Raw Reviewer |
| Contrast | `contrast` | What you're doing now vs. what actually works | `controversy`, `proof` | Raw Reviewer, Quiet Authority |

#### CTA Patterns

| Pattern | ID | Best Audience Awareness | Description |
|---------|-----|------------------------|-------------|
| The Soft Redirect | `soft-redirect` | Unaware, problem-aware | Casually point toward the product without naming it explicitly |
| The Casual Endorsement | `casual-endorsement` | Solution-aware | Quick, honest-feeling recommendation with a price anchor |
| The Urgency Whisper | `urgency-whisper` | Ready-to-act (bottom funnel) | Low-key scarcity referencing real demand signals |
| The "Don't Take My Word" | `social-proof-cta` | Skeptical, solution-aware | Deflect to external validation — reviews, other people's results |
| The Creator Commitment | `creator-commitment` | New or cold audiences | Signal ongoing personal use or follow-up plans |

**Important ID distinction**: The social proof _angle_ has ID `social-proof`. The social proof _CTA pattern_ has ID `social-proof-cta`. These are different dimensions — do not confuse them.

---

### Step 2: Build Summary Matrix

Build a 5x3 grid showing all 15 hook x angle combinations. Each cell labels the 2 CTA variants (A and B).

**Numbering convention**: Cards are numbered sequentially across columns, then down rows. Within each cell, variant A uses the first CTA selected in Phase 2 and variant B uses the second.

Display format:

```
## Creative Testing Matrix for {product_name}

**Target**: {age_range} {gender} | Pain: {pain_points[0]} | Desire: {desires[0]}
**Dimensions**: 5 hooks x 3 angles x 2 CTAs = 30 variations

| | {Angle 1 name} (`{angle_1_id}`) | {Angle 2 name} (`{angle_2_id}`) | {Angle 3 name} (`{angle_3_id}`) |
|---|---|---|---|
| **Hook 1** ({hook_type}) | #1A, #1B | #2A, #2B | #3A, #3B |
| **Hook 2** ({hook_type}) | #4A, #4B | #5A, #5B | #6A, #6B |
| **Hook 3** ({hook_type}) | #7A, #7B | #8A, #8B | #9A, #9B |
| **Hook 4** ({hook_type}) | #10A, #10B | #11A, #11B | #12A, #12B |
| **Hook 5** ({hook_type}) | #13A, #13B | #14A, #14B | #15A, #15B |
```

The `{hook_type}` in each row comes from the hook's `hook_type` field (e.g., `curiosity`, `relatability`, `direct`, `proof`, `controversy`).

---

### Step 3: Generate 30 Brief Cards

For each combination (5 hooks x 3 angles x 2 CTAs), generate a brief card.

**Per-card fields:**

| Field | Source | Reused or Unique |
|-------|--------|-----------------|
| `hook_line` | From the hook (Phase 2) | Reused across all 6 cards for that hook |
| `angle_approach` | Generated fresh per card | **UNIQUE per card** — the core creative value |
| `cta_line` | From the CTA (Phase 2) | Reused across all 15 cards for that CTA |
| `persona` | From the hook's assigned persona (Phase 2) | Reused across all 6 cards for that hook |
| `format` | From the hook's assigned format (Phase 2) | Reused across all 6 cards for that hook |

#### The `angle_approach` — What Makes Each Card Distinct

The `angle_approach` is a 1-2 sentence framing that bridges a SPECIFIC hook to a SPECIFIC angle. This is the unique creative content per card. It must:

1. **Bridge the specific hook to the specific angle** — not a generic angle framing that could apply to any hook. The approach should feel like a natural continuation of the hook line, reframed through the angle's persuasion strategy.
2. **Use the persona's voice** — match the tone and language patterns of the assigned persona (e.g., Relatable Bestie uses casual warmth; Raw Reviewer uses honest directness; Hot Mess uses self-deprecating humor).
3. **Be 1-2 sentences only** — this is a brief, not a script. It gives just enough direction for a scriptwriter to expand later.
4. **Mention the product or category specifically** — no generic phrasing that could apply to any product.
5. **No brand voice** — must sound like the persona, not the brand.

**Example — same hook, two different angles produce different approaches:**

> Hook: "I was today years old when I found out my moisturizer was doing nothing"
> Persona: Relatable Bestie
>
> - Pain angle approach: "Like, the dryness wasn't even the worst part — turns out my skin was literally getting worse every time I applied it. Nobody tells you that."
> - Contrast angle approach: "So I switched to this one and the difference after a week? I put them side by side and honestly it's embarrassing I waited this long."

---

### Step 4: Display Results

Display in two parts:

**Part A: Summary matrix** (from Step 2)

**Part B: Detailed brief cards** grouped by hook. Each hook group contains 6 cards (3 angles x 2 CTAs):

```
### Hook 1: "{hook_line}" ({hook_type} x {persona})

**#1A** — {Angle name} x CTA A ({cta_pattern})
Hook: "{hook_line}"
Angle: "{angle_approach}"
CTA: "{cta_line}"
Format: {format}

**#1B** — {Angle name} x CTA B ({cta_pattern})
Hook: "{hook_line}"
Angle: "{angle_approach}"
CTA: "{cta_line}"
Format: {format}

**#2A** — {Angle name} x CTA A ({cta_pattern})
Hook: "{hook_line}"
Angle: "{angle_approach}"
CTA: "{cta_line}"
Format: {format}

**#2B** — {Angle name} x CTA B ({cta_pattern})
Hook: "{hook_line}"
Angle: "{angle_approach}"
CTA: "{cta_line}"
Format: {format}

**#3A** — {Angle name} x CTA A ({cta_pattern})
Hook: "{hook_line}"
Angle: "{angle_approach}"
CTA: "{cta_line}"
Format: {format}

**#3B** — {Angle name} x CTA B ({cta_pattern})
Hook: "{hook_line}"
Angle: "{angle_approach}"
CTA: "{cta_line}"
Format: {format}

---

### Hook 2: "{hook_line}" ({hook_type} x {persona})

[... 6 cards ...]

---

[... Hooks 3-5 follow the same pattern ...]
```

Each hook group produces 6 cards. 5 hooks x 6 cards = 30 cards total.

After all 30 cards, display the conversion CTAs:

```
---

**Next steps**:
- Expand a variation into a full script: /tiktok-ad-script-generator {url}
- Turn a variation into a UGC video: /ugc-video {url}
```

---

### Step 5: Save to File

Save the complete output to `campaigns/{slug}/creative_matrix.md` with YAML frontmatter:

```yaml
---
product: {product_name}
url: {url or "manual input"}
generated_at: {ISO 8601 UTC}
variation_count: 30
hooks: 5
angles: 3
ctas: 2
industry_category: {industry_category}
sub_category: {sub_category}
target_age: {age_range}
target_gender: {gender}
---
```

Followed by the full display content (Part A summary matrix + Part B detailed brief cards + next steps).

---

## Validation Checklist

- [ ] Summary matrix displayed (5 rows x 3 columns)
- [ ] Exactly 30 brief cards (5 hooks x 3 angles x 2 CTAs)
- [ ] Cards grouped by hook (5 groups of 6 cards each)
- [ ] Each card has: hook_line, angle_approach, cta_line, persona, format
- [ ] angle_approach is unique per card (not reused)
- [ ] angle_approach bridges specific hook to specific angle
- [ ] angle_approach uses assigned persona's voice
- [ ] No brand voice in any content
- [ ] All reference tables inlined (personas, formats, angle types, CTA patterns)
- [ ] Dual conversion CTA present at bottom
- [ ] `creative_matrix.md` saved with YAML frontmatter

**Next**: Phase 4 (if applicable)
