# Phase 2: Hook Selection

**Goal**: Select or generate 3 hooks to expand into full scripts — one per funnel level (top, mid, bottom).

## Input

From Phase 1 (URL mode), manual inputs, or existing campaign data.

## Output

3 hooks held in memory (not saved to file), ready for Phase 3.

---

## Process

> **PATH RULE**: All file paths use `campaigns/{slug}/`. Before any file read, verify you are in the directory that contains the `campaigns/` folder — run `ls campaigns/` to confirm. If it fails, you are in the wrong directory.

### Step 1: Detect Warm Start

Check if `campaigns/{slug}/hooks.md` exists.

```
ls campaigns/{slug}/hooks.md
```

- If the file **exists** → warm start path (Step 2a)
- If the file **does not exist** → cold start path (Step 2b)

---

### Step 2a: Warm Start — Pick from Existing Hooks

**Read** `campaigns/{slug}/hooks.md`.

**Present the hooks to the user** via AskUserQuestion, grouped by hook type exactly as they appear in `hooks.md`. Ask the user to pick 3 — one from each funnel level.

```text
AskUserQuestion(
  question: "I found existing hooks from a prior /tiktok-hook-generator run. Please pick 3 hooks — one per funnel level — to expand into full scripts.",
  context: |
    Hooks are grouped below by type. For best funnel coverage, pick:
      • 1 hook from Curiosity Gap or Relatability (top funnel — unaware/problem-aware)
      • 1 hook from Controversy / Hot Take or Proof / Result (mid funnel — solution-aware)
      • 1 hook from Direct Address or Proof / Result (bottom funnel — ready-to-act)

    [Paste full contents of hooks.md here, preserving groups and numbering]

  options:
    1. "I'll pick — here are my 3 choices: [Hook #X], [Hook #Y], [Hook #Z]"
    2. "Auto-select the 3 most diverse hooks for me"
)
```

If the user picks option 1, accept their 3 choices and hold them in memory.

If the user picks option 2, apply the **auto-selection algorithm**:

1. Pick one hook from the **Curiosity Gap** or **Relatability** group (top funnel — unaware/problem-aware audience)
2. Pick one hook from the **Controversy / Hot Take** or **Proof / Result** group (mid funnel — solution-aware audience)
3. Pick one hook from the **Direct Address** or **Proof / Result** group (bottom funnel — ready-to-act audience)
4. Across the 3 picks, maximize persona variety — avoid selecting two hooks written for the same creator persona

Hold the 3 selected hooks in memory with this structure for each:

```
hook_line: <the hook text>
hook_type: <curiosity | relatability | controversy | proof | direct>
awareness_level: <Unaware | Problem-Aware | Solution-Aware | Ready-to-Act>
persona: <persona ID>
funnel_level: <top | mid | bottom>
```

★ **STOP** — Confirm hook selection with the user before proceeding to Phase 3.

```text
AskUserQuestion(
  question: "Here are the 3 hooks I'll expand into full scripts. Confirm or swap any before I continue.",
  context: |
    Hook 1 (Top Funnel): {hook_line_1}
    Hook 2 (Mid Funnel): {hook_line_2}
    Hook 3 (Bottom Funnel): {hook_line_3}
  options:
    1. "Confirmed — generate the 3 scripts"
    2. "Swap one — here's the replacement: ..."
)
```

Accept any swaps, update the in-memory hooks, then proceed to Phase 3.

---

### Step 2b: Cold Start — Generate 3 Hooks Internally

No prior hooks file exists. Generate 3 hooks internally, targeting different funnel levels.

**Funnel coverage requirements:**

| Hook | Funnel | Hook Type Pool | Awareness Target |
|------|--------|----------------|-----------------|
| Hook 1 | Top | Curiosity Gap, Relatability | Unaware or Problem-Aware |
| Hook 2 | Mid | Controversy / Hot Take, Proof / Result | Solution-Aware |
| Hook 3 | Bottom | Direct Address, Proof / Result | Ready-to-Act |

---

#### Inline Reference: Hook Types

| ID | Pattern | Best Personas |
|----|---------|--------------|
| `curiosity` | "I can't believe [surprising thing]..." | Raw Reviewer, Quiet Authority |
| `relatability` | "If you [shared experience], you need to hear this" | Relatable Bestie, Hot Mess |
| `controversy` | "Unpopular opinion: [bold statement]" | Raw Reviewer, Energetic Enthusiast |
| `proof` | "[Show the result first] — here's how" | Energetic Enthusiast |
| `direct` | "You need to stop [doing X] and try this instead" | Quiet Authority, Raw Reviewer |

