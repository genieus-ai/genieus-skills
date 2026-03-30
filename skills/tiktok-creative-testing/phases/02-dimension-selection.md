# Phase 2: Dimension Selection

**Goal**: Select or generate the 3 dimensions of the creative matrix: 5 hooks, 3 angles, 2 CTAs.

## Input

Product context from Phase 1 or manual inputs.
Optionally: existing `campaigns/{slug}/hooks.md` (warm start).

## Output

3 dimensions held in memory, ready for Phase 3:
- **5 hooks** — each with: `hook_line`, `hook_type`, `awareness_level`, `persona`, `format`
- **3 angles** — each with: `angle_name`, `angle_id`, `approach_sentence`
- **2 CTAs** — each with: `cta_pattern`, `cta_id`, `cta_line`

---

## Process

### Step 1: Detect Warm Start

Check if `campaigns/{slug}/hooks.md` exists.

- If **YES** → warm start for hooks → go to **Step 2a**
- If **NO** → cold start for hooks → go to **Step 2b**

Then always run **Step 3** (angles) and **Step 4** (CTAs).

---

### Step 2a: Warm Start — Pick 5 Hooks

**Read** `campaigns/{slug}/hooks.md` and load all available hooks.

**Present hooks to the user via AskUserQuestion:**

```
Here are the hooks from your previous campaign for [{product_name}].
Please pick 5 to use in this matrix. For best coverage, select one hook per type:
  - curiosity (Curiosity Gap)
  - relatability (Relatability Hook)
  - controversy (Controversy / Hot Take)
  - proof (Proof / Result)
  - direct (Direct Address)

[List all available hooks with their type and awareness level]

Which 5 would you like to use? You can name them by number or hook line.
(Or type "auto" and I'll select 1 per type for maximum diversity.)
```

**If user selects manually:** use the 5 hooks they named.

**If user types "auto":** select 1 hook per type (`curiosity`, `relatability`, `controversy`, `proof`, `direct`), choosing the hook with the awareness level that best matches the product's primary audience.

**Record each selected hook with:**
- `hook_line` — the exact opening line
- `hook_type` — one of the 5 IDs
- `awareness_level` — `unaware` / `problem-aware` / `solution-aware` / `ready-to-act`
- `persona` — persona ID from the hook metadata
- `format` — format ID from the hook metadata

★ **STOP — Hook Selection (warm start only)**
Wait for user input before proceeding to Step 3.

---

### Step 2b: Cold Start — Generate 5 Hooks

Generate exactly **5 hooks, one per hook type**, using the product context from Phase 1.

Each hook targets a **different awareness level** — use the Awareness × Hook Type Matrix below to assign the best awareness level to each type.

Apply all 6 quality rules before finalising:

1. **Product-specific** — the hook must only make sense for this specific product; no interchangeable generic lines.
2. **Platform-native** — sounds like a real TikTok creator speaking to camera, not ad copy.
3. **No brand voice** — no promotional language, taglines, or anything that sounds written by marketing.
4. **Scroll-stop first 3 words** — the opening must create immediate pull before the viewer decides to skip.
5. **Vary energy** — mix high-energy (controversy, proof) and low-energy (relatability, direct) hooks across the 5.
6. **No duplicates** — no two hooks should make the same opening move or address the same moment.

For each hook, also assign:
- `persona` — best-fit persona ID from the Persona Selection Guide below
- `format` — best-fit format ID from the Format Selection Guide below

Record all 5 hooks. No STOP — proceed directly to Step 3.

---

#### Reference: Hook Types

| Hook Type | ID | Pattern | Best Awareness Level | Best Personas |
|-----------|-----|---------|---------------------|--------------|
| Curiosity Gap | `curiosity` | "I can't believe [surprising thing]..." | Unaware, Problem-Aware | Raw Reviewer, Quiet Authority |
| Relatability Hook | `relatability` | "If you [shared experience], you need to hear this" | Problem-Aware | Relatable Bestie, Hot Mess |
| Controversy / Hot Take | `controversy` | "Unpopular opinion: [bold statement]" | Solution-Aware, Problem-Aware | Raw Reviewer, Energetic Enthusiast |
| Proof / Result | `proof` | "[Show the result first] — here's how" | Solution-Aware, Ready-to-Act | Energetic Enthusiast |
| Direct Address | `direct` | "You need to stop [doing X] and try this instead" | Ready-to-Act, Solution-Aware | Quiet Authority, Raw Reviewer |

