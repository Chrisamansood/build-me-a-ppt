---
name: build-me-a-ppt
description: Use when the user wants a presentation, slide deck, pitch deck, PPT, PPTX, keynote outline, executive deck, workshop deck, or slide story from rough notes, documents, transcripts, research, or ideas. Trigger on "build me a PPT", "make slides", "turn this into a deck", "presentation", "pitch", "slide outline", or ".pptx".
---

# Build Me A PPT

Turn rough thinking into a clear slide story. Prefer editable structure over decorative noise.

## First Decide

Identify:

- Audience: executive, technical, sales, team, public
- Purpose: decide, explain, persuade, teach, update
- Length: short 5-7, standard 8-12, deep 15+
- Output: outline, slide-by-slide content, or editable .pptx file if PowerPoint tools are available
- Template: Field Notes, Blueprint, Boardroom, Bulletin, Signal, Whitepaper, Pitch, Workshop — or "you pick"
- Deck structure: Arc, Brief, Scorecard, Versus, Chronicle — or "you pick"

See [references/templates.md](references/templates.md) and [references/deck-structures.md](references/deck-structures.md). When the user says "you pick", infer from the brief and state what you picked.

Ask only for missing decisions that change the deck.

## Slide Story Rules

- One idea per slide.
- Start with the problem or tension, not background.
- Make each title a claim.
- Use diagrams for relationships, timelines, flows, tradeoffs, and architectures.
- Use bullets only when the audience needs a checklist.
- Reserve screenshots or images for proof, not decoration.

## Public Resources

- Use [references/slide-patterns.md](references/slide-patterns.md) when choosing slide types, narrative flow, or visual patterns.
- Use [references/deck-qa-checklist.md](references/deck-qa-checklist.md) before delivering a deck or slide outline.
- Use [examples/public-deck-outline.md](examples/public-deck-outline.md) when the user wants to see the expected outline style.
- If creating an editable `.pptx` with `python-pptx`, import helpers from `scripts/diagrams.py` instead of redrawing common diagrams from scratch.
- Use [references/templates.md](references/templates.md) when choosing a visual template.
- Use [references/deck-structures.md](references/deck-structures.md) when choosing a narrative structure.
- Use [references/slide-archetypes.md](references/slide-archetypes.md) when building covers, dividers, quotes, or closings.
- Use [references/genre-routing.md](references/genre-routing.md) to suggest templates by topic.

## Default Deck Shape

1. Why this matters now
2. The current problem
3. The insight or shift
4. The proposed approach
5. How it works
6. Proof, example, or scenario
7. Risks and mitigations
8. Next decision or ask

Adapt the shape to the task. Do not force eight slides when fewer will do.

## Output Format

```markdown
# Deck Title

## Narrative
<3-5 sentence storyline>

## Slides
1. <Claim title>
   - Message:
   - Visual:
   - Notes:
```

## Deck Self-Critique

Before delivering, score the draft on six axes (1-5 each). Any below 3 triggers revision.

| Axis | Question |
|------|----------|
| Position | Does this deck take a stance? |
| Hierarchy | Primary vs. secondary clear in 2 seconds per slide? |
| Specificity | Could this be any deck on any topic? |
| Restraint | Every element earning its place? |
| Variety | Consecutive slides structurally different? |
| Honest copy | All numbers real and sourced? |

Then run the 8 slop gates in [references/slop-gates.md](references/slop-gates.md).

## Quality Bar

- The deck should read like a person has an opinion.
- No "Overview" titles unless the slide is truly a table of contents.
- No five-bullet text walls.
- No generic AI imagery.
- No private templates, logos, or organization-specific branding unless the user supplies them.
- If a `.pptx` is generated, run the QA checklist and report the result.
