# Phase 3-5: Creative Package (Single LLM Call — No Checkpoint)

> **CHANGED in v5.2**: Narrative arc system added (5 arcs, beat emotional mapping, arc-aware visible action templates). `narrativeArc` field added to `creative_direction.json`. `emotionalJourney` field now mapped to beat behaviour explicitly. `proofMoment` enforcement added — must appear in Beat 2 or Beat 3 `productRole`. CTA pattern system added to Beat 3. Image variant diversity seeds added. Generation sequence updated to arc-first.

**Goal**: From the selected topic, produce the complete creative package in one pass — creative vision, image prompt, and shot-by-shot production plan.

## Contents

- [Global Production Standards](#global-production-standards) — camera setup, Beat 1 product visibility
- [Step 0: Arc + Angle Confirmation](#step-0-arc--angle-confirmation)
- [Step 1: Reference Tables](#step-1-reference-tables-inline--no-file-reads) — personas, angles, arcs, hooks, CTA patterns
- [Step 2: Generate Artifacts](#step-2-generate-all-2-artifacts)
  - [Artifact 1: Creative Direction JSON](#artifact-1-creative-direction-creative_directionjson) — schema, auto-validate rules
  - [imgPrompt Rules (12 rules)](#imgprompt-field-rules)
  - [Artifact 2: Shot List](#artifact-2-shot-list-shot_listmd) — 3-beat structure, dialogue quality rules
- [Step 3: Save Artifacts](#step-3-save-all-artifacts)
- [Validation Checklist](#validation-checklist)

## Input

- `product_context.json` (from Phase 1+2)
- Selected topic from STOP 1 — includes `angle`, `arc`, `hookLine` passed directly from Phase 1+2

## Output (2 Artifacts in One Call)

- `creative_direction.json` — narrative arc, content angle, persona fingerprints, hook strategy, production feel, imgPrompt, image variant seeds
- `shot_list.md` — 3 beats (12s): Hook (0-3s), Build (3-8s), Payoff (8-12s) with arc-mapped emotional states

---

## Global Production Standards

### Camera Setup Standard

```
Camera:     Stationary — tripod or stable surface mount
Visible:    No camera, no tripod, no phone in frame — ever
Framing:    Vertical (9:16), waist-up
Height:     Eye-level to chest-up
Style:      Slightly lo-fi — consumer camera feel, not studio
```

Every shot description and the imgPrompt must be written assuming this setup. Never describe the creator holding a phone or filming selfie-style.

### Beat 1 (Hook) Product Visibility — Mandatory

**The product must be visible in Beat 1 / Shot 1. Non-negotiable.**

The starting frame image is the video model's primary visual reference for the entire clip. Product absent from Shot 1 = model hallucination or inconsistent product appearance mid-video. This rule aligns with imgPrompt Rules 7 and 12.

Use **product-present tension**: creator holds or wears the product while delivering the Hook line. The product being visible does not mean it is being featured — it just has to be in frame.

---

## Process

### Step 0: Arc + Angle Confirmation

The selected topic from STOP 1 already has `angle` and `arc` assigned. Confirm both are valid before proceeding:
- `angle` is one of the 7 content angles
- `arc` is one of the 5 narrative arcs
- `hookLine` is under 15 words, no brand name, product-truth-derived

If any are missing or invalid (e.g. user selected "Give me a different direction"), regenerate topic with new angle and arc before continuing.

---

### Step 1: Reference Tables (Inline — no file reads)

> **Canonical sources:** Personas → `reference/ugc-creator-personas.md` | Hooks → `reference/hook-structures.md` | Angles → `reference/content-clusters.md` | Arcs → `reference/narrative-arcs.md`. Tables below are inlined summaries — update canonical files first, then sync here.

#### Narrative Arcs — Beat Emotional Mapping

The arc determines what each beat *does emotionally*. The `emotionalJourney` field must be populated from this table — not invented generically. The dialogue and performance for each beat must reflect the emotional state defined by the arc.

| Arc | Beat 1 emotional state | Beat 2 emotional state | Beat 3 emotional state |
|---|---|---|---|
| **Unexpected Convert** | Resistance / stated skepticism — flat, slightly self-deprecating | Reluctant surprise — the flip, energy shifts subtly | Dry conviction — still a little annoyed it works |
| **Accidental Discovery** | Casual disbelief at the circumstance — warm, relaxed | Genuine surprise softening into recognition | Settled quiet relief — *"I haven't gone back"* |
| **Before/After Confession** | Candid exposure of the problem — honest, not dramatic | Quiet pivot — reactive to the product | Understated satisfaction — result speaks, creator doesn't push |
| **The Thing Nobody Told Me** | Measured urgency — this matters, delivered flat | Evidence delivery — calm, specific, no filler | Quiet viewer implication — instructional but not preachy |
| **3-Word Review** | Flat confidence — verdict stated, [pause] | Matter-of-fact evidence — specific numbers, no enthusiasm | Minimal close — even flatter than Beat 1 |

**Rule**: Beat 3's emotional state must be distinguishably different from Beat 1's. If they read the same, the arc has failed — rewrite until the shift is visible in the dialogue.

#### Arc-Aware Visible Action Templates

Use these in the `performance` field per beat. Adapt to product category — these are structural starting points, not fixed directions.

| Arc | Beat 1 performance | Beat 2 performance | Beat 3 performance |
|---|---|---|---|
| Unexpected Convert | Holds product casually, slight eye-roll or knowing look at camera | Lifts product to examine it, turns label toward camera — the flip gesture | Sets product down in front, looks directly at camera — done |
| Accidental Discovery | Holds product the way you'd hold something found at a market — casual, slightly turned | Looks at product, slight head tilt, back to camera | Sets product down, small shrug, easy smile |
| Before/After Confession | Holds product at chest height while naming the before state | Holds product up briefly — acknowledgment, not presentation | Sets product on surface in front, hands free, holds camera eye contact |
| The Thing Nobody Told Me | Holds product at chest, direct camera eye contact — delivery is the performance | Brief product lift to show it, back to chest — evidence gesture | Sets product down, simple nod, holds eye contact through CTA |
| 3-Word Review | Holds product, looks at camera, delivers verdict — holds still during pause | Lifts product slightly, brief look at it, back to camera | Sets product down, one slow nod, holds eye contact until cut |

#### Creator Personas — Linguistic Fingerprints

Apply fingerprints **literally** in dialogue and `speechPattern` field. Not vibe descriptors — speech patterns to reproduce verbatim.

| Persona | ID | Fingerprints | Camera Style |
|---|---|---|---|
| The Relatable Bestie | `relatable-bestie` | Opens: *"Okay so—"*, *"Not to be dramatic but—"*, *"I literally—"* / Trails off: *"...you know?"*, *"...which, same."* / Self-interrupts mid-sentence / Softeners: *"and I'm not even exaggerating"* | Intimate, close-up, natural light |
| The Raw Reviewer | `raw-reviewer` | Verdict-first structure / Opens: *"I'll be honest—"*, *"I wasn't going to post this—"* / The flip: *"I didn't think this was going to be different. And then—"* / Precision: specific numbers + timeframes / Restraint: *"I'm not going to oversell this"* | Steady, direct-to-camera, neutral backdrop |
| The Energetic Enthusiast | `energetic-enthusiast` | Fragments: *"Wait."* / *"STOP."* / *"No."* / Rhetorical questions: *"Why did nobody tell me about this?"* / Repetition: *"It's so good. Like, it's SO good."* / Direct viewer callout | Dynamic, movement, reaction shots |
| The Quiet Authority | `quiet-authority` | Short declaratives, no filler / Pauses before key claims / Friction removal: *"It's not complicated"* / *"You don't need much"* / Uses "you" sparingly | Still, composed, minimal cuts |
| The Hot Mess | `hot-mess` | Self-interrupts: *"Okay so I was going to — actually no, the backstory matters."* / Laughs at self mid-sentence / Hyperbole about own failure / Reluctant discovery framing | Slightly unsteady, messy environment |
| The Skeptic-Turned-Believer | `skeptic-believer` | Opens with resistance: *"I genuinely rolled my eyes at this"* / Irony: *"I'm aware of how this looks"* / Reluctant flip: *"I kept waiting for it to stop working. It hasn't."* / Stays surprised at end | Steady, direct-to-camera |

#### Content Angles

| Angle | Premise | Best cluster |
|---|---|---|
| Contrarian | Goes against category consensus | Social Currency |
| Specific Use Case | Hyper-niche situation viewer recognises as themselves | Product Truth / Creator Story |
| Reluctant Recommendation | Creator didn't want to like it — posts anyway | Creator Story |
| Comparison Flip | Cheap vs. expensive — cheap won | Social Currency / Product Truth |
| Accidental Discovery | Found it by chance — never went back | Creator Story |
| Mistake → Fix | Creator was doing something wrong — product revealed or fixed it | Social Currency / Product Truth |
| 3-Word Review | Opens with stark verdict, earns it with one piece of evidence | Product Truth |

#### Hook Types

| Type | Mechanism | Best with | 12s note |
|---|---|---|---|
| curiosity | Information gap the brain must close | Raw Reviewer, Quiet Authority, Skeptic-Turned-Believer | Pain embedded in premise — no setup needed |
| relatability | Viewer self-selects: *"that's me"* | Relatable Bestie, Hot Mess | Hyper-specific required — generic = invisible |
| controversy | Agree/disagree response keeps viewers watching | Raw Reviewer, Skeptic-Turned-Believer, Energetic Enthusiast | Must be defensible in 12s |
| proof | Shows outcome first | Energetic Enthusiast, Raw Reviewer | Product visible in Beat 1; visual result strongest |
| direct | Command that sounds like personal advice | Quiet Authority, Raw Reviewer | Specific command only — generic = scrolled past |

#### CTA Patterns — Beat 3

Beat 3 ends with an implicit CTA. Select the pattern that matches the audience awareness level. Do not stack patterns — one per video.

| Pattern | ID | Best awareness | Beat 3 example |
|---|---|---|---|
| Caption Link | `caption-link` | Solution-aware, Ready-to-act | *"It's not expensive at all — link's in my caption"* |
| Comment Trigger | `comment-trigger` | Problem-aware, Solution-aware | *"Drop LINK in the comments and I'll send it to you"* |
| Casual Endorsement | `casual-endorsement` | Solution-aware | *"It's like $15 and it actually works — linked below"* |
| Urgency Whisper | `urgency-whisper` | Ready-to-act | *"They keep selling out — link's in my caption if it's still there"* |
| Social Proof Redirect | `social-proof` | Skeptical, Solution-aware | *"Go read the reviews — I'm not the only one saying this. Link's below."* |
| Creator Commitment | `creator-commitment` | New / cold audiences | *"I'm on my third one. That's kind of all I can tell you. Link's in my caption."* |

**CTA selection by arc:**

| Arc | Natural CTA pattern | Why |
|---|---|---|
| Unexpected Convert | `creator-commitment` | Ongoing use signals the flip wasn't a fluke |
| Accidental Discovery | `caption-link` | Casual — mirrors the accidental feel of the whole video |
| Before/After Confession | `caption-link` or `urgency-whisper` | Result speaks; friction should be minimal |
| The Thing Nobody Told Me | `social-proof` | Deflects to external validation after a bold revelation |
| 3-Word Review | `urgency-whisper` or `caption-link` | Flat close matches the flat energy of the arc |

**Banned CTA formats (absolute):**
- The exact phrase *"link in bio"* (signals coordinated campaign)
- *"Use code [X] for [Y]% off"* (implies affiliate/paid)
- *"Shop now at [brand].com"* (zero organic creator phrasing)
- Any discount code or promotional offer
- Stacked CTAs — one action per close, always

---

### Step 2: Generate All 2 Artifacts

Generate the complete creative package in a single thinking pass. All artifacts must be internally consistent:
- `imgPrompt` reflects `productionFeel` + `creatorPersona`
- Shot list expands the arc's beat structure
- Beat 1's `productRole` matches the imgPrompt's product visibility
- Beat 3 ends with the CTA pattern selected for the arc + awareness level

**Generation sequence (follow this order):**
1. Confirm arc + angle from selected topic
2. Map arc to Beat 1/2/3 emotional states (from Arc Beat Mapping table)
3. Select persona + copy fingerprints into `speechPattern`
4. Select hook type (must match arc's Beat 1 emotional state)
5. Select CTA pattern (matched to arc + awareness level)
6. Write `creative_direction.json` (including imgPrompt + variant seeds)
7. Write `shot_list.md` (arc-mapped emotional states, Beat 1 product visible, proofMoment in Beat 2 or 3)

---

#### Artifact 1: Creative Direction (`creative_direction.json`)

```json
{
  "conceptName": "2-4 words. Punchy, ownable. Not generic.",
  "conceptSummary": "2-3 sentences. Starts with 'This video lives in...'",
  "narrativeArc": "One of: Unexpected Convert | Accidental Discovery | Before/After Confession | The Thing Nobody Told Me | 3-Word Review",
  "contentAngle": "One of: Contrarian | Specific Use Case | Reluctant Recommendation | Comparison Flip | Accidental Discovery | Mistake→Fix | 3-Word Review",
  "creatorPersona": {
    "archetypeName": "e.g. The Raw Reviewer",
    "archetypeId": "e.g. raw-reviewer",
    "energyLevel": "e.g. Calm and candid | High energy | Dry and deadpan",
    "physicalPresence": "General behavior style — e.g. 'minimal movement, direct posture, deliberate hand placement'. No micro-actions (eyebrow raises, breath pacing, shoulder drops).",
    "speechPattern": "Copy exact fingerprints from persona table — sentence openers, trailing patterns, filler words, self-interruption structures. Not a vibe summary."
  },
  "hookStrategy": {
    "hookType": "curiosity | relatability | controversy | proof | direct",
    "hookLine": "Specific hook line from Phase 1+2 topic — under 15 words, no brand name, product-truth-derived",
    "productTruthUsed": "Which product truth mining answer this hook is built from"
  },
  "contentAngleDetail": {
    "emotionalJourney": "Arc-mapped A→B→C from Beat Mapping table — e.g. 'Resistance (Beat 1) → Reluctant surprise (Beat 2) → Dry conviction (Beat 3)'",
    "productTruth": "The one product truth this video reveals authentically",
    "proofMoment": "The specific visible moment in Beat 2 or Beat 3 where the product claim is proven — e.g. 'creator holds shoe at chest height, both hands, label readable, looks at it with mild surprise'. MUST reference a beat."
  },
  "ctaStrategy": {
    "ctaPattern": "caption-link | comment-trigger | casual-endorsement | urgency-whisper | social-proof | creator-commitment",
    "ctaLine": "Verbatim CTA dialogue for Beat 3 close — creator-native, no brand voice",
    "awarenessLevel": "unaware | problem-aware | solution-aware | ready-to-act"
  },
  "productionFeel": {
    "setting": "Where is this filmed? Name specific background objects.",
    "cameraStyle": "Stationary [composition] — e.g. 'Stationary, eye-level, waist-up, slight natural tilt'",
    "lightingFeel": "e.g. Natural window light | Ring light glow | Golden hour outdoor",
    "productPlacement": "How product appears in Beat 1 and throughout — must follow Rule 12 category framing and Beat 1 visibility rule.",
    "frameImperfections": "Imperfections to PRESERVE — e.g. 'slight overexposure from window, digital grain, casual tilt'"
  },
  "imgPrompt": "80-150 word photorealistic UGC starting frame prompt. Derive from productionFeel + creatorPersona. Apply all 12 rules. Product clearly visible per Rule 7 + Rule 12.",
  "variantSeeds": {
    "v1": "Base: creator neutral expression, product held at chest height — standard start frame",
    "v2": "Creator mid-gesture — product extended slightly toward camera, slightly more dynamic pose",
    "v3": "Background depth variation — same creator + product, background slightly more visible / different depth of field",
    "v4": "Slight angle variation — creator turned 10-15 degrees from center, same product hold, same environment"
  }
}
```

**Auto-validate before saving (fix silently, do not surface to user):**

- `narrativeArc` is one of the 5 arcs — matches the arc from selected topic
- `contentAngle` is one of the 7 angles — matches the angle from selected topic
- `emotionalJourney` is populated from the Arc Beat Mapping table — not a generic summary
- `proofMoment` references a specific beat (Beat 2 or Beat 3) and describes a visible interaction
- `ctaPattern` is matched to arc + awareness level from the CTA selection table
- `ctaLine` is verbatim, creator-native — no brand voice, no banned formats
- `speechPattern` contains actual fingerprints — not a vibe summary
- `hookLine` is under 15 words, no brand name, product-truth-derived
- `cameraStyle` begins with "Stationary"
- `productPlacement` specifies Beat 1 visibility + Rule 12 category handling
- `variantSeeds` has 4 distinct variation instructions — not 4 copies of the same description
- `conceptName` is specific and ownable — not generic

---

#### `imgPrompt` Field Rules

All 12 rules apply. Write directly into `creative_direction.json.imgPrompt`.

| Rule | Requirement |
|---|---|
| 1 — Photorealistic | Include *'photorealistic, consumer camera snapshot quality'*. Ban: cinematic, ultra-HD, 4K, studio quality |
| 2 — 9:16 framing | Vertical 9:16 framing. No barrel distortion, fish-eye, or black edges. |
| 3 — Creator specificity | No banned words: flawless, model, perfect skin, stunning, gorgeous. Use age range, specific clothing, expression via muscle groups. |
| 4 — Stationary camera + creator facing lens | Creator faces camera directly, natural eye contact. Slightly offset from center OK. Full head and shoulders visible — no head crop. No selfie pose. No visible camera or tripod. |
| 5 — Real environment | Name specific background objects. Ban: clean background, minimal room, simple white wall. |
| 6 — Amateur camera lighting | Consumer-camera rendering: overexposure, colour cast, digital grain. Ban: studio lighting, softbox. |
| 7 — Naturally prominent product | Product clearly visible, uncropped, label readable. Casually held or placed — not center-frame, not hero-lit, not staged. Minimum 15-20% of visible frame area. |
| 8 — No text | Zero readable text, captions, watermarks, REC indicators, timestamps, or platform UI. |
| 9 — Closing modifiers | End with exactly: *'vertical 9:16 portrait, consumer camera snapshot, photorealistic UGC, not staged, not professional, slight camera imperfections, real environment'* |
| 10 — Length + scope | 80-150 words. Subject → environment → lighting → framing → closing modifiers. Still image only — no motion, emotion, or performance descriptions. |
| 11 — Original creator | Unique person: age range, ethnicity, hair style/color, specific clothing. MUST NOT resemble anyone in product reference photos. |
| 12 — Product-category framing | **Footwear**: Held at chest/face level — NEVER worn on feet. **Jewelry/accessories**: Worn or held near face/neck/wrist. **Beverages/food**: Held at chest height, label facing camera. **Skincare/beauty**: Held near face, skin + label both visible. **Apparel**: Worn, waist-up framing. **Supplements/small goods**: Held at chest height, label legible. **Tech/gadgets**: Held in both hands at chest, screen visible. **Default**: Held at chest-to-face height, both face and product clearly visible. |

#### Image Variant Diversity

The 4 variants are generated from the same base `imgPrompt` but each variant applies a **seed instruction** from `variantSeeds` to create meaningfully diverse options at STOP 2. The seed instruction modifies a single visual parameter — pose, depth, angle — without changing the creator, product, or environment.

Apply variant seeds by appending the seed instruction to the base imgPrompt when generating each variant in Phase 6:
- Variant 1: base imgPrompt only (no seed modification)
- Variant 2: append `variantSeeds.v2` instruction to imgPrompt
- Variant 3: append `variantSeeds.v3` instruction to imgPrompt
- Variant 4: append `variantSeeds.v4` instruction to imgPrompt

---

#### Artifact 2: Shot List (`shot_list.md`)

**Video length: 12 seconds fixed.** 3-beat structure, arc-mapped emotional states.

| Beat | Name | Duration | Purpose |
|---|---|---|---|
| Beat 1 — Hook (0-3s) | Hook | 3s | Pattern interrupt — product visible, arc's opening emotional state |
| Beat 2 — Build (3-8s) | Build | 5s | Arc's middle move — creator engages product, proofMoment must appear here or in Beat 3 |
| Beat 3 — Payoff (8-12s) | Payoff | 4s | Arc's close — product truth delivered, CTA pattern applied |

**Timing rule**: Beat 1 + Beat 2 + Beat 3 = 12 seconds exactly.

**Camera rule**: Every beat assumes stationary camera. `cameraDirection` must begin with stationary framing — e.g. *"Stationary eye-level, waist-up, slight natural tilt"*.

**Beat 1 product visibility rule**: `productRole` for Beat 1 must specify product as present, held/worn per Rule 12, legible in frame.

**proofMoment enforcement**: The `proofMoment` from `creative_direction.json` must appear in Beat 2 or Beat 3's `productRole`. If it's not referenced in either beat, the shot list fails validation.

**Arc emotional state rule**: Each beat's `dialogue` and `performance` must reflect the emotional state assigned to that beat by the arc (from the Beat Mapping table). If Beat 3 dialogue sounds emotionally the same as Beat 1, rewrite.

Per-beat fields:

- **beat** — number and name (1: Hook, 2: Build, 3: Payoff)
- **arcEmotionalState** — the emotional state for this beat per the arc mapping table (e.g. *"Resistance / stated skepticism"* for Beat 1 of Unexpected Convert)
- **dialogue** — VERBATIM with persona fingerprints applied literally. Filler words, pauses (...), ALL CAPS stress, [bracketed actions]. Never clean sentences. ~2.5 words/second. **~24 words total across all 3 beats.** Natural pauses with `...` for lip sync reliability. **Test: read aloud at 2.5 words/second. If it sounds like a brand wrote it — rewrite.**
- **performance** — visible physical actions ONLY from arc-aware visible action templates. Ban all internal states: emotional arc, vocal fry, conviction, skepticism, sincerity, breath pacing, shoulder tension. 1-2 key actions per beat maximum.
- **cameraDirection** — begins with *"Stationary [composition]"* — imperfections to PRESERVE
- **productRole** — specific physical interaction per beat. Beat 2 or 3 must reference the `proofMoment`. Never vague gestures.
- **ctaDirection** — Beat 3 only: the CTA line and pattern ID. e.g. *"'Link's in my caption' — caption-link pattern"*
- **ambientDetail** — background audio, environment realism
- **duration** — exact seconds, must sum to 12s

---

#### Dialogue Quality Rules

All 7 rules apply. A script that fails any rule must be rewritten before saving.

**1. Hook line earns the next 3 seconds.**
First sentence (Beat 1) must create an information gap, trigger self-identification, or make a bold claim from product truth mining. Generic patterns (*"I can't believe this product"*, *"You guys I'm obsessed"*) always fail.

**2. Apply persona fingerprints literally.**
Use exact openers, trailing patterns, filler words, self-interruption structures from the persona table. Generic sentences that could come from any persona = rewrite.
- Relatable Bestie: runs on, self-interrupts, *"okay so"*, trails with *"...you know?"*
- Raw Reviewer: verdict-first, specific numbers, *"I'll be honest"* before flip
- Energetic Enthusiast: fragments, *"WAIT."*, rhetorical questions, repetition
- Quiet Authority: short declaratives, pauses load-bear meaning, no filler
- Hot Mess: spirals, laughs at herself, reluctant discovery
- Skeptic-Turned-Believer: opens with stated resistance, reluctant flip, stays surprised

**3. One product truth, stated once, with conviction.**
The product claim lands in Beat 3 as a discovery — not a tagline. Bad: *"It's really moisturizing."* Good: *"My skin hasn't done THAT since like... high school?"*

**4. Arc emotional shift is visible in dialogue.**
Beat 3 must feel emotionally different from Beat 1. The shift must be readable in the words themselves — not just described in the `arcEmotionalState` field.

**5. No brand voice.**
Ban: superlatives, CTA language, feature lists, anything that sounds like copy. Creator USES the product, they don't SELL it.

**6. Dialogue must be performable.**
Read aloud at ~2.5 words/second. Include natural breath points with `...` between clauses.

**7. Product visible in Beat 1 — dialogue must not contradict this.**
Hook line must work with the product present — tension comes from what the creator says, not from withholding the product.

---

### Step 3: Save All Artifacts

Save to `campaigns/{slug}/`:

1. `creative_direction.json` — includes `narrativeArc`, `contentAngle`, `ctaStrategy`, `variantSeeds`, and persona `speechPattern` with fingerprints
2. `shot_list.md` — 3 beats, Beat 1 product visible, `arcEmotionalState` per beat, `proofMoment` referenced in Beat 2 or 3, CTA in Beat 3

**Immediately proceed to Phase 6.** Do NOT surface any output to the user.

> **NO CHECKPOINT — DO NOT STOP**

---

## Validation Checklist

### Creative Direction

- [ ] `narrativeArc` populated — one of the 5 arcs, matches selected topic (new field)
- [ ] `contentAngle` populated — one of the 7 angles, matches selected topic
- [ ] `emotionalJourney` populated from Arc Beat Mapping table — not generic
- [ ] `proofMoment` references Beat 2 or Beat 3 specifically with a visible interaction
- [ ] `ctaPattern` selected and matched to arc + awareness level (new field)
- [ ] `ctaLine` is verbatim, creator-native, no banned formats
- [ ] `speechPattern` contains actual fingerprints — not a vibe summary
- [ ] `hookLine` under 15 words, no brand name, product-truth-derived
- [ ] `conceptName` specific and ownable
- [ ] `cameraStyle` begins with "Stationary"
- [ ] `productPlacement` specifies Beat 1 visibility + Rule 12 category handling
- [ ] `variantSeeds` has 4 distinct variation instructions (new field)
- [ ] `imgPrompt` 80-150 words, ends with required closing modifiers, no banned words
- [ ] `imgPrompt` Rule 4 (stationary, no selfie, no phone visible)
- [ ] `imgPrompt` Rule 7 (product clearly visible, 15-20% frame area)
- [ ] `imgPrompt` Rule 12 (product-category framing applied)

### Shot List

- [ ] 3 beats: Hook 0-3s, Build 3-8s, Payoff 8-12s — sum = 12s exactly
- [ ] `arcEmotionalState` field present for every beat (new field)
- [ ] Beat 1 `productRole` specifies product present, held/worn per Rule 12
- [ ] Beat 2 or Beat 3 `productRole` references the `proofMoment` from creative direction
- [ ] Beat 3 `ctaDirection` present with CTA line + pattern ID (new field)
- [ ] All `cameraDirection` fields begin with "Stationary"
- [ ] ~24 words total dialogue across all 3 beats
- [ ] Persona fingerprints applied literally in dialogue
- [ ] Performance: visible actions only — 1-2 per beat, from arc-aware templates
- [ ] Beat 3 emotional state distinguishably different from Beat 1 in dialogue
- [ ] No brand voice

**Next**: Phase 6 — Image Generation (4 variants with diversity seeds)
