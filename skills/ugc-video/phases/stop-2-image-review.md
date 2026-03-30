# ★ STOP 2 — Image Selection + Approval + Video Opt-In

> **NEW in v4.0**: Second and final user-facing stop. Combines the old STOP 2 (creative selection) and STOP 3 (final review + video opt-in) into one decision point. Present 4 image variants + shot list summary. User picks 1 image and decides on video generation.

## Prerequisites

- Phase 3-5 complete (creative direction, brief, shot list, imgPrompt)
- Phase 6 complete (all 4 image variants generated)

## Display Format

**MANDATORY**: You MUST (1) display ALL successful image variants using Read tool, (2) output the creative summary + shot list overview, AND (3) use AskUserQuestion. Only AFTER showing everything.

### Display All Image Variants

```python
# Display all successful variants
for r in results:
    if r["status"] == "success":
        Read(r["path"])  # Display image in chat
```

### Display Creative Summary + Shot List

Output this to chat alongside the images:

```text
Creative Package: "{conceptName}"

Concept: {conceptSummary}
Creator: {archetypeName} — {creatorRole}
Emotional journey: {emotionalJourney}

---

Shot List (15s video):
  Hook: {hookType} — "{hookLine}"
  Beat 1 (Hook): {purpose} ({duration}s)
  Beat 2 (Build): {purpose} ({duration}s)
  Beat 3 (Payoff): {purpose} ({duration}s)
  Total: 15s

---

Image Generation:
  Variants: {len(successful)}/4 succeeded
  Wall time: {total_elapsed:.1f}s
  Model: {model}
```

### Display Quality Checks

```text
Quality Checks:
  ✓/✗ Beat 1 + Beat 2 + Beat 3 = 15s?
  ✓/✗ Every beat has verbatim dialogue?
  ✓/✗ Every beat has physical performance direction?
  ✓/✗ Product never centred, never hero-lit?
  ✓/✗ imgPrompt 80-150 words with closing modifiers?
```

### Get User Decision

Use AskUserQuestion:

```text
question: "Pick your starting frame and decide on video generation."
header: "Image Selection + Approval"
options:
  1. Image 1 + generate Kling video (~60-180s)
  2. Image 2 + generate Kling video (~60-180s)
  3. Image 3 + generate Kling video (~60-180s)
  4. Image 4 + generate Kling video (~60-180s)
  5. Image 1 — campaign complete (no video)
  6. Image 2 — campaign complete (no video)
  7. Image 3 — campaign complete (no video)
  8. Image 4 — campaign complete (no video)
  9. Regenerate all 4 images
  10. Refine something — adjust creative direction or shot list
```

**Adapt options based on successful variants.** If only 2/4 succeeded, show only those.

## After Selection

### Copy Selected Image to Canonical Filename

```python
import shutil

# selected_variant = 1, 2, 3, or 4
src = f"campaigns/{slug}/images/starting_frame_{selected_variant}.png"
dst = f"campaigns/{slug}/images/starting_frame.png"
shutil.copy2(src, dst)
print(f"Copied variant {selected_variant} → starting_frame.png")
```

### Route Based on Decision

- **Options 1-4 (image + video)**: Copy selected image → immediately trigger Phase 7. No further confirmation.
- **Options 5-8 (image, no video)**: Copy selected image → campaign complete. All deliverables in `campaigns/{slug}/`.
- **Option 9 (regenerate)**: Re-run Phase 6 with same imgPrompt. Re-present STOP 2.
- **Option 10 (refine)**: Ask what to change, adjust relevant artifacts, regenerate if needed, re-present STOP 2.

## Handle Failures

| Situation | Behaviour |
|-----------|-----------|
| 3/4 variants succeeded | Show 3 images. Adjust option numbers. |
| 2/4 variants succeeded | Show 2 images. Adjust option numbers. |
| 1/4 variants succeeded | Show 1 image. Offer regenerate or proceed with this one. |
| All 4 failed | Retry once automatically. If still failing, present shot list text-only. Offer to complete without images. |

---

**Next**: Phase 7 — Video Generation (if opted in, auto-fires immediately)
