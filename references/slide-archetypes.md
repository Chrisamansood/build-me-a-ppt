# Public Slide Archetypes

Twelve builder-function variants for the four slide moments every deck needs at
least once: cover, section divider, quote/testimonial, and closing/ask. All
twelve accept an optional `theme=` parameter matching the templates in
[references/templates.md](templates.md); when omitted, existing default
behavior is unchanged. Pick the variant that fits the deck's tone, not the
first one that comes to mind — see the "when to pick" note under each.

## Covers

### `cover_bold_title`

Large bold title set on a plain white canvas, with a single accent-colored
rule beneath it. No imagery, no gradient — the type carries the whole slide.
Subtitle, if present, sits small and quiet under the rule.

**Pick this over its siblings when:** the deck needs to feel direct and
unadorned — most Boardroom, Whitepaper, and Blueprint decks default here.

### `cover_dark`

Full dark canvas with the title set in white, centered or left-aligned
depending on template. Reads as confident and a little dramatic; the darkness
itself is the decoration.

**Pick this over its siblings when:** opening a kickoff, vision, or pitch
moment that should feel weightier than a standard title slide.

### `cover_split`

Left half carries the title and subtitle in plain text; right half is a
tinted panel (solid or gradient block in the template's accent) with no
competing content. The split itself creates visual interest without imagery.

**Pick this over its siblings when:** the deck wants a title slide with some
color presence but isn't ready to commit to a full dark or full bold-text
treatment — a middle option for Field Notes, Bulletin, or Signal decks.

## Section Dividers

### `divider_rule`

A horizontal rule paired with a large section title, set on the same canvas
as the rest of the deck (no color block). The rule is the only separator
needed between sections.

**Pick this over its siblings when:** the deck has many short sections and
divider slides need to feel light, not like a hard stop.

### `divider_dark`

Full dark canvas, section title centered. Functions as a visual palate
cleanser — a deliberate beat of contrast between content-heavy sections.

**Pick this over its siblings when:** the deck is long (Chronicle structure)
and benefits from a hard visual break every few sections.

### `divider_tinted`

Tinted background in the template's accent, section title left-aligned. Less
severe than `divider_dark`, more present than `divider_rule`.

**Pick this over its siblings when:** sections need clear separation but the
deck's tone (e.g. Workshop, Field Notes) is warmer than a stark dark slide
would suggest.

## Quote / Testimonial

### `quote_large`

An oversized quote, centered on the slide, with attribution set small
underneath. No card, no background treatment — the words fill the space.

**Pick this over its siblings when:** the quote itself is strong enough to
need no framing, and the deck's tone (Boardroom, Whitepaper) favors restraint.

### `quote_card`

The quote sits inside a tinted card (rounded rect in the template's tint
color), visually distinct from the surrounding canvas. Attribution sits
inside or just below the card.

**Pick this over its siblings when:** the quote is one of several proof
points on the slide, or the deck's tone (Bulletin, Pitch) benefits from a
contained, poster-like treatment.

### `quote_sidebar`

A vertical accent bar runs down the left edge, with the quote set beside it
rather than centered or boxed. Reads as a marginal annotation more than a
headline statement.

**Pick this over its siblings when:** the quote is supporting evidence
alongside other content on the slide (Whitepaper, Signal) rather than the
sole focus.

## Closing / Ask

### `closing_single_ask`

A single bold ask, centered on a plain canvas — no supporting bullets, no
recap. States exactly what decision or action is being requested.

**Pick this over its siblings when:** the deck (especially a Brief-structure
deck) has one clear ask and nothing should compete with it visually.

### `closing_dark`

Full dark canvas with a provocative statement or challenge rather than a
literal ask — designed to leave a feeling, not just a to-do.

**Pick this over its siblings when:** closing a vision, kickoff, or Chronicle
deck where the goal is to land an emotional or motivational beat.

### `closing_tinted`

Tinted background, ask or statement left-aligned, often paired with a short
list of next steps or owners beneath it.

**Pick this over its siblings when:** the close needs to carry both a
statement and a small amount of follow-up detail (owners, dates) without
feeling like a text wall.

## Quick Reference

| Category | Function | Visual shape |
|----------|----------|--------------|
| Cover | `cover_bold_title` | Large bold title on white, accent rule below |
| Cover | `cover_dark` | Dark canvas, white title |
| Cover | `cover_split` | Left text, right tinted panel |
| Section Divider | `divider_rule` | Horizontal rule + large title |
| Section Divider | `divider_dark` | Full dark canvas, centered title |
| Section Divider | `divider_tinted` | Tinted background, left-aligned title |
| Quote/Testimonial | `quote_large` | Oversized centered quote |
| Quote/Testimonial | `quote_card` | Quote inside tinted card |
| Quote/Testimonial | `quote_sidebar` | Accent bar left, quote beside it |
| Closing/Ask | `closing_single_ask` | Centered bold ask |
| Closing/Ask | `closing_dark` | Dark canvas, provocative statement |
| Closing/Ask | `closing_tinted` | Tinted background, left-aligned ask |

## Anti-Repetition Note

Vary the cover, divider, and closing style within a single session — using the
same variant for every deck built for the same user in a row reads as a
template stamp, not a designed choice. See
[references/slop-gates.md](slop-gates.md), Section D, for tracking guidance.
