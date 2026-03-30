# Phase 3: Creator Brief Generation

**Goal**: Produce a complete creator brief — first-person script, shot list, and B-roll suggestions.

> This is the core deliverable of the skill. Everything is written in first-person creator voice: "I hold up the bottle" NOT "Creator holds up bottle."

---

## Input

From Phase 2:

- **Hook path** (cold start or warm-from-hooks): 1 hook with `hook_line`, `hook_type`, `awareness_level`, `persona`, `format` — needs full brief generation
- **Script skeleton path** (warm-from-scripts): 1 complete script with metadata — needs rewrite to first-person voice + shot list + B-roll

Product context available from Phase 1 (`campaigns/{slug}/product_context.json`) or manual inputs.

---

## Output

- Creator brief displayed inline (3 sections: Script, Shot List, B-roll)
- `campaigns/{slug}/creator_brief.md` saved to disk with YAML frontmatter

---

## Process

> **PATH RULE**: All file paths use `campaigns/{slug}/`. Before any file write, verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

---

### Step 1: Reference Tables

All tables below are inlined for direct use during generation. Do not fetch external files.

---

#### Narrative Arcs (Select Before Writing)

| Arc | Premise | Best Awareness | Compresses to 12–15s? |
|---|---|---|---|
| **Unexpected Convert** | Creator was skeptical, product changed her mind | Solution-Aware, Ready-to-Act | ✅ Strong — resistance + flip fits in 3 moves |
| **Accidental Discovery** | Creator found it by chance, not by searching | Problem-Aware, Unaware | ✅ Strong — origin story is a single sentence |
| **Before/After Confession** | Opens with worst version of problem, cuts to present | Solution-Aware | ✅ Strong — visual evidence does the heavy lifting |
| **The Thing Nobody Told Me** | Reveals something the audience almost certainly doesn't know | Unaware, Problem-Aware | ✅ Works — but hook must carry the revelation cleanly |
| **3-Word Review** | Opens with flat verdict, earns it with one piece of evidence | Ready-to-Act | ✅ Best fit for 12–15s — maximum compression |

---

#### Script Structure (3 Sections, 12–15 Seconds)

| Section | Timing | Purpose | Content Focus |
|---|---|---|---|
| **Hook** | 0–3s | Stop the scroll — pain embedded or bold claim | No product. Pain point or tension established. |
| **Bridge** | 3–9s | Pivot from pain to product | 1–2 sentences max. Creator reacts to product. Product introduced for the first time. |
| **Payoff + CTA** | 9–15s | Result + natural close | Specific result or conviction. CTA is last 2–3 seconds — creator-native only. |

**Word budget**: ~30–35 spoken words total across 12–15 seconds.

---

#### Content Angles

| Angle | Premise | Best Personas | 12–15s fit |
|---|---|---|---|
| Contrarian | Goes against category consensus | Raw Reviewer, Skeptic-Turned-Believer | ✅ |
| Specific Use Case | Hyper-niche situation the viewer recognises as themselves | Relatable Bestie, Hot Mess | ✅ |
| Reluctant Recommendation | Creator didn't want to like it — posts anyway | Skeptic-Turned-Believer, Raw Reviewer | ✅ |
| Comparison Flip | Cheap vs. expensive — cheap won | Raw Reviewer, Relatable Bestie | ✅ |
| Accidental Discovery | Found it by accident — never went back | Relatable Bestie, Hot Mess | ✅ |
| Mistake → Fix | Creator was doing something wrong — product revealed or fixed it | Quiet Authority, Raw Reviewer | ✅ |
| 3-Word Review | Opens with a stark verdict, earns it with evidence | Quiet Authority, Skeptic-Turned-Believer | ✅ Best |

---

#### Creator Personas with Linguistic Fingerprints

Apply fingerprints **literally** in dialogue — these are not vibe descriptors, they are speech patterns to reproduce.

**Relatable Bestie** (`relatable-bestie`)
- Opens with: *"Okay so—"*, *"Not to be dramatic but—"*, *"I literally—"*
- Trails off: *"...you know?"*, *"...which, same."*
- Signature words: *obsessed, genuinely, low-key, actually, literally*
- Self-interrupts: *"I've been using it for like — okay it's been three weeks — and my skin is—"*
- Softeners: *"and I'm not even exaggerating"*, *"which I didn't expect"*

**Raw Reviewer** (`raw-reviewer`)
- Verdict-first: states conclusion before explanation
- Opens with resistance: *"I'll be honest—"*, *"I wasn't going to post this—"*
- The flip: *"I didn't think this was going to be different. And then—"*
- Precision: specific numbers and timeframes — *"three weeks"* not *"a while"*
- Signals what she's not doing: *"I'm not going to oversell this"*