#### Reference: Awareness × Hook Type Matrix

| Awareness Level | Definition | Strongest Hook Types | Weakest Hook Types |
|----------------|------------|---------------------|--------------------|
| **Unaware** | Doesn't know the problem or category exists | Curiosity Gap, Relatability | Direct Address, Proof |
| **Problem-Aware** | Knows the pain point, hasn't found a solution | Relatability, Curiosity Gap, Controversy | Direct Address |
| **Solution-Aware** | Knows the category, comparing options | Proof / Result, Controversy, Direct Address | Curiosity Gap |
| **Ready to Act** | Has decided to buy, needs a nudge | Direct Address, Proof / Result | Curiosity Gap, Controversy |

#### Reference: Creator Personas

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

#### Reference: Video Formats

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

### Step 3: Select 3 Angles

Auto-select 3 angles using the algorithm below. No user input required.

**Algorithm:**

1. **Pick the 2 strongest angles** using the Angle Selection Guide, matched to the product's primary characteristics (category, pain_points, desires, differentiators).
2. **Pick 1 angle for variety** — choose the angle most different in emotional register from the first two (e.g., if `pain` + `contrast` selected, add `aspiration` for an optimistic counterpoint).
3. **Override — strong pain points:** If the product has specific, felt pain points, `pain` must be one of the 3 regardless of other selections.
4. **Override — viral product:** If the product is trending or has documented viral momentum, `social-proof` must be one of the 3.

**After selecting the 3 angle IDs**, generate a **product-specific `approach_sentence`** for each — a 1-sentence description of how this angle applies to this specific product (not generic).

#### Reference: Angle Types

| Angle | ID | Core Argument | Best For |
|-------|-----|--------------|----------|
| Pain Agitation | `pain` | Your current situation is worse than you think. | Products solving a clear, felt problem (skin, sleep, weight, odor, clutter). Problem-aware audiences. |
| Aspiration | `aspiration` | Here's what life looks like on the other side. | Lifestyle, fitness, fashion, beauty, wellness. Aspirationally motivated audiences. |
| Social Proof | `social-proof` | Everyone else already knows about this. | Trending, viral, mass-market products. Solution-aware or ready-to-act audiences. |
| Authority | `authority` | The experts agree — here's why. | Science-backed, clinical, or technical products. Skeptical audiences. |
| Contrast | `contrast` | What you're doing now vs. what actually works. | Products replacing an existing habit or inferior solution. Solution-aware audiences comparing options. |

**Angle Selection Guide:**

| Product Characteristic | Best Angles | Why |
|------------------------|-------------|-----|
| Strong pain points (skin, sleep, weight) | `pain`, `contrast` | Audience already feels the problem — agitate then offer the gap |
| Aspirational category (fitness, fashion, lifestyle) | `aspiration`, `social-proof` | Audience wants to become something — pull toward identity |
| Science-backed / clinical claims | `authority`, `contrast` | Credibility reduces skepticism; contrast shows the mechanism clearly |
| Trending / viral product | `social-proof`, `pain` | Momentum is the argument; pair with the problem that drives adoption |
| Clear before/after results | `contrast`, `pain` | Visual proof is compelling; pain raises the stakes of the before state |

**Best hook pairings by angle:**

| Angle | Best Hook Types | Best Personas |
|-------|----------------|--------------|
| `pain` | `relatability`, `direct` | Relatable Bestie, Hot Mess |
| `aspiration` | `proof`, `curiosity` | Energetic Enthusiast, Quiet Authority |
| `social-proof` | `curiosity`, `relatability` | Relatable Bestie, Energetic Enthusiast |
| `authority` | `controversy`, `direct` | Quiet Authority, Raw Reviewer |
| `contrast` | `controversy`, `proof` | Raw Reviewer, Quiet Authority |

No STOP — proceed directly to Step 4.

---

### Step 4: Select 2 CTAs

Auto-select **2 contrasting CTA patterns**. No user input required.

**Selection rule — always pick one from each pressure tier:**

- **CTA A (low-pressure):** Select `soft-redirect` or `casual-endorsement`
  - Use `soft-redirect` if the primary audience is unaware or early problem-aware
  - Use `casual-endorsement` if the primary audience is solution-aware or the product has a strong price-value story
- **CTA B (high-pressure):** Select `urgency-whisper` or `social-proof-cta`
  - Use `urgency-whisper` if the product has documented stock issues or high demand
  - Use `social-proof-cta` if the product has strong review volume or the audience is skeptical

