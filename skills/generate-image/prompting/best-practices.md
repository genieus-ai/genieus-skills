# Prompting Best Practices (Expanded)

Mastering image generation starts with one fundamental principle:

> **Describe the scene, don't just list keywords.**
> The model's core strength is its deep language understanding. A narrative,
> descriptive paragraph will almost always produce a better, more coherent image
> than a list of disconnected words.

## Strategies

### 1. Be Hyper-Specific

The more detail you provide, the more control you have.

**Instead of:** "fantasy armor"
**Say:** "ornate elven plate armor, etched with silver leaf patterns, with a high collar and pauldrons shaped like falcon wings."

### 2. Provide Context and Intent

Explain the *purpose* of the image. The model's understanding of context will influence the final output.

**Instead of:** "Create a logo"
**Say:** "Create a logo for a high-end, minimalist skincare brand"

### 3. Iterate and Refine

Don't expect a perfect image on the first try. Use the conversational nature of the model to make small changes:

- "That's great, but can you make the lighting a bit warmer?"
- "Keep everything the same, but change the character's expression to be more serious."

### 4. Use Step-by-Step Instructions

For complex scenes with many elements, break your prompt into steps:

"First, create a background of a serene, misty forest at dawn. Then, in the foreground, add a moss-covered ancient stone altar. Finally, place a single, glowing sword on top of the altar."

### 5. Use "Semantic Negative Prompts"

Instead of saying "no cars," describe the desired scene positively:

**Instead of:** "a street with no cars"
**Say:** "an empty, deserted street with no signs of traffic"

### 6. Control the Camera

Use photographic and cinematic language to control the composition:

| Term | Effect |
|------|--------|
| `wide-angle shot` | Shows more of the scene, expansive feel |
| `macro shot` | Extreme close-up, fine detail |
| `low-angle perspective` | Looking up at subject, imposing feel |
| `bird's eye view` | Looking down from above |
| `85mm portrait lens` | Soft background blur (bokeh), flattering for faces |
| `35mm documentary style` | Natural, journalistic look |
| `golden hour lighting` | Warm, soft directional light |
| `three-point softbox setup` | Professional studio lighting |
| `high-contrast black and white` | Dramatic noir aesthetic |

## Model-Specific Tips

### For Gemini 3 Pro Image Preview

- The model uses **Thinking** automatically — it reasons through complex prompts
- Supports **Google Search grounding** for real-time information
- Can render **legible, stylized text** in images
- Best for **professional asset production** and complex multi-step instructions

### For Gemini 2.5 Flash Image

- Optimized for **speed and volume**
- Best with **up to 3 input images**
- Good for **rapid iteration** and prototyping
- 1024px output resolution
