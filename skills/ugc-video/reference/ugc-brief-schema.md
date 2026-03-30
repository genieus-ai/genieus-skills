# UGC Brief Schema

The UGC brief translates creative direction into actionable production parameters. It defines the 3-tuple combination (Creator Persona x Video Format x Hook Structure) plus production details.

## JSON Structure

```json
{
  "selected_brief": {
    "name": "Brief name (e.g. 'The Honest Confession')",
    "creatorPersona": "ID from ugc-creator-personas.md",
    "videoFormat": "ID from ugc-formats.md",
    "hookStructure": "ID from hook-structures.md",
    "videoLength": 30,
    "keyMessage": "The single thing the audience should believe after watching",
    "productReveal": "How and when the product appears",
    "ctaDirection": "What the CTA asks the audience to do or feel",
    "score": 0,
    "criteria_scores": {
      "UGC_AUTHENTICITY": 0,
      "HOOK_STRENGTH": 0,
      "PRODUCT_FIT": 0,
      "AUDIENCE_RESONANCE": 0,
      "EXECUTIONAL_EASE": 0
    },
    "pitch": "One sentence on why this brief works",
    "selection_method": "ai_ranked | manual"
  },
  "creative_direction_ref": {
    "conceptName": "",
    "creatorRole": "",
    "emotionalJourney": "",
    "productTruth": "",
    "cdNote": ""
  },
  "topic_ref": {
    "title": "",
    "hook": "",
    "cluster": "",
    "score": 0
  }
}
```

## Video Length Options

| Length | Best for | Note |
|-------|---------|------|
| 12s | **Default UGC pipeline output** | Single Kling clip covers full 3-beat structure (Hook → Build → Payoff) |
| 30s | Extended storytelling | Requires 2 sequential Kling clips |
| 45s | Detailed reviews | Requires multi-clip stitching |
| 60s | Deep dives, tutorials | Requires multi-clip stitching |

**Kling v3.0**: Supports 3-15 seconds per generation. The UGC pipeline generates a single 12s clip (optimised for lip sync reliability).
