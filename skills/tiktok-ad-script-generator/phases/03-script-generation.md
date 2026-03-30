# Phase 3: Script Generation

**Goal**: Expand 3 hooks into 3 full TikTok UGC ad scripts with dialogue, timing, and stage directions.

## Input

3 hooks from Phase 2, each with: `hook_line`, `hook_type`, `awareness_level`, `persona`, `format`.
Product context from Phase 1 (`campaigns/{slug}/product_context.json`) or manual inputs.

## Output

- 3 scripts displayed inline
- `campaigns/{slug}/scripts.md` saved to disk

## Process

> **PATH RULE** (applies to ALL phases): All file paths use `campaigns/{slug}/`. Before any file write (`mkdir`, `Write`, or Python script), verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

### Step 1: Reference Tables (Inline)

All tables below are inlined so the agent does NOT read reference files at runtime.

#### 1A. Script Structure — 4-Section Template

| Section  | Duration | Purpose                            | Content Focus                                                                 |
|----------|----------|------------------------------------|-------------------------------------------------------------------------------|
| Hook     | 0–3s     | Pattern interrupt — stop the scroll | Information gap, emotional trigger, or bold claim                             |
| Problem  | 3–11s    | Relatable pain point               | Expand ONE pain point into a micro-story. Creator has lived this.             |
| Solution | 11–21s   | Product as natural resolution      | Creator's discovery moment. Product solves the problem naturally, not as a pitch. |
| CTA      | 21–26s   | Clear next action with urgency     | Creator-native close. No "link in bio." Feels like advice, not advertising.   |

**Per-section format** — each section uses exactly 3 elements in this order:

```
**{Section} ({start}–{end}s)**
"{Dialogue — verbatim creator speech with filler words, natural pauses}"
{Stage direction — one line, visible action only}
```

#### 1B. Dialogue Rules

1. **Word rate:** ~2.5 words per second across all sections.
2. **Total budget:** ~65 words across 26 seconds (~50 words spoken + natural pauses built in).
3. **Hook dialogue:** 1–2 sentences max. Must pass the "scroll-stop" test.
4. **Problem dialogue:** Expand ONE pain point only. No lists. Make it a mini-story the viewer recognizes from their own life.
5. **Solution dialogue:** Product name appears here for the FIRST TIME. Creator reacts to the product, does not pitch it. Use "And then I tried..." framing, not "This product features..." framing.
6. **CTA dialogue:** No brand voice. No "link in bio", "use code", "shop now". Instead: "search for it", "I'll put the name in the comments", "just look it up, trust me".
7. **Persona voice:** Each script's dialogue must match the assigned persona — filler words, energy level, and speech pattern consistent with the persona profile.

#### 1C. Stage Direction Rules

1. **One line per section** — no multi-line stage directions.
2. **Visible actions only.** Describe what the camera sees, not internal states. Write "Creator holds up product" not "Creator feels excited about the product."
3. **Product placement:** Product appears in stage directions for Solution and CTA sections only. It must NOT appear in Hook or Problem stage directions.
4. **No production notes.** No camera angles, lighting notes, or frame composition.

#### 1D. CTA Patterns

| Pattern | ID | Description | Best Awareness |
|---------|----|-------------|----------------|
| The Soft Redirect | `soft-redirect` | Casually point toward the product without naming it explicitly or creating pressure | Unaware, Problem-aware |
| The Casual Endorsement | `casual-endorsement` | Quick, honest-feeling recommendation with a price anchor or practical detail | Solution-aware, Ready-to-act |
| The Urgency Whisper | `urgency-whisper` | Low-key scarcity by referencing real demand signals — not promotional countdown language | Ready-to-act (bottom funnel) |
| The "Don't Take My Word" | `social-proof` | Deflect to external validation — reviews, other people's results, community consensus | Skeptical, Solution-aware |
| The Creator Commitment | `creator-commitment` | Signal personal skin in the game — ongoing use, follow-up plans, personal investment | New/cold audiences needing trust |

**CTA example lines by pattern:**