**Energetic Enthusiast** (`energetic-enthusiast`)
- Sentence fragments for impact: *"Wait."* / *"No."* / *"STOP."*
- Rhetorical questions: *"Why did nobody tell me about this?"*
- Repetition for emphasis: *"It's so good. Like, it's SO good."*
- Calls out viewer: *"If you haven't tried this yet — what are you doing"*

**Quiet Authority** (`quiet-authority`)
- Short declarative sentences. No filler. *"Here's what changed."* *"That's it."*
- Pauses before key claims — silence does work
- Removes friction: *"It's not complicated"*, *"You don't need much"*
- Uses "you" sparingly — when she does, it lands

**Hot Mess** (`hot-mess`)
- Self-interrupts: *"Okay so I was going to — actually no, the backstory matters."*
- Laughs at herself mid-sentence
- Hyperbole about own failure: *"I don't want to say how long it's been"*
- Accidental discovery framing: *"I only bought this because I was desperate"*

**Skeptic-Turned-Believer** (`skeptic-believer`)
- Opens with resistance: *"I genuinely rolled my eyes at this"*, *"I hate when people post about [category]"*
- Acknowledges the irony: *"I said I would never"*, *"I'm aware of how this looks"*
- Reluctant flip: *"I kept waiting for it to stop working. It hasn't."*
- Stays a little surprised at the end: *"I'm still kind of annoyed that it works"*

---

#### CTA Patterns

| Pattern | ID | Best Awareness | Example |
|---|---|---|---|
| Soft Redirect | `soft-redirect` | Unaware, Problem-aware | *"I'll put the name in the comments, just go look it up"* |
| Casual Endorsement | `casual-endorsement` | Solution-aware | *"It's like $15 and it actually works — just search for it"* |
| Urgency Whisper | `urgency-whisper` | Ready-to-act | *"They keep selling out — if it's in stock, don't wait"* |
| Don't Take My Word | `social-proof` | Skeptical, Solution-aware | *"Go read the reviews — I'm not the only one saying this"* |
| Creator Commitment | `creator-commitment` | New/cold audiences | *"I'm on my third one, that's kind of all I can tell you"* |

**Awareness-to-CTA mapping**:

| Funnel | Awareness | Recommended CTA |
|---|---|---|
| Top | Unaware | `soft-redirect` |
| Top | Problem-aware | `soft-redirect`, `casual-endorsement` |
| Mid | Solution-aware | `social-proof`, `casual-endorsement` |
| Mid | Skeptical | `social-proof`, `creator-commitment` |
| Bottom | Ready-to-act | `urgency-whisper`, `casual-endorsement` |

Default when unknown: `soft-redirect`.

**CTA anti-patterns (BANNED)**:

| Banned | Why |
|---|---|
| "Link in bio" / "Link in my profile" | Signals coordinated campaign |
| "Use code [X] for [Y]% off" | Implies affiliate or paid partner |
| "Shop now at [brand].com" | Zero organic creator phrasing |
| "Don't forget to like and subscribe" | Breaks narrative |
| "Comment [word] and I'll DM you the link" | Engagement-bait |
| Any specific URL | URLs in speech read as scripted |
| Any discount code or promo | Undermines UGC trust |
| Brand website or handle | No creator organically promotes a brand's owned channel |

---

#### Hook Types Summary

| Hook Type | Mechanism | Best Personas |
|---|---|---|
| Curiosity Gap | Information gap the brain must close | Raw Reviewer, Quiet Authority, Skeptic-Turned-Believer |
| Relatability | Viewer self-selects: *"that's me"* | Relatable Bestie, Hot Mess |
| Controversy / Hot Take | Agree/disagree response keeps viewers watching | Raw Reviewer, Skeptic-Turned-Believer, Energetic Enthusiast |
| Proof / Result | Shows the outcome first — removes "so what" objection | Energetic Enthusiast, Raw Reviewer |
| Direct Address | Command that sounds like personal advice | Quiet Authority, Raw Reviewer |

---

#### Video Formats

| Format | ID | Best For |
|---|---|---|
| Talking Head | `talking-head` | Reviews, opinions, verdicts |
| POV / Storytime | `pov-story` | Discovery arcs, transformation, emotional connection |
| Before/After Proof | `before-after` | Visible results: skincare, cleaning, fitness |
| Unboxing / First Impressions | `unboxing` | New products, premium packaging, excitement |
| Challenge / Test | `challenge` | Bold claims, comparisons, mistake-to-fix arcs |
| Get Ready With Me | `grwm` | Beauty, skincare, fitness prep, morning routines |

---

