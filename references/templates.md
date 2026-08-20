# Public Deck Templates

These templates are used via `theme="template-name"` on the builder functions in
`scripts/diagrams.py` (and the archetype functions in
[references/slide-archetypes.md](slide-archetypes.md)). When no template is
specified, existing default behavior is unchanged — nothing about this feature
is required. Each template's palette is computed by `scripts/templates.py` from
a brand-neutral default set defined in that file, not tied to any organization,
client, or house style. Pass the `Key` value below as the `theme=` argument.

## Field Notes

- **Key (`theme=`):** `field-notes`
- **Feel:** Editorial serif, warm paper tone, one restrained accent.
- **Palette approach:** Warm neutral canvas with a single muted amber/brown accent family; text sits on a paper-like off-white rather than pure white.
- **Best for:** Narrative and story decks — case studies, culture pieces, retrospectives, anything told through anecdote.
- **Decorative treatment:** Warm-paper texture cues; restrained rules and dividers rather than bold blocks of color.

## Blueprint

- **Key (`theme=`):** `blueprint`
- **Feel:** Modern-minimal, cool neutrals, grid-forward, mono data labels.
- **Palette approach:** Cool blue accent family on a near-white or light-slate canvas; built for structure and precision, not warmth.
- **Best for:** SaaS, developer, and infrastructure decks — architecture reviews, migration plans, technical roadmaps.
- **Decorative treatment:** Visible grid lines and structural framing; labels read like schematic annotations.

## Boardroom

- **Key (`theme=`):** `boardroom`
- **Feel:** Stark, high-contrast, minimal color, big confident numbers.
- **Palette approach:** Near-monochrome — black, white, and grays — with color used only where it earns attention.
- **Best for:** Executive and decision decks — go/no-go calls, budget asks, board-level recommendations.
- **Decorative treatment:** Almost no ornamentation; whitespace and contrast do the work instead of color or texture.

## Bulletin

- **Key (`theme=`):** `bulletin`
- **Feel:** Bold display type, one saturated accent, poster-style dividers.
- **Palette approach:** A single saturated warm accent (red/orange family) against clean white, used deliberately and sparingly for punch.
- **Best for:** Kickoff and vision decks — launches, rallying moments, "here's where we're headed" sessions.
- **Decorative treatment:** Poster-style section dividers and oversized type; treat dividers as moments, not filler.

## Signal

- **Key (`theme=`):** `signal`
- **Feel:** Data-led, chart-forward.
- **Palette approach:** Clean, high-legibility series colors optimized for charts and small multiples over a plain canvas.
- **Best for:** Metrics reviews and board updates — anything where the chart is the argument.
- **Decorative treatment:** Minimal decoration outside the data; charts and stat cards carry the slide, not illustration.

## Whitepaper

- **Key (`theme=`):** `whitepaper`
- **Feel:** Research-led, footnoted, narrow text column with wide margin for callouts.
- **Palette approach:** Muted, academic-leaning blues on a soft off-white canvas; built to feel considered rather than promotional.
- **Best for:** Research findings, policy decks, thought leadership — content that needs to read as evidenced, not pitched.
- **Decorative treatment:** Footnote conventions and margin callouts instead of graphics; the wide margin is a citation and annotation zone, not empty space.

## Pitch

- **Key (`theme=`):** `pitch`
- **Feel:** Investor pitch-deck shape, bold numbers, minimal copy, one stat per slide.
- **Palette approach:** A confident violet/indigo accent family on white, tuned for punchy single-stat slides rather than dense text.
- **Best for:** Funding pitches, business cases, strategic proposals — moments where belief and momentum matter as much as detail.
- **Decorative treatment:** Large numerals and short claims; avoid multi-point slides that dilute the single stat per slide.

## Workshop

- **Key (`theme=`):** `workshop`
- **Feel:** Facilitation-ready, generous whitespace, "fill this in" placeholder zones, interlude/break slides.
- **Palette approach:** Warm, approachable accent pair (amber/green) on a soft cream canvas, designed to feel collaborative rather than corporate.
- **Best for:** Training, workshops, and facilitated sessions — anything where the audience writes on the deck, not just reads it.
- **Decorative treatment:** Explicit placeholder zones and interlude/break slides built into the flow, signaling "pause and participate" rather than "keep presenting."

## Quick Reference

| Template | Key (for `theme=`) | Feel | Best for |
|----------|---------------------|------|----------|
| Field Notes | `field-notes` | Editorial serif, warm paper tone, one restrained accent | Narrative/story decks |
| Blueprint | `blueprint` | Modern-minimal, cool neutrals, grid-forward, mono data labels | SaaS/dev/infra decks |
| Boardroom | `boardroom` | Stark, high-contrast, minimal color, big confident numbers | Executive/decision decks |
| Bulletin | `bulletin` | Bold display type, one saturated accent, poster-style dividers | Kickoff/vision decks |
| Signal | `signal` | Data-led, chart-forward | Metrics reviews, board updates |
| Whitepaper | `whitepaper` | Research-led, footnoted, narrow text column with wide margin for callouts | Research findings, policy decks, thought leadership |
| Pitch | `pitch` | Investor pitch-deck shape, bold numbers, minimal copy, one stat per slide | Funding pitches, business cases, strategic proposals |
| Workshop | `workshop` | Facilitation-ready, generous whitespace, "fill this in" placeholder zones, interlude/break slides | Training, workshops, facilitated sessions |

## Choosing a Template

- If the brief signals a genre clearly, see [references/genre-routing.md](genre-routing.md) for suggested templates.
- If the brief is ambiguous, offer 2-3 templates from different genres and ask which fits, rather than guessing.
- If the user gives no signal at all, do not apply a template — leave the deck unthemed and use existing default behavior.
