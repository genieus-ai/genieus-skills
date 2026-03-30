# Editing Prompt Templates

6 techniques for editing existing images. Each requires providing one or more input images alongside your text prompt.

---

## 1. Adding and Removing Elements

Provide an image and describe your change. The model matches the original image's style, lighting, and perspective.

### Template

```
Using the provided image of [subject], please [add/remove/modify] [element]
to/from the scene. Ensure the change is [description of how the change should
integrate].
```

### Example Prompt

```
Using the provided image of my cat, please add a small, knitted wizard hat
on its head. Make it look like it's sitting comfortably and matches the soft
lighting of the photo.
```

**Model:** `gemini-2.5-flash-image`

---

## 2. Inpainting (Semantic Masking)

Conversationally define a "mask" to edit a specific part of an image while leaving the rest untouched.

### Template

```
Using the provided image, change only the [specific element] to [new
element/description]. Keep everything else in the image exactly the same,
preserving the original style, lighting, and composition.
```

### Example Prompt

```
Using the provided image of a living room, change only the blue sofa to be
a vintage, brown leather chesterfield sofa. Keep the rest of the room,
including the pillows on the sofa and the lighting, unchanged.
```

**Model:** `gemini-2.5-flash-image`

---

## 3. Style Transfer

Provide an image and ask the model to recreate its content in a different artistic style.

### Template

```
Transform the provided photograph of [subject] into the artistic style of
[artist/art style]. Preserve the original composition but render it with
[description of stylistic elements].
```

### Example Prompt

```
Transform the provided photograph of a modern city street at night into the
artistic style of Vincent van Gogh's 'Starry Night'. Preserve the original
composition of buildings and cars, but render all elements with swirling,
impasto brushstrokes and a dramatic palette of deep blues and bright yellows.
```

**Model:** `gemini-2.5-flash-image`

---

## 4. Advanced Composition: Combining Multiple Images

Provide multiple images as context to create a new, composite scene. Perfect for product mockups or creative collages.

### Template

```
Create a new image by combining the elements from the provided images. Take
the [element from image 1] and place it with/on the [element from image 2].
The final image should be a [description of the final scene].
```

### Example Prompt

```
Create a professional e-commerce fashion photo. Take the blue floral dress
from the first image and let the woman from the second image wear it.
Generate a realistic, full-body shot of the woman wearing the dress, with
the lighting and shadows adjusted to match the outdoor environment.
```

**Model:** `gemini-2.5-flash-image`
**Input:** 2+ images

---

## 5. High-Fidelity Detail Preservation

To ensure critical details (like a face or logo) are preserved during an edit, describe them in great detail along with your edit request.

### Template

```
Using the provided images, place [element from image 2] onto [element from
image 1]. Ensure that the features of [element from image 1] remain
completely unchanged. The added element should [description of how the
element should integrate].
```

### Example Prompt

```
Take the first image of the woman with brown hair, blue eyes, and a neutral
expression. Add the logo from the second image onto her black t-shirt.
Ensure the woman's face and features remain completely unchanged. The logo
should look like it's naturally printed on the fabric, following the folds
of the shirt.
```

**Model:** `gemini-2.5-flash-image`
**Input:** 2 images

---

## 6. Bring Something to Life (Sketch to Photo)

Upload a rough sketch or drawing and ask the model to refine it into a finished image.

### Template

```
Turn this rough [medium] sketch of a [subject] into a [style description]
photo. Keep the [specific features] from the sketch but add [new details/materials].
```

### Example Prompt

```
Turn this rough pencil sketch of a futuristic car into a polished photo of
the finished concept car in a showroom. Keep the sleek lines and low profile
from the sketch but add metallic blue paint and neon rim lighting.
```

**Model:** `gemini-3-pro-image-preview` (recommended for complex refinement)