### Step 2: Determine Generation Mode

- **Hook input** (cold start or warm-from-hooks) → **Full generation mode**: build the entire script, shot list, and B-roll from the hook
- **Script skeleton input** (warm-from-scripts) → **Expansion mode**: rewrite to first-person voice, update timing to 12–15s, add shot list and B-roll

---

### Step 3: Product Truth Mining (Full Generation Mode Only)

Before writing any dialogue, extract the product's strongest raw material. Answer all 3:

1. **What is the most surprising or counterintuitive true thing about this product?**
   The claim that makes someone say *"wait, really?"* — a result, a price comparison, an ingredient, a timeframe that defies expectations.

2. **What is the most viscerally recognizable pain point?**
   Not a general category but a specific, slightly embarrassing or frustrating moment the target viewer has had and hasn't heard named out loud. More specific = better.

3. **What would make the target viewer feel like this video was made for them specifically?**
   The hyper-specific situation, niche frustration, or feeling that's common but rarely articulated.

Use the answers to select the **arc** and **angle** before writing the hook. The hook type follows from the arc/angle combination — not the other way around.

---

### Step 4: Generate Creator Script (First-Person)

#### Arc-first generation sequence:

1. Select the **narrative arc** from the 5 options in the reference table
2. Select the **content angle** from the 7 options that best fits the arc + product
3. Select the **hook type** that best delivers the arc's opening move
4. Write the hook line — must pass the 6 quality rules (under 15 words, no brand name, single tension, persona voice match, awareness match, specific not generic)
5. Write the Bridge — 1–2 sentences, product introduced, creator reacts not pitches
6. Write the Payoff + CTA — result + creator-native close using the correct CTA pattern

#### First-person voice rules:

1. **ALL directions are "I do X"** — not "Creator does X"
2. **Apply persona fingerprints literally** — the linguistic patterns in the persona table are not suggestions, they are requirements. Write the actual sentence structures, filler words, self-interruptions, and trailing patterns.
3. **Emotional intention notes in every direction**: not just what I'm doing but *how* and *why* it lands
4. **Pacing notes in at least 2 sections**: mark pauses, speed changes, and moments to let silence work
5. **Body language cues where they strengthen the direction**
6. **Product first appears in Bridge** — never in Hook
7. **Count the words** — total must be 30–35. If over, cut. Do not compress into faster speech.

#### Per-section output format:

```
**{Section} ({start}–{end}s)**
"{Dialogue — first-person, with persona fingerprints, pauses marked, word count noted}"
*What I'm doing: {first-person direction with emotional intention + pacing note}*
```

#### Full generation mode example:

```
**Hook (0–3s)**
"I've been doing this wrong for two years. Turns out that was the problem." [9 words + pause]
*What I'm doing: Flat, direct, looking at camera. No filler — the Quiet Authority doesn't warm up. I let the pause after "problem" sit for a full beat. I don't rush to explain.*

**Bridge (3–9s)**
"Stripped my barrier completely. One change. Three weeks." [8 words]
*What I'm doing: I hold up the product simply — no flourish, no presentation. I look at it briefly, then back to camera. Clinical energy. "Three weeks" is a specific claim and I say it like I'm reporting a fact.*

**Payoff + CTA (9–15s)**
"Go read the reviews — I'm not the only one saying this." [11 words]
*What I'm doing: I set the product down in front of me. Simple nod. No urgency, no smile for the camera. The confidence of ending simply is the point — I don't need to convince anyone.*
```

#### Expansion mode (warm-from-scripts):

When input is a script skeleton:
1. Update timing to 12–15s (collapse 4 sections to 3, trim word budget to 30–35)
2. Rewrite ALL stage directions to first-person with emotional intention + pacing notes
3. Apply persona fingerprints to dialogue — adjust any generic lines
4. Verify product first appears in Bridge section
5. Verify CTA matches awareness level

---

### Step 5: Generate Shot List

5–6 main shots covering the full 12–15 second runtime.

| Shot # | Section | Timing | What I'm filming | Product visible? | Notes |
|---|---|---|---|---|---|
| 1 | Hook | 0–3s | Arc's opening move (talking head, result visual, or before evidence) | No | The premise is established here — everything else earns this |
| 2 | Bridge | 3–6s | Me holding or interacting with product for the first time | Yes — in hand | React to it, don't present it. This is the discovery moment. |
| 3 | Bridge | 6–9s | Close-up of result OR my face reacting genuinely | Yes — in use or background | The emotional peak of the video lives here |
| 4 | Payoff | 9–12s | Face to camera, delivering the conviction line | Yes — holding or on surface | Energy of this shot determines whether CTA lands |
| 5 | CTA | 12–15s | Casual sign-off, product visible | Yes — in hand or surface | No performance — finishing a sentence, not closing an ad |

