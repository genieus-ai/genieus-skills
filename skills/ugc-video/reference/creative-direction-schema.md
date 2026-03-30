# Creative Direction Schema

The creative direction defines the vision for a UGC video — who the creator is, how they show up, and what the video must make the audience feel. It is NOT an execution plan — those details come in Phase 4 (UGC Brief).

## JSON Structure

```json
{
  "conceptName": "2-4 words. Punchy, ownable. Not generic.",
  "conceptSummary": "2-3 sentences. Starts with 'This video lives in...' not 'The video shows...'",
  "creatorPersona": {
    "archetypeId": "ID from ugc-creator-personas.md",
    "archetypeName": "e.g. The Relatable Bestie",
    "creatorRole": "Who is this creator in this specific video? e.g. 'A skeptic who gave it a real shot'",
    "voiceTone": "How do they speak? e.g. 'Direct, a little self-deprecating, never salesy'",
    "energyLevel": "e.g. Calm and candid | High energy and reactive | Dry and deadpan"
  },
  "hookStrategy": {
    "hookType": "curiosity | relatability | controversy | surprise | proof",
    "hookRationale": "Why this hook type works for this audience and topic",
    "hookAngle": "The specific angle or tension the hook creates"
  },
  "contentAngle": {
    "narrative": "The creator's story in one sentence",
    "emotionalJourney": "e.g. Skepticism -> Surprise -> Conviction",
    "productTruth": "The one product truth this video reveals authentically",
    "ctaFeel": "What the CTA feels like — recommendation, invitation, challenge, confession"
  },
  "productionFeel": {
    "setting": "Where is this filmed? e.g. 'Creator's bathroom mirror, morning routine vibes'",
    "cameraStyle": "e.g. Intimate close-up | Steady direct-to-camera | Dynamic movement | POV | Over-the-shoulder",
    "lightingFeel": "e.g. Natural window light | Ring light glow | Golden hour outdoor",
    "productPlacement": "How does the product appear? e.g. 'Used casually, not staged or hero-lit'",
    "authenticityNotes": "What must feel imperfect or unpolished to stay UGC-native?"
  },
  "cdNote": "One line. The emotional north star. What this video must make the audience feel."
}
```

## Quality Standards

- **conceptName**: Ownable and specific. "Real Talk" or "Worth It" = reject. "The Skeptic's Switch" = keep.
- **conceptSummary**: Territory, not execution. "This video lives in..." not "The video shows..."
- **creatorRole**: Specific emotional position, not just "a user"
- **emotionalJourney**: Must be a shift (A -> B -> C), not a single state
- **productionFeel**: Must feel like something a real creator would film, not a branded shoot
- **authenticityNotes**: What makes this feel REAL — imperfections, mess, casual moments
