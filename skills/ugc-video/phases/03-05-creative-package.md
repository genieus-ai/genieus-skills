# Phase 3-5: Creative Package (Single LLM Call — No Checkpoint)

> **NEW in v4.3**: starting_frame.json eliminated. imgPrompt merged into creative_direction.json as a top-level field. Phase 3-5 now produces 2 artifacts: creative direction (with imgPrompt) and shot list.

**Goal**: From the selected topic, produce the complete creative package in one pass — creative vision, image prompt, and shot-by-shot production plan.

## Input

- `product_context.json` (from Phase 1+2)
- Selected topic (from `topic_shortlist.md`, chosen at STOP 1)

## Output (2 Artifacts in One Call)

- `creative_direction.json` — creative vision, persona, hook strategy, production feel, imgPrompt
- `shot_list.md` — 1 hook + 3 beats (15s video)

## Process

### Step 1: Reference Tables (Inline — no file reads)

**Creator Personas:**

| Persona | Energy | Best For | Camera Style |
|---------|--------|----------|--------------|
| The Relatable Bestie | Mid — conversational | Lifestyle, beauty, everyday products | Selfie, bedroom/bathroom, natural light |
| The Raw Reviewer | Low-mid — calm, considered | Products with claims, supplements, skincare | Talking head, clean background |
| The Energetic Enthusiast | High — fast, physical | Fitness, food, visual wow factor | Walk-and-talk, quick transitions |
| The Quiet Authority | Low — minimal editing | Wellness, professional tools, parenting | Propped phone, minimal cuts |
| The Hot Mess | Mid-high — comedic | Parenting, cleaning, life hacks | Handheld, messy environment, jump cuts |

**Hook Types:**

| Type | Pattern | Best With |
|------|---------|-----------|
| curiosity | "I can't believe [surprising thing]..." | Raw Reviewer, Quiet Authority |
| relatability | "If you [shared experience], you need to hear this" | Relatable Bestie, Hot Mess |
| controversy | "Unpopular opinion: [bold statement]" | Raw Reviewer, Energetic Enthusiast |
| proof | "[Show result first] — here's how" | Energetic Enthusiast, before/after |
| direct | "You need to stop [X] and try this instead" | Quiet Authority, Raw Reviewer |

### Step 2: Generate All 2 Artifacts

Generate the complete creative package for the selected topic in a single thinking pass. The artifacts must be internally consistent — the imgPrompt reflects the creative direction's production feel, the shot list expands the hook strategy.

---

#### Artifact 1: Creative Direction (`creative_direction.json`)

```json
{
  "conceptName": "2-4 words. Punchy, ownable. Not generic.",
  "conceptSummary": "2-3 sentences. Starts with 'This video lives in...'",
  "creatorPersona": {
    "archetypeName": "e.g. The Relatable Bestie",
    "energyLevel": "e.g. Calm and candid | High energy | Dry and deadpan",
    "physicalPresence": "General behavior style only — e.g. 'natural conversational body language, casual hand gestures'. Do NOT specify micro-actions (eyebrow raises, breath pacing, shoulder drops). Let the shot list derive specific movements.",
    "speechPattern": "Filler words, trailing thoughts, self-corrections, rhythm variation"
  },
  "hookStrategy": {
    "hookType": "curiosity | relatability | controversy | proof | direct"
  },
  "contentAngle": {
    "emotionalJourney": "e.g. Skepticism -> Surprise -> Conviction",
    "productTruth": "The one product truth this video reveals authentically",
    "proofMoment": "The one visual moment that proves the product claim — e.g. 'headlights reflect off logo during dark run'"
  },
  "productionFeel": {
    "setting": "Where is this filmed?",
    "cameraStyle": "e.g. Handheld selfie | Propped phone | Walk and talk | POV",
    "lightingFeel": "e.g. Natural window light | Ring light glow | Golden hour outdoor",
    "productPlacement": "How the product appears",
    "frameImperfections": "Imperfections to PRESERVE — not eliminate"
  },
  "imgPrompt": "80-150 word photorealistic UGC starting frame prompt. Derive from productionFeel + creatorPersona. See 10 rules below."
}
```

