# build-me-a-ppt

A public AI skill for turning rough notes, research, transcripts, and ideas into clear slide stories or editable deck plans.

## Install

Copy this folder into your agent skills directory, for example:

```bash
cp -R build-me-a-ppt ~/.codex/skills/build-me-a-ppt
```

Other agent runtimes that support `SKILL.md` can install the folder in their equivalent skills directory.

## Use

Ask your assistant to use `build-me-a-ppt` when you need a deck outline, slide-by-slide story, or a presentation workflow.

Example:

```text
Use build-me-a-ppt to turn these meeting notes into a 10-slide executive deck.
```

## Contents

- `SKILL.md`: the standalone skill.
- `references/`: public deck structures, slide patterns, templates, archetypes, routing, QA, and slop gates.
- `examples/public-deck-outline.md`: sample deck-outline format.
- `scripts/`: reusable helpers for editable deck diagrams and templates.
- `LICENSE`: MIT license.
