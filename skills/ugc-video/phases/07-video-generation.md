# Phase 7: Video Generation (Optional — Auto-fires After STOP 2)

> **CHANGED in v5.2**: Motion prompt construction is now arc-aware — the narrative arc from `creative_direction.json` informs pacing, motion intensity, and the key motion event per beat. Arc-specific pacing instructions added. Prompt template updated to include arc + CTA pattern.

**Goal**: Generate a 12-second Kling video indistinguishable from authentic creator content. Prompt must be 50-150 words focused on motion, timing, and audio cues — informed by the narrative arc.

## Input

- `creative_direction.json` — `narrativeArc`, `physicalPresence`, `speechPattern`, `emotionalJourney`, `frameImperfections`, `imgPrompt`, `productionFeel`, `ctaStrategy`
- `shot_list.md` — verbatim dialogue, `arcEmotionalState`, performance direction, `productRole`, CTA per beat
- `images/starting_frame.png` — selected variant from STOP 2

## Output

- `videos/ugc_video.mp4`

---

## Process

**Model**: `kling-v3.0-std` via WaveSpeed proxy. Use `kling-v3.0-pro` only if quality is insufficient.

### Step 1: Read Arc + CTA from Creative Direction

```python
import json
with open(f"campaigns/{slug}/creative_direction.json") as f:
    creative = json.load(f)

narrative_arc = creative.get("narrativeArc", "")
cta_pattern = creative.get("ctaStrategy", {}).get("ctaPattern", "")
cta_line = creative.get("ctaStrategy", {}).get("ctaLine", "")
emotional_journey = creative.get("contentAngleDetail", {}).get("emotionalJourney", "")
```

The narrative arc determines:
- **Motion intensity** per beat (how much the creator moves)
- **Key motion event** (the one visible action that carries the arc forward)
- **Pacing** (how quickly beats transition)

---

### Step 2: Construct Video Prompt (50-150 Words)

The starting frame provides all visual context. The prompt describes only what **changes** — motion, timing, and audio — informed by the arc.

**Arc-aware pacing guide** (apply before writing beat descriptions):

| Arc | Overall motion intensity | Key motion event | Pacing |
|---|---|---|---|
| Unexpected Convert | Low-medium — measured, deliberate | Beat 2: creator lifts product to examine it — the flip gesture | Steady; slight energy shift at Beat 2 boundary |
| Accidental Discovery | Low — relaxed, unhurried throughout | Beat 2: creator looks at product, slight head tilt, back to camera | Warm and casual; no energy peaks |
| Before/After Confession | Low-medium — candid, direct | Beat 2: creator holds product up briefly — acknowledgment, not presentation | Beat 1 slightly heavier; Beats 2-3 lighter and settled |
| The Thing Nobody Told Me | Minimal — stillness is the performance | Beat 2: brief product lift for evidence — returns to chest | Flat and deliberate throughout; pauses are intentional |
| 3-Word Review | Minimal — least motion of all arcs | Beat 1: creator holds still for 1-2s after opening verdict [key pacing instruction] | Deadpan throughout; the pause in Beat 1 is the most important timing note |

**Prompt structure:**

1. **Opening continuity** (1 sentence): *"The video begins from the provided starting frame. The creator starts speaking naturally."*
2. **Beat transitions** (3-5 sentences): Describe motion across all 3 beats using timestamps. Apply arc-aware pacing — describe 1-2 key actions per beat maximum. Do not over-specify micro-movements.
   - Beat 1 (0-3s): Arc's opening move — what the creator does to establish the emotional state
   - Beat 2 (3-8s): Arc's key motion event — the pivot or evidence moment
   - Beat 3 (8-12s): Arc's close — CTA gesture, product placement at close
3. **Dialogue** (inline): Embed verbatim dialogue from `shot_list.md` in quotes at appropriate beat timestamps. Include filler words, pauses (...), ALL CAPS stress. **Do NOT clean up the dialogue** — the filler words and pauses are the lip sync instructions.
4. **Camera direction** (1 sentence): *"Static front-facing camera, stationary, slight natural drift."*
5. **Audio cues** (1 sentence): Amateur mic quality, ambient sounds from `shot_list.md ambientDetail`. No music.
6. **CTA close** (1 sentence if needed): Name the CTA pattern to guide the final 2-3 seconds — e.g. *"Creator delivers the caption link CTA flat, minimal gesture, holds eye contact."*

**Prompt constraints:**
- Under 50 words — REJECT, add more beat detail
- 50-150 words — optimal
- Over 150 words — trim beat descriptions, keep dialogue intact
- Positive descriptors only — no 'DO NOT' rules
- Visible actions only — no internal states, vocal quality, or emotional descriptions
- Do NOT repeat visual details from starting frame (clothing, environment, lighting)
- No text overlays, captions, REC indicators, or timestamps
- Simple motion — 1-2 key actions per beat. Over-specifying degrades output quality.
- Lip sync pacing — dialogue uses `...` between phrases. Dense unbroken speech causes drift. ~2-2.5 words/second.
- **3-Word Review arc only**: include *"Creator holds completely still for 1-2 seconds after the opening line before any movement"* as an explicit timing instruction in Beat 1.