- **soft-redirect:** "I'll put the name in the comments, just go look it up" / "I'm not gonna make this a whole thing — just type it into search and you'll find it" / "I don't wanna make this into an ad, but if you're curious I'll drop it below"
- **casual-endorsement:** "Honestly just search for it, it's like $15 and it actually works" / "It's not expensive at all, I think I paid under twenty bucks — just look it up" / "It's one of those things that's stupidly affordable for how well it works"
- **urgency-whisper:** "They keep selling out so if you see it in stock just grab it" / "I waited too long on my last order and it was gone for like three weeks" / "It goes in and out — if it's available when you check, don't sleep on it"
- **social-proof:** "Go read the reviews, I'm not the only one saying this" / "The comments on their page say the same stuff I'm telling you — it's not just me" / "Look it up yourself, the results people are posting are kind of insane"
- **creator-commitment:** "I've been using this for three months, I'll do a follow-up if you want" / "I'll come back and update this if anything changes, I'm not gonna disappear" / "I bought two more last week, that's kind of all I can tell you"

#### 1E. CTA Anti-Patterns — Banned Formats

| Banned Format | Why |
|---|---|
| "Link in bio" / "Link in my profile" | Instantly signals coordinated campaign |
| "Use code [X] for [Y]% off" | Discount codes imply affiliate/paid partner |
| "Shop now at [brand].com" | Direct URL reference, zero organic feel |
| "Don't forget to like and subscribe" | Platform-behavior CTA that breaks product narrative |
| "Comment [word] and I'll DM you the link" | Engagement-bait tactic recognized as coordinated |
| Any CTA referencing a specific URL | URLs in speech read as scripted |
| Any CTA with a discount code or promo offer | Promotional mechanics signal branded content |
| Any CTA naming the brand's website or handle | No real creator organically promotes a brand's owned channel |

#### 1F. Awareness-to-CTA Mapping

| Funnel Position | Awareness State | Recommended CTA Pattern(s) | Reasoning |
|---|---|---|---|
| Top funnel | Unaware | `soft-redirect` | No pressure, let them discover — urgency or social proof feels premature |
| Top funnel | Problem-aware | `soft-redirect`, `casual-endorsement` | They know the problem; a gentle pointer or practical detail moves them |
| Mid funnel | Solution-aware | `social-proof`, `casual-endorsement` | Evaluating options — external validation and practical detail address "why this one" |
| Mid funnel | Skeptical | `social-proof`, `creator-commitment` | Skeptics need more than one voice; commitment signals ongoing accountability |
| Bottom funnel | Ready-to-act | `urgency-whisper`, `casual-endorsement` | Decided — a stock signal or easy practical step closes it |

**Default when awareness is unknown:** `soft-redirect`.

#### 1G. Creator Personas

| Persona | ID | Voice | Best For |
|---------|-----|-------|----------|
| The Relatable Bestie | `relatable-bestie` | Warm, casual, "omg literally" | Lifestyle, beauty, everyday, affordable |
| The Raw Reviewer | `raw-reviewer` | Honest, direct, slightly skeptical | Products with claims, supplements, tech, skincare |
| The Energetic Enthusiast | `energetic-enthusiast` | Hyped, excitable, caps-energy | Fitness, food, experiences, visual wow factor |
| The Quiet Authority | `quiet-authority` | Measured, knowledgeable, no hype | Wellness, professional tools, parenting, finance |
| The Hot Mess | `hot-mess` | Self-deprecating, funny, chaotic | Parenting, cleaning, meal kits, life hacks |

**Persona-to-category guide:**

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

#### 1H. Video Formats

| Format | ID | Best For |
|--------|-----|----------|
| Talking Head | `talking-head` | Reviews, opinions, recommendations |
| Get Ready With Me | `grwm` | Beauty, skincare, fitness prep, morning routines |
| POV / Storytime | `pov-story` | Discovery stories, transformation, emotional connection |
| Before/After Proof | `before-after` | Skincare, cleaning, fitness, anything with visible results |
| Unboxing / First Impressions | `unboxing` | New products, subscription boxes, premium packaging |
| Challenge / Test | `challenge` | Products with bold claims, durability, performance |