**Awareness × Hook Type:**

| Awareness Level | Strongest Hook Types |
|----------------|---------------------|
| Unaware | Curiosity Gap, Relatability |
| Problem-Aware | Relatability, Curiosity Gap, Controversy |
| Solution-Aware | Proof / Result, Controversy, Direct Address |
| Ready-to-Act | Direct Address, Proof / Result |

---

#### Inline Reference: Creator Personas

| Persona | ID | Voice | Best For |
|---------|-----|-------|----------|
| The Relatable Bestie | `relatable-bestie` | Warm, casual, "omg literally" | Lifestyle, beauty, everyday, affordable |
| The Raw Reviewer | `raw-reviewer` | Honest, direct, slightly skeptical | Products with claims, supplements, tech, skincare |
| The Energetic Enthusiast | `energetic-enthusiast` | Hyped, excitable, caps-energy | Fitness, food, experiences, visual wow factor |
| The Quiet Authority | `quiet-authority` | Measured, knowledgeable, no hype | Wellness, professional tools, parenting, finance |
| The Hot Mess | `hot-mess` | Self-deprecating, funny, chaotic | Parenting, cleaning, meal kits, life hacks |

**Persona selection by product category:**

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

---

#### Inline Reference: Video Formats

| Format | ID | Best For |
|--------|-----|----------|
| Talking Head | `talking-head` | Reviews, opinions, recommendations |
| Get Ready With Me | `grwm` | Beauty, skincare, fitness prep, morning routines |
| POV / Storytime | `pov-story` | Discovery stories, transformation, emotional connection |
| Before/After Proof | `before-after` | Skincare, cleaning, fitness, anything with visible results |
| Unboxing / First Impressions | `unboxing` | New products, subscription boxes, premium packaging |
| Challenge / Test | `challenge` | Products with bold claims, durability, performance |

**Format selection by goal:**

| Goal | Recommended Format |
|------|-------------------|
| Build trust quickly | Talking Head |
| Show in daily life | GRWM |
| Emotional connection | POV / Storytime |
| Prove results | Before/After Proof |
| Generate excitement | Unboxing |
| Validate claims | Challenge / Test |

---

#### Hook Quality Rules (apply to all 3 generated hooks)

1. **Product-specific** — reference the actual product, category, or pain point; never generic filler
2. **Platform-native language** — casual, direct, conversational; no marketing copy or brand voice
3. **No brand voice** — hooks speak as a real creator, not as the brand
4. **Scroll-stop in 2 seconds** — the hook must land its core tension or surprise within the first sentence
5. **Vary the energy** — across the 3 hooks, mix at least 2 different emotional registers (e.g., calm + hyped, skeptical + warm)
6. **No duplicates** — each hook must use a distinct type, persona, and opening structure

---

#### Output Format for Each Generated Hook

```
hook_line: <the hook text>
hook_type: <curiosity | relatability | controversy | proof | direct>
awareness_level: <Unaware | Problem-Aware | Solution-Aware | Ready-to-Act>
persona: <persona ID>
format: <format ID>
funnel_level: <top | mid | bottom>
```

Generate all 3 hooks, verify funnel coverage (top / mid / bottom each represented), then **proceed directly to Phase 3 — no user STOP in cold start**.

---

## Validation Checklist

- [ ] `campaigns/{slug}/` existence verified before attempting to read `hooks.md`
- [ ] Warm start: `hooks.md` read and presented to user grouped by hook type
- [ ] Warm start: AskUserQuestion includes auto-select option
- [ ] Warm start: STOP present — user confirms (or swaps) the 3 hooks before Phase 3
- [ ] Cold start: exactly 3 hooks generated — one per funnel level (top, mid, bottom)
- [ ] Cold start: hook types drawn from the correct pool for each funnel level
- [ ] Cold start: persona variety across the 3 hooks (no two hooks share the same persona)
- [ ] Cold start: all 6 quality rules applied
- [ ] Cold start: no STOP — proceeds directly to Phase 3
- [ ] All 3 hooks held in memory with `hook_line`, `hook_type`, `awareness_level`, `persona`, `format`, `funnel_level`

**Next**: Phase 3 — Script Generation
