# Veo Prompt Guide

Master prompt writing for Veo video generation.

## Safety Filters

Veo applies safety filters to ensure generated videos don't contain offensive content. Prompts that violate [terms and guidelines](https://ai.google.dev/gemini-api/docs/usage-policies#abuse-monitoring) are blocked.

## Prompt Writing Basics

Good prompts are descriptive and clear. Identify your core idea, refine with keywords and modifiers, and incorporate video-specific terminology.

### Essential Elements

| Element | Description | Example |
|---------|-------------|---------|
| **Subject** | Object, person, animal, or scenery | *cityscape*, *puppies*, *vehicles* |
| **Action** | What the subject is doing | *walking*, *running*, *turning their head* |
| **Style** | Creative direction keywords | *sci-fi*, *film noir*, *cartoon* |

### Optional Elements

| Element | Description | Example |
|---------|-------------|---------|
| **Camera positioning** | Camera location and movement | *aerial view*, *dolly shot*, *worms eye* |
| **Composition** | How the shot is framed | *wide shot*, *close-up*, *two-shot* |
| **Focus & lens** | Visual effects via lens language | *shallow focus*, *macro lens*, *wide-angle* |
| **Ambiance** | Color and light mood | *blue tones*, *night*, *warm tones* |

### Tips

- **Use descriptive language**: Adjectives and adverbs paint a clearer picture
- **Enhance facial details**: Use *portrait* to focus on face details
- For comprehensive strategies, see [Introduction to prompt design](https://ai.google.dev/gemini-api/docs/prompting-intro)

---

## Prompting for Audio

Veo 3+ natively generates synchronized audio from prompt cues.

| Cue Type | Technique | Example |
|----------|-----------|---------|
| **Dialogue** | Use quotes for specific speech | *"This must be the key," he murmured.* |
| **Sound Effects** | Explicitly describe sounds | *tires screeching loudly, engine roaring* |
| **Ambient Noise** | Describe the environment's soundscape | *A faint, eerie hum resonates in the background.* |

More detail in audio cues produces richer soundtracks.

---

## Negative Prompts

Specify elements you *don't* want in the video using the `negativePrompt` parameter.

- **Don't** use instructive language like "no" or "don't" (e.g., ~~"No walls"~~)
- **Do** describe what you don't want to see (e.g., `"wall, frame"`)

---

## Prompt Elements Reference

### Subject and Context

Specify the main focus (subject) and the background or environment (context).

> "An architectural rendering of a white concrete apartment building with flowing organic shapes, seamlessly blending with lush greenery and futuristic elements"

### Action

Specify what the subject is doing.

> "A wide shot of a woman walking along the beach, looking content and relaxed towards the horizon at sunset."

### Style

Add keywords to steer toward a specific aesthetic.

> "Film noir style, man and woman walk on the street, mystery, cinematic, black and white."

### Camera Motion and Composition

Specify how the camera moves and how the shot is framed.

> "A POV shot from a vintage car driving in the rain, Canada at night, cinematic."

> "Extreme close-up of an eye with city reflected in it."

### Ambiance

Color palettes and lighting influence the mood.

> "A close-up of a girl holding adorable golden retriever puppy in the park, sunlight."

> "Cinematic close-up shot of a sad woman riding a bus in the rain, cool blue tones, sad mood."

---

## Aspect Ratios

| Orientation | Value | Best For |
|-------------|-------|----------|
| Widescreen | `"16:9"` | Cinematic, landscape scenes |
| Portrait | `"9:16"` | Mobile-first, social media vertical content |