---

### Step 2: Generate 3 Scripts

For each of the 3 hooks from Phase 2, expand into a full 4-section script.

**Timing budget per script:** Hook 3s + Problem 8s + Solution 10s + CTA 5s = ~26s total.
**Dialogue budget per script:** ~65 words total (~2.5 words/sec).

**Per-script generation flow:**

1. **Hook section (0–3s):** Use the `hook_line` from Phase 2 as the dialogue verbatim. Add one-line stage direction describing a visible action — no product in frame.

2. **Problem section (3–11s):** Take the product's primary pain point and write a 2–3 sentence micro-story. The creator has lived this problem — it is personal, not hypothetical. Use the assigned persona's speech pattern (filler words, energy level, sentence structure). Do NOT mention the product name. Stage direction shows the creator's emotional state through visible action — no product in frame.

3. **Solution section (11–21s):** Creator discovers or uses the product. The product name appears for the FIRST TIME here. Use "And then I tried..." or "My friend sent me..." framing — never "This product features..." framing. Creator reacts authentically (surprise, relief, satisfaction). This is not a pitch. Stage direction shows creator interacting with the product — product visible for the first time.

4. **CTA section (21–26s):** Auto-select CTA pattern from the awareness-to-CTA mapping:
   - **Top funnel** (unaware / problem-aware) → `soft-redirect` or `casual-endorsement`
   - **Mid funnel** (solution-aware / skeptical) → `social-proof` or `creator-commitment`
   - **Bottom funnel** (ready-to-act) → `urgency-whisper` or `casual-endorsement`
   Write 1–2 sentences matching the selected CTA pattern and the persona's voice. Stage direction shows a casual sign-off with product still visible.

5. **One-line stage direction per section.** Visible actions only — no camera angles, lighting, or internal states.

**Emotional arc assignments (mandatory — the 3 scripts MUST use these arcs):**

- **Script 1 — Discovery arc:** Creator encounters the product for the first time. Tone: genuine surprise, stumbling onto something unexpectedly good.
- **Script 2 — Proof arc:** Creator demonstrates or confirms a result. Tone: confident, showing evidence, "I was right about this."
- **Script 3 — Urgency arc:** Creator conveys limited time, regret avoidance, or social proof pressure. Tone: "don't make my mistake, act now."

---

### Step 3: Quality Rules

#### Script-Set-Level Rules

1. **3 distinct creators.** The 3 scripts must feel like 3 different people with 3 different approaches to the same product. If they read like the same script reworded, the set fails.
2. **3 distinct emotional arcs.** Script 1 = Discovery, Script 2 = Proof, Script 3 = Urgency. No arc may be reused.
3. **Product integration.** The product must feel like a natural part of the creator's life, not a sponsored placement dropped into an unrelated story.

#### Dialogue Quality Rules

4. **Product-specific language.** Every hook and script must reference the specific product, category, or pain point — no generic lines that could apply to anything.
5. **Platform-native phrasing.** Dialogue must sound like TikTok — contractions, filler words, sentence fragments, casual energy. Not Instagram captions, YouTube intros, or marketing copy.
6. **No brand voice.** No superlatives ("best ever", "game-changing"), no feature lists, no marketing jargon, no CTAs embedded in non-CTA sections.
7. **No duplicates.** No two scripts may share the same hook line, the same problem angle, or the same CTA phrasing.

#### Per-Section Validation

8. **Timing sums:** Hook 3s + Problem 8s + Solution 10s + CTA 5s = ~26s. Check each script.
9. **Word count:** ~65 words total per script. Count and verify.
10. **Product name placement:** Product name first appears in Solution section. Not in Hook. Not in Problem.
11. **Persona voice consistency:** Each script's dialogue matches the assigned persona's filler words, energy level, and speech pattern across all 4 sections.
12. **CTA pattern match:** The CTA pattern used matches the awareness level per the mapping table in Step 1F.
13. **Stage directions:** One line per section. Visible actions only. Product visible in Solution and CTA only — never in Hook or Problem.

---

### Step 4: Display Results