Optional Shot 6: **Cutaway insert** (1–2s, cut into Bridge or Payoff) — hands only, product texture, result close-up. Adds visual variety without extra setup time.

**Shot list rules:**
- All descriptions first-person
- "What I'm filming" describes what I see through my phone
- Product progression: No → In hand → In use/background → Holding or on surface
- Full 0–15s covered without gaps

---

### Step 6: Generate B-roll Suggestions

5–7 supplementary shots filmed separately and cut in during editing.

#### B-roll types:

| Type | What to film | Duration | Cut in during |
|---|---|---|---|
| Product close-up | Tight shot of texture, packaging, or label detail | 2–3s | Bridge |
| Process shot | Me using/applying/opening the product — hands only or partial view | 2–3s | Bridge |
| Result shot | The visible outcome (clear skin, clean surface, organised space) | 2–3s | Payoff |
| Lifestyle shot | My actual environment where I use this (counter, gym bag, kitchen) | 2–3s | Hook or Bridge |
| Reaction insert | Just my hands, an eye-roll, touching my face, a sigh | 1–2s | Hook |

#### Per B-roll suggestion format:

```
- **B{N}: {Type}** — {What to film, product-specific not generic}
  Duration: {X}s | Cut in during: {Section} | *Filming note: {one-line tip}*
```

**B-roll rules:**
- 5–7 suggestions total
- Cover at least 3 of the 5 B-roll types
- Each suggestion must be product-specific — *"tight shot of the serum dropper with the gold liquid catching light"* not *"close-up of product"*
- Each suggestion includes: type, specific description, duration, section, filming note

---

### Step 7: Display Results

```
## Creator Brief: {product_name}

**Arc**: {arc name} | **Angle**: {content angle}
**Persona**: {persona name} | **Format**: {format name}
**Target**: {age_range} {gender} | Pain: {pain_points[0]} | Desire: {desires[0]}
**Total length**: ~12–15 seconds | **Shots**: {N} main + {N} B-roll

---

### Script

[Full first-person script — 3 sections using per-section format from Step 4]

---

### Shot List

[Shot list table from Step 5]

---

### B-roll

[B-roll suggestions from Step 6]

---

**Next steps**:
- Turn this brief into a UGC video: `/ugc-video {url}`
- Test this script with 30 variations: `/tiktok-creative-testing {url}`
```

---

### Step 8: Save to File

Save to `campaigns/{slug}/creator_brief.md` with YAML frontmatter:

```yaml
---
product: {product_name}
url: {url or "manual input"}
generated_at: {ISO 8601 UTC}
arc: {narrative arc}
angle: {content angle}
persona: {persona name}
format: {format name}
hook_type: {hook type}
awareness_level: {awareness level}
cta_pattern: {cta pattern id}
main_shots: {count}
broll_shots: {count}
industry_category: {industry_category}
sub_category: {sub_category}
target_age: {age_range}
target_gender: {gender}
runtime_seconds: {12 or 15}
word_count: {actual spoken word count}
---
```

---

## Validation Checklist

**Script:**
- [ ] Narrative arc selected before any dialogue was written
- [ ] Content angle selected and consistent with arc
- [ ] Script has 3 sections: Hook, Bridge, Payoff + CTA
- [ ] Timing: Hook 3s + Bridge 6s + Payoff + CTA 6s = 12–15s
- [ ] Word count: 30–35 spoken words total
- [ ] ALL directions are first-person ("I" not "Creator")
- [ ] Persona fingerprints applied literally in dialogue — not just described
- [ ] Emotional intention notes in every section direction
- [ ] Pacing notes in at least 2 sections
- [ ] Product first appears in Bridge (not Hook)
- [ ] No brand voice in dialogue or CTA
- [ ] CTA pattern matches awareness level
- [ ] No banned CTA formats

**Shot list:**
- [ ] 5–6 main shots covering full 0–15s without gaps
- [ ] Product visibility progression correct (No → In hand → In use → Holding/surface)
- [ ] All descriptions first-person

**B-roll:**
- [ ] 5–7 suggestions covering at least 3 of 5 types
- [ ] Each B-roll is product-specific (not generic)
- [ ] Each includes: type, description, duration, section, filming note

**Output:**
- [ ] Metadata header includes arc + angle (new fields)
- [ ] YAML frontmatter has all fields including `arc`, `angle`, `cta_pattern`, `runtime_seconds`, `word_count`
- [ ] Dual conversion CTA present at bottom
- [ ] `creator_brief.md` saved

**Next**: Phase 4 (if applicable)
