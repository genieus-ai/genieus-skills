# Generation Prompt Templates

7 proven templates for different image generation styles. Each includes a template structure and an example prompt.

---

## 1. Photorealistic Scenes

Use photography terms: camera angles, lens types, lighting, and fine details.

### Template

```
A photorealistic [shot type] of [subject], [action or expression], set in
[environment]. The scene is illuminated by [lighting description], creating
a [mood] atmosphere. Captured with a [camera/lens details], emphasizing
[key textures and details]. The image should be in a [aspect ratio] format.
```

### Example Prompt

```
A photorealistic close-up portrait of an elderly Japanese ceramicist with
deep, sun-etched wrinkles and a warm, knowing smile. He is carefully
inspecting a freshly glazed tea bowl. The setting is his rustic,
sun-drenched workshop. The scene is illuminated by soft, golden hour light
streaming through a window, highlighting the fine texture of the clay.
Captured with an 85mm portrait lens, resulting in a soft, blurred background
(bokeh). The overall mood is serene and masterful. Vertical portrait
orientation.
```

**Model:** `gemini-2.5-flash-image` or `gemini-3-pro-image-preview`

---

## 2. Stylized Illustrations & Stickers

Be explicit about the style and request transparent/white backgrounds for assets.

### Template

```
A [style] sticker of a [subject], featuring [key characteristics] and a
[color palette]. The design should have [line style] and [shading style].
The background must be transparent.
```

### Example Prompt

```
A kawaii-style sticker of a happy red panda wearing a tiny bamboo hat. It's
munching on a green bamboo leaf. The design features bold, clean outlines,
simple cel-shading, and a vibrant color palette. The background must be white.
```

**Model:** `gemini-2.5-flash-image`

---

## 3. Accurate Text in Images

Gemini excels at rendering text. Be clear about the text, font style, and design. Use Gemini 3 Pro for professional assets.

### Template

```
Create a [image type] for [brand/concept] with the text "[text to render]"
in a [font style]. The design should be [style description], with a
[color scheme].
```

### Example Prompt

```
Create a modern, minimalist logo for a coffee shop called 'The Daily Grind'.
The text should be in a clean, bold, sans-serif font. The color scheme is
black and white. Put the logo in a circle. Use a coffee bean in a clever way.
```

**Model:** `gemini-3-pro-image-preview` (recommended for text accuracy)
**Config:** `aspect_ratio="1:1"`

---

## 4. Product Mockups & Commercial Photography

Perfect for clean, professional product shots for ecommerce, advertising, or branding.

### Template

```
A high-resolution, studio-lit product photograph of a [product description]
on a [background surface/description]. The lighting is a [lighting setup,
e.g., three-point softbox setup] to [lighting purpose]. The camera angle is
a [angle type] to showcase [specific feature]. Ultra-realistic, with sharp
focus on [key detail]. [Aspect ratio].
```

### Example Prompt

```
A high-resolution, studio-lit product photograph of a minimalist ceramic
coffee mug in matte black, presented on a polished concrete surface. The
lighting is a three-point softbox setup designed to create soft, diffused
highlights and eliminate harsh shadows. The camera angle is a slightly
elevated 45-degree shot to showcase its clean lines. Ultra-realistic, with
sharp focus on the steam rising from the coffee. Square image.
```

**Model:** `gemini-2.5-flash-image` or `gemini-3-pro-image-preview`

---

## 5. Minimalist & Negative Space Design

Excellent for backgrounds for websites, presentations, or marketing materials where text will be overlaid.

### Template

```
A minimalist composition featuring a single [subject] positioned in the
[bottom-right/top-left/etc.] of the frame. The background is a vast, empty
[color] canvas, creating significant negative space. Soft, subtle lighting.
[Aspect ratio].
```

### Example Prompt

```
A minimalist composition featuring a single, delicate red maple leaf
positioned in the bottom-right of the frame. The background is a vast, empty
off-white canvas, creating significant negative space for text. Soft,
diffused lighting from the top left. Square image.
```

**Model:** `gemini-2.5-flash-image`

---

## 6. Sequential Art (Comic Panel / Storyboard)

Builds on character consistency and scene description. For text accuracy and storytelling, use Gemini 3 Pro.

### Template

```
Make a 3 panel comic in a [style]. Put the character in a [type of scene].
```

### Example Prompt

```
Make a 3 panel comic in a gritty, noir art style with high-contrast black
and white inks. Put the character in a humorous scene.
```

**Model:** `gemini-3-pro-image-preview` (recommended)
**Note:** Works best with a reference image of the character provided as input.

---

## 7. Grounding with Google Search

Use Google Search to generate images based on recent or real-time information.

### Example Prompt

```
Make a simple but stylish graphic of last night's Arsenal game in the
Champion's League
```

**Model:** `gemini-3-pro-image-preview`
**Config:** `tools=[{"google_search": {}}]`