**After selecting the 2 CTA IDs**, generate a **product-specific `cta_line`** for each — a concrete example line matching that CTA pattern applied to this product. Must pass the anti-pattern ban list.

> **ID note:** The social-proof CTA pattern has ID `social-proof-cta`. The angle has ID `social-proof`. These are different. Always use the correct ID.

#### Reference: CTA Patterns

| CTA Pattern | ID | Pressure | Pattern Summary | Best Awareness |
|-------------|-----|---------|----------------|----------------|
| The Soft Redirect | `soft-redirect` | Low | Casually point toward product without naming it or creating pressure | Unaware, Problem-Aware |
| The Casual Endorsement | `casual-endorsement` | Low | Quick honest-feeling recommendation with price anchor or practical detail | Solution-Aware |
| The Urgency Whisper | `urgency-whisper` | High | Low-key scarcity via real demand signals — not promotional countdown language | Ready-to-Act |
| The "Don't Take My Word" | `social-proof-cta` | High | Deflect to external validation — reviews, other people's results, community consensus | Skeptical, Solution-Aware |
| The Creator Commitment | `creator-commitment` | Medium | Signal personal skin in the game — ongoing use, follow-up plans, personal investment | Cold/New Audiences |

**Awareness-to-CTA Mapping:**

| Funnel Position | Awareness State | Recommended CTA Pattern(s) |
|---|---|---|
| Top funnel | Unaware | `soft-redirect` |
| Top funnel | Problem-aware | `soft-redirect`, `casual-endorsement` |
| Mid funnel | Solution-aware | `social-proof-cta`, `casual-endorsement` |
| Mid funnel | Skeptical | `social-proof-cta`, `creator-commitment` |
| Bottom funnel | Ready-to-act | `urgency-whisper`, `casual-endorsement` |

**Banned CTA formats (never use in any cta_line):**

| Banned Format | Why |
|---|---|
| "Link in bio" / "Link in my profile" | Signals coordinated campaign |
| "Use code [X] for [Y]% off" | Implies affiliate/paid partner |
| "Shop now at [brand].com" | URL reference, not organic |
| "Don't forget to like and subscribe" | Breaks product narrative |
| "Comment [word] and I'll DM you the link" | Engagement-bait |
| Any URL in speech | Reads as scripted |
| Any discount code or promo offer | Signals branded content |
| Any brand website or handle | Brand-owned channel promotion |

No STOP — proceed directly to Phase 3.

---

## Validation Checklist

Before exiting Phase 2, confirm all of the following:

**Hooks (5 total):**
- [ ] Exactly 5 hooks selected or generated
- [ ] One hook per type: `curiosity`, `relatability`, `controversy`, `proof`, `direct`
- [ ] Each hook has a different `awareness_level` assigned (no two hooks targeting identical awareness)
- [ ] Each hook has a `persona` ID and `format` ID assigned
- [ ] All hooks are product-specific (not interchangeable generics)
- [ ] All hooks pass the 6 quality rules (warm start: verify selected hooks; cold start: verify generated hooks)
- [ ] Warm start only: user confirmed hook selection via AskUserQuestion

**Angles (3 total):**
- [ ] Exactly 3 angles selected
- [ ] Each angle has an `angle_id` from the reference table (`pain`, `aspiration`, `social-proof`, `authority`, `contrast`)
- [ ] Override rules checked: `pain` included if strong pain points; `social-proof` included if viral product
- [ ] Variety rule applied: the 3rd angle is emotionally distinct from the first two
- [ ] Each angle has a product-specific `approach_sentence` (not a generic description)

**CTAs (2 total):**
- [ ] Exactly 2 CTAs selected
- [ ] CTA A is low-pressure (`soft-redirect` or `casual-endorsement`)
- [ ] CTA B is high-pressure (`urgency-whisper` or `social-proof-cta`)
- [ ] The social-proof CTA uses ID `social-proof-cta` (NOT `social-proof`)
- [ ] Each CTA has a product-specific `cta_line` that passes the ban list
- [ ] No banned CTA formats appear in any `cta_line`

**Overall:**
- [ ] All 3 dimensions held in memory with complete field sets
- [ ] No file reads deferred to Phase 3 (all reference data resolved here)
- [ ] Ready to hand off to Phase 3: Matrix Assembly (5 × 3 × 2 = 30 combinations)