Display the scripts in this exact format:

```
## 🎬 3 TikTok Ad Scripts for {product_name}

**Target**: {age_range} {gender} · Pain: {pain_points[0]} · Desire: {desires[0]}

---

## Script 1: "{Title}" ({Hook Type} × {Persona})
Funnel: {Top/Mid/Bottom} · Awareness: {level} · Format: {format}

**Hook (0–3s)**
"{dialogue}"
{stage direction}

**Problem (3–11s)**
"{dialogue}"
{stage direction}

**Solution (11–21s)**
"{dialogue}"
{stage direction}

**CTA (21–26s)**
"{dialogue}"
{stage direction}

---

## Script 2: "{Title}" ({Hook Type} × {Persona})
Funnel: {Top/Mid/Bottom} · Awareness: {level} · Format: {format}

**Hook (0–3s)**
"{dialogue}"
{stage direction}

**Problem (3–11s)**
"{dialogue}"
{stage direction}

**Solution (11–21s)**
"{dialogue}"
{stage direction}

**CTA (21–26s)**
"{dialogue}"
{stage direction}

---

## Script 3: "{Title}" ({Hook Type} × {Persona})
Funnel: {Top/Mid/Bottom} · Awareness: {level} · Format: {format}

**Hook (0–3s)**
"{dialogue}"
{stage direction}

**Problem (3–11s)**
"{dialogue}"
{stage direction}

**Solution (11–21s)**
"{dialogue}"
{stage direction}

**CTA (21–26s)**
"{dialogue}"
{stage direction}

---

💡 **Next steps**:
→ Turn a script into a full UGC video: `/ugc-video {url}`
→ Test all 3 with 30 variations: `/tiktok-creative-testing {url}` (coming soon)
```

**Display rules:**

- Within each script, order sections: Hook → Problem → Solution → CTA.
- The dual conversion CTA at the bottom (next steps with `/ugc-video` and `/tiktok-creative-testing`) MUST always be present.
- If input was a URL, include it in the CTA commands (e.g., `/ugc-video https://example.com`). If manual mode, omit the URL argument (e.g., `/ugc-video`).

---

### Step 5: Save to File

Save the full output to `campaigns/{slug}/scripts.md` with YAML frontmatter.

**File format:**

```
---
product: {product_name}
url: {url or "manual input"}
generated_at: {ISO 8601 UTC timestamp}
script_count: 3
industry_category: {industry_category}
sub_category: {sub_category}
target_age: {age_range}
target_gender: {gender}
---

[Same content as display output — all 3 scripts with metadata headers, dialogue, stage directions, and the dual conversion CTA at the bottom]
```

**PATH RULE:** Before writing, verify the directory exists:

```
ls campaigns/{slug}/
```

If the directory does not exist, create it:

```
mkdir -p campaigns/{slug}
```

Then write the file.

---

## Validation Checklist

- [ ] Exactly 3 scripts generated
- [ ] Each script has 4 sections: Hook, Problem, Solution, CTA
- [ ] Timing sums to ~26s per script (Hook 3s + Problem 8s + Solution 10s + CTA 5s)
- [ ] Dialogue budget ~65 words per script
- [ ] Product name first appears in Solution section (not Hook or Problem)
- [ ] CTA pattern matches awareness level (top → soft/casual, mid → social-proof/commitment, bottom → urgency/casual)
- [ ] Each script uses assigned persona's voice throughout
- [ ] 3 scripts feel like 3 different creators (not same script reworded)
- [ ] Emotional arcs distinct: Script 1 (discovery), Script 2 (proof), Script 3 (urgency)
- [ ] Stage directions are one-line, visible actions only, no camera/lighting notes
- [ ] No brand voice in any dialogue (no superlatives, CTAs, feature lists, marketing jargon)
- [ ] All reference tables inlined — no file reads at runtime
- [ ] Display format matches template with metadata headers
- [ ] Dual conversion CTA present at bottom (`/ugc-video` + `/tiktok-creative-testing`)
- [ ] `campaigns/{slug}/scripts.md` saved with YAML frontmatter
