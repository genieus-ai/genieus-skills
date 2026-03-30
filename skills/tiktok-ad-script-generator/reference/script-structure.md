# Script Structure Reference

## Overview

Each generation run produces 3 complete scripts. All 3 scripts share the same product and brief but must feel like 3 different creators with 3 distinct emotional arcs.

Scripts follow a fixed 4-section structure with strict timing. Total runtime: 26 seconds.

---

## 4-Section Template

| Section  | Duration | Purpose                            | Content Focus                                                                 |
|----------|----------|------------------------------------|-------------------------------------------------------------------------------|
| Hook     | 0–3s     | Pattern interrupt — stop the scroll | Information gap, emotional trigger, or bold claim                             |
| Problem  | 3–11s    | Relatable pain point               | Expand ONE pain point into a micro-story. Creator has lived this.             |
| Solution | 11–21s   | Product as natural resolution      | Creator's discovery moment. Product solves the problem naturally, not as a pitch. |
| CTA      | 21–26s   | Clear next action with urgency     | Creator-native close. No "link in bio." Feels like advice, not advertising.   |

---

## Per-Section Format

Each section uses exactly 3 elements in this order:

```
**{Section} ({start}–{end}s)**
"{Dialogue — verbatim creator speech with filler words, natural pauses}"
{Stage direction — one line, visible action only}
```

### Example

```
**Hook (0–3s)**
"Okay I was NOT expecting this to actually work."
Creator stares at camera, slight disbelief, holds nothing yet.

**Problem (3–11s)**
"Like I've tried everything for [pain point] — and every single time I think I found something, it just... doesn't. You know that thing where you've kind of just accepted it's never gonna get better? That was me."
Creator gestures vaguely, shakes head, looks slightly defeated.

**Solution (11–21s)**
"And then my friend sent me [Product Name] and honestly I almost didn't try it, but I'm so glad I did. Like, the difference was actually insane."
Creator holds up product, looks at it, genuine reaction — not staged.

**CTA (21–26s)**
"If you've been dealing with the same thing, just look it up. Seriously, I'll put the name in the comments."
Creator points down, casual sign-off, product still visible.
```

---

## Dialogue Rules

1. **Word rate:** ~2.5 words per second. Match this across all sections.
2. **Total budget:** ~65 words across 26 seconds (~50 words spoken + natural pauses built in).
3. **Hook dialogue:** 1–2 sentences max. Must pass the "scroll-stop" test — a viewer mid-scroll must feel compelled to stop.
4. **Problem dialogue:** Expand ONE pain point only. Do not list multiple. Make it a mini-story the viewer recognizes from their own life.
5. **Solution dialogue:** The product name appears here for the first time. Creator reacts to the product, does not pitch it. Use "And then I tried..." framing, not "This product features..." framing.
6. **CTA dialogue:** No brand voice. No "link in bio", "use code", "shop now". Instead use: "search for it", "I'll put the name in the comments", "just look it up, trust me".
7. **Persona voice:** Each script's dialogue must match the assigned persona's voice — filler words, energy level, and speech pattern must be consistent with the persona profile.

---

## Stage Direction Rules

1. **One line per section** — no multi-line stage directions.
2. **Visible actions only.** Describe what the camera sees, not internal states. Write "Creator holds up product" not "Creator feels excited about the product."
3. **Product placement:** The product appears in stage directions for Solution and CTA sections only. It must not appear in Hook or Problem stage directions.
4. **No production notes.** No camera angles, lighting notes, or frame composition. That is the UGC skill's responsibility, not this skill's.

---

## Script Metadata Header

Each script is preceded by a metadata block immediately above the section content:

```
## Script {N}: "{Title}" ({Hook Type} × {Persona})
Funnel: {Top/Mid/Bottom} · Awareness: {level} · Format: {format name}
```

### Fields

- **N:** Script number (1, 2, or 3)
- **Title:** Short descriptive title for the script angle (not the product name)
- **Hook Type:** Hook type name from `hook-types.md` (e.g., Bold Claim, Emotional Trigger)
- **Persona:** Persona name from `creator-personas-lite.md` (e.g., Relatable Millennial, Expert Minimalist)
- **Funnel:** Top / Mid / Bottom — where this script targets in the funnel
- **Awareness level:** Problem Unaware / Problem Aware / Solution Aware / Product Aware
- **Format name:** Format from `video-formats-lite.md` (e.g., Storytime, Reaction, Tutorial)

### Example

```
## Script 1: "Gave Up, Then Didn't" (Emotional Trigger × Relatable Millennial)
Funnel: Top · Awareness: Problem Unaware · Format: Storytime
```

---

## Quality Rules (Script Set Level)

The 3 scripts are evaluated as a set, not individually.

1. **3 distinct creators.** The 3 scripts must feel like 3 different people with 3 different approaches to the same product. If they read like the same script reworded, the set fails.
2. **3 distinct emotional arcs:**
   - Script 1 — Discovery arc (creator encounters the product for the first time)
   - Script 2 — Proof arc (creator demonstrates or confirms a result)
   - Script 3 — Urgency arc (creator conveys limited time, regret avoidance, or social proof pressure)
3. **Product integration.** The product must feel like a natural part of the creator's life, not a sponsored placement dropped into an otherwise unrelated story.
4. **All hook-level dialogue rules apply.** Product-specific language, platform-native phrasing, no brand voice, no duplicate hooks across the 3 scripts.
