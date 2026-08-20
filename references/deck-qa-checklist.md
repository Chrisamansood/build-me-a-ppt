# Public Deck QA Checklist

Run this before delivering a slide outline or generated `.pptx`.

## Story

- Every slide has one job.
- The deck starts with tension, pain, or the decision needed.
- Slide titles are claims, not topic labels.
- The final slide asks for a decision, action, or next step.
- The story still makes sense if someone reads only the titles.

## Content

- No slide has more than five bullets.
- No bullet is longer than one short sentence.
- Vague claims have been replaced with facts, examples, or explicit assumptions.
- Acronyms are expanded the first time if the audience may not know them.
- Unsupported numbers or claims are marked as assumptions.

## Design

- Every content slide has a visual role: diagram, number, contrast, timeline, proof, or decision.
- No two consecutive slides use the same visual pattern unless intentional.
- Text has enough breathing room.
- Fonts are readable at presentation distance.
- Colors have enough contrast.
- Images and screenshots are used for proof, not decoration.

## AI Texture

- Remove phrases like "unlock", "revolutionize", "game-changing", "seamless", "robust", and "leverage" unless they are quoted from a source.
- Replace "Overview" and "Key Takeaways" with specific claims.
- Avoid identical three-card layouts on multiple slides.
- Cut generic closing summaries.

## PPTX Checks

- Open the generated `.pptx` and inspect every slide.
- Check for overlapping text, clipped labels, and off-slide shapes.
- Confirm diagrams are editable shapes, not flattened screenshots, unless the user asked for images.
- Confirm any user-supplied brand assets are not distorted.
- Remove placeholders that the user did not ask to keep.

## Report Shape

```text
DECK QA:
- Story: pass / issues
- Content: pass / issues
- Design: pass / issues
- AI texture: pass / issues
- PPTX rendering: pass / not checked

FIXED:
- <item>

OPEN:
- <item needing user decision>
```
