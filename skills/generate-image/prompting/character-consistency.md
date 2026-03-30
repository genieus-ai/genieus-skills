# Character Consistency: 360-Degree View

Generate consistent multi-angle views of a character by iteratively prompting for different angles.

## Technique

For best results:
1. Include previously generated images in subsequent prompts to maintain consistency
2. For complex poses, include a reference image of the desired pose
3. Use the same model across all turns

## Template

```
A studio portrait of [person] against [background], [looking forward/in profile looking right/etc.]
```

## Example Workflow

### Step 1: Generate front view

```
A studio portrait of this man against white, looking forward
```

### Step 2: Generate profile (include step 1 output as reference)

```
A studio portrait of this man against white, in profile looking right
```

### Step 3: Generate three-quarter view (include previous outputs)

```
A studio portrait of this man against white, three-quarter view looking left
```

## CLI Usage for Character Consistency

Pass previously generated images as references to maintain consistency:

```bash
# Step 1: Generate front view
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "A studio portrait of this man against white, looking forward" \
  --output character_front.png \
  --references original_reference.png

# Step 2: Generate profile (include step 1 output as reference)
generate-image \
  --provider google \
  --model gemini-3-pro-image-preview \
  --prompt "A studio portrait of this man against white, in profile looking right" \
  --output character_profile.png \
  --references original_reference.png \
  --references character_front.png
```

## Tips

- Use `gemini-3-pro-image-preview` for best consistency across angles
- Keep the background simple (white, grey) to focus consistency on the character
- Describe distinguishing features explicitly to help maintain them across views
- For multi-turn character work, use previous outputs as `--references` to maintain context across generations