**Auto-validate** (fix before saving, don't surface to user):

- `conceptName` is specific to this product + topic — not generic
- `emotionalJourney` is a genuine shift (A → B → C), not a single state
- `physicalPresence` names actual behaviours — not adjectives alone
- `speechPattern` includes filler words, trailing thoughts, rhythm variation
- `frameImperfections` lists imperfections to PRESERVE

---

#### `imgPrompt` Field Rules

Derive `imgPrompt` directly from `productionFeel` + `creatorPersona` — no separate file needed. Write directly into `creative_direction.json.imgPrompt`.

**Apply All 10 IMGPROMPT Rules:**

| Rule | Requirement |
|------|-------------|
| 1 — Photorealistic | Include 'photorealistic, smartphone snapshot quality'. Ban: cinematic, ultra-HD, 4K, studio quality |
| 2 — 9:16 framing | Specify vertical 9:16 framing. Do NOT include barrel distortion, fish-eye, or black edges — use natural smartphone perspective only. |
| 3 — Creator specificity | No banned words: attractive, beautiful, flawless, model, perfect skin, stunning, gorgeous. Use age range, specific clothing, expression via muscles. |
| 4 — Amateur framing | Phone appears propped, creator offset left/right, slight tilt, head slightly cropped |
| 5 — Real environment | Name specific background objects. Ban: clean background, minimal room, simple white wall |
| 6 — Phone camera lighting | Describe phone-camera rendering: overexposure, colour cast, digital grain. Ban: studio lighting, softbox |
| 7 — Incidental product | Product not centred, not hero-lit, label not deliberately angled to camera |
| 8 — No text | No text of any kind — no captions, subtitles, watermarks, titles, logos, credits, REC indicators, timestamps, or platform UI. The image must contain zero readable text or overlay elements. |
| 9 — Closing modifiers | End with exactly: 'vertical 9:16 portrait, iPhone camera snapshot, photorealistic UGC, not staged, not professional, slight camera imperfections, real environment' |
| 10 — Length | 80-150 words. Structure: subject → environment → lighting → framing → closing modifiers. Starting frame is a STILL IMAGE — do NOT include motion, emotion, performance, or action descriptions. Describe only what the camera SEES, not what the creator DOES. |
| 11 — Original creator | Describe a unique person: age range, ethnicity, hair style/color, specific clothing items, facial expression via muscle groups. The creator MUST NOT resemble any person appearing in product reference photos. Reference images are for product appearance only — never copy faces, body types, hairstyles, or outfits from them. |

---

#### Artifact 2: Shot List (`shot_list.md`)

**Video length is fixed at 15 seconds.** Apply the 3-beat structure:

| Shot | Name | Duration | Purpose |
|------|------|----------|---------|
| Shot 1 — Hook (0-3s) | Hook | 3s | Pattern interrupt — scroll-stopping opening line + immediate visual grab |
| Shot 2 — Build (3-9s) | Build | 6s | Micro-story — creator engages with product, builds context, shows why it matters |
| Shot 3 — Payoff (9-15s) | Payoff | 6s | Product truth delivered — creator reacts, demonstrates result, implicit CTA |

**Timing rule**: Shot 1 + Shot 2 + Shot 3 = 15 seconds exactly. Use explicit timestamps in shot names — explicit timing improves video model generation reliability.

**Generate 3 Shots** — Shot 1 IS the hook. No separate hook section.

Use `hookType` from `creative_direction.json` to shape Shot 1's opening line and energy.

Per-beat fields:

- **beat** — number and name (1: Hook, 2: Build, 3: Payoff)
- **dialogue** — VERBATIM with filler words, pauses (...), ALL CAPS stress, [bracketed actions]. Never clean sentences. ~2.5 words/second. **~30 words total across all 3 beats** (calibrated for 12s speaking time within a 15s video — 3s buffer ensures the avatar finishes speaking).
- **performance** — visible physical actions ONLY — things that change the image (lean, tap, nod, glance, hold up product). Ban internal states: emotional arc, vocal fry, conviction, skepticism, sincerity, breath pacing, shoulder tension. If it's not visible on camera, don't include it.
- **cameraDirection** — composition, angle, movement, frameImperfections to PRESERVE
- **productRole** — visibility and staging (never centred, never hero-lit). MUST name a specific physical interaction — e.g. 'taps reflective logo on chest', 'holds bottle up to camera', 'sets product on counter'. Vague gestures like 'hand gestures toward chest' are NOT acceptable.
- **ambientDetail** — background audio and environment realism
- **duration** — exact seconds (must sum to 15s)

### Step 3: Save All Artifacts

Save all files to `campaigns/{slug}/`:

1. `creative_direction.json` — includes `imgPrompt` field
2. `shot_list.md` — includes header, 1 hook, 3 beats (15s total), timing reconciliation

**Immediately proceed to Phase 6.** Do NOT surface any output to the user.

> **NO CHECKPOINT — DO NOT STOP**
>
> Phase 3-5 has no user checkpoint. Save all artifacts and proceed to Phase 6.

---

## Validation Checklist

### Creative Direction

- [ ] `creative_direction.json` saved with valid JSON
- [ ] `conceptName` is specific and ownable
- [ ] `emotionalJourney` has genuine A→B→C shift
- [ ] `physicalPresence` is general behavior style (no micro-actions)
- [ ] `proofMoment` defines a specific visual evidence moment
- [ ] `speechPattern` has filler words and rhythm details
- [ ] `frameImperfections` lists what to preserve
- [ ] `imgPrompt` is 80-150 words
- [ ] `imgPrompt` ends with required closing modifiers
- [ ] `imgPrompt` contains no banned words

### Shot List

- [ ] `shot_list.md` exists with 3 shots (Shot 1 — Hook, Shot 2 — Build, Shot 3 — Payoff) with explicit timestamps
- [ ] Shot 1 + Shot 2 + Shot 3 = 15s exactly
- [ ] Every shot has verbatim dialogue (~30 words total across all 3 beats)
- [ ] Performance contains visible actions ONLY — no internal states
- [ ] productRole names specific physical interaction (not vague gestures)
- [ ] Product is never centred, never hero-lit

**Next**: Phase 6 — Image Generation (4 variants)