**Example prompt (Unexpected Convert arc, Raw Reviewer persona):**

```
The video begins from the provided starting frame. The creator starts speaking naturally.

Beat 1 (0-3s): Creator holds product at chest, flat expression, speaks directly to camera: "I made fun of my friend for buying this. That was four months ago."

Beat 2 (3-8s): Creator lifts product up to examine it briefly, slight pause, turns label toward camera — the energy shifts subtly. "I grabbed it because I was desperate and... I kept waiting for it to stop working. It hasn't."

Beat 3 (8-12s): Creator sets product down on surface in front of them, looks directly at camera. "I'm on my third one. Link's in my caption." Minimal gesture. Holds eye contact.

Static front-facing camera, stationary, slight natural drift. Amateur mic quality, soft ambient room sound. Creator delivers the caption link CTA flat, no extra gesture.
```

---

### Step 3: Generate Video (Image-to-Video)

**MUST use image-to-video mode.**

**CRITICAL — SYNCHRONOUS EXECUTION**: The `generate-video` command blocks until complete.

```bash
mkdir -p campaigns/{slug}/videos
```

```bash
generate-video \
  --provider wavespeed \
  --model kling-v3.0-std \
  --prompt "{video_prompt}" \
  --image campaigns/{slug}/images/starting_frame.png \
  --output campaigns/{slug}/videos/ugc_video.mp4 \
  --duration 12
```

The tool handles polling (typically 60-180 seconds, up to 6 minutes).

---

### Step 4: Handle Generation Failure

If `"status": "error"`:
- `timeout` — retry once
- `proxy_unreachable` — skip phase, campaign complete without video
- `generation_failed` — offer to retry with `kling-v3.0-pro` or complete without video

```text
AskUserQuestion:
  question: "Video generation failed: {error_message}. How to proceed?"
  options:
    1. Retry with Kling Pro
    2. Retry with same model
    3. Campaign complete without video
```

---

### Step 5: CHECKPOINT — Review Video

**MANDATORY**: Output summary before AskUserQuestion.

```text
Video Generated

Arc: {narrativeArc}
Status: {status}
Video: campaigns/{slug}/videos/ugc_video.mp4
Model: kling-v3.0-std
Mode: image-to-video
Duration: 12 seconds
Generation time: {elapsed:.1f}s
Prompt word count: {word_count} words
```

```text
AskUserQuestion:
  question: "Video generated. Does it pass the real creator test?"
  options:
    1. Yes — campaign complete
    2. Performance feels robotic — regenerate with stronger arc performance direction
    3. Arc emotional shift not reading — adjust beat pacing and regenerate
    4. Environment too polished — stronger authenticity constraints
    5. Product placement staged — adjust and regenerate
```

---

## generate-video CLI Reference (Kling)

| Flag | Value | Notes |
|---|---|---|
| `--provider` | `wavespeed` | WaveSpeed proxy |
| `--model` | `kling-v3.0-std` | Standard. Use `kling-v3.0-pro` for quality upgrade. |
| `--prompt` | Arc-aware motion description | 50-150 words, motion only, dialogue inline |
| `--image` | Path to starting frame | I2V mode — inherits aspect ratio |
| `--output` | Output `.mp4` path | |
| `--duration` | `12` | Always 12s for UGC pipeline. Valid range: 3-15. |

---

## Error Handling

| Error | Recovery |
|---|---|
| Proxy unreachable | Skip phase. Campaign complete. |
| Starting frame not found | Cannot proceed. Go back to Phase 6. |
| Rate limit exceeded | Wait 30s, retry (max 2). |
| Generation fails | Offer `kling-v3.0-pro` or complete without video. |
| Timeout (>6 min) | Retry once, then complete without video. |

## Validation Checklist

- [ ] Narrative arc read from `creative_direction.json` before prompt construction
- [ ] Arc-aware pacing guide applied — motion intensity and key motion event correct for arc
- [ ] CTA pattern and line read from `creative_direction.json.ctaStrategy`
- [ ] Video prompt is 50-150 words, motion-focused
- [ ] Prompt has beat transitions with timestamps (0-3s, 3-8s, 8-12s)
- [ ] Verbatim dialogue from shot list embedded in quotes at correct timestamps
- [ ] Dialogue NOT cleaned up — filler words and pauses preserved
- [ ] 3-Word Review arc: Beat 1 hold-still instruction included
- [ ] Positive descriptors only — no 'DO NOT' rules
- [ ] Prompt does NOT repeat visual details from starting frame
- [ ] CLI: `--provider wavespeed --model kling-v3.0-std --duration 12`
- [ ] Image-to-video mode (starting frame as first frame)
- [ ] No cinematic/studio language
- [ ] User has reviewed result

---

**Pipeline Complete**: All deliverables ready in `campaigns/{slug}/`
