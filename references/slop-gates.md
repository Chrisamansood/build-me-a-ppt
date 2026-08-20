# Public Anti-Slop Gates

All checks in this reference are manual, LLM-judgment checks performed while
reviewing the outline or generated deck. Nothing here is enforced by a script
— apply these gates yourself before delivering a deck, the same way you'd
apply [references/deck-qa-checklist.md](deck-qa-checklist.md).

## Section A: Deck Self-Critique (6-Axis, 1-5 Each)

Before delivering, score the whole deck against these six axes:

| # | Axis | What you're scoring |
|---|------|----------------------|
| 1 | Position | Does this deck take a stance, or just describe a topic? |
| 2 | Hierarchy | Can a reader tell primary vs. secondary content in 2 seconds per slide? |
| 3 | Specificity | Could this be any deck on any topic, or does it look like this brief? |
| 4 | Restraint | Is every element earning its place? |
| 5 | Variety | Do consecutive slides feel structurally different? |
| 6 | Honest copy | Are all numbers real and sourced? |

Any axis below 3 triggers revision — go back and fix before delivering, not
after. Record the result in this shorthand:

```text
Deck critique: P4 H5 S4 R5 V4 C5
```

## Section B: No Fabricated Metrics

If a stat, percentage, or figure isn't supplied by the user or drawn from a
sourced document, do not invent one. Choose one of:

1. **Placeholder** — mark it clearly, e.g. `[X%, confirm with user]`, so it's
   obviously not a real number when reviewed.
2. **Restructure** — rewrite the slide to make the point without a number at
   all (e.g. a qualitative claim instead of a fake precision figure).
3. **Ask the user** — surface the gap directly: "I don't have a real number
   for this claim — do you have one, or should I cut it?"

Never present a plausible-sounding invented number as if it were real.

## Section C: Palette Lock

Once a template is selected for a deck, every color used on every slide must
come from that template's palette in `scripts/templates.py` — accent,
accent2, gradient, tint, series, canvas, text, muted, and caption roles
only. Do not introduce a color outside that palette mid-deck, even for a
single highlight. If a slide seems to need a color the palette doesn't
have, that's a signal to reconsider the slide, not to reach outside the
palette.

## Section D: Structural Fingerprint Tracking

If you build more than one deck for the same user in a session (or in close
succession), vary:

- Cover style (`cover_bold_title` / `cover_dark` / `cover_split`)
- Divider style (`divider_rule` / `divider_dark` / `divider_tinted`)
- Closing style (`closing_single_ask` / `closing_dark` / `closing_tinted`)
- Content layout mix (don't reuse the same sequence of slide types in the
  same order across decks)

Repeating the exact same archetype choices deck after deck reads as a
template stamp rather than a considered design decision for that brief.

## Section E: Banned Opening Patterns

Do not open a deck with any of the following unless the user explicitly
asked for it:

| Pattern | Why it's banned |
|---------|------------------|
| Agenda slide | Delays the point; readers can infer structure from titles. |
| Definition opener ("What is X?") | Reads as a textbook, not a position. |
| Company-overview opener | Background before tension is a stalling pattern. |
| "Today we will discuss" | States intent instead of making a claim. |
| Logo-heavy About Us | Decoration standing in for substance. |

## Section F: Typography Discipline

- Maximum 2 font families per deck.
- Title and body text must have clear weight contrast (e.g. bold title,
  regular body) — don't set both in the same weight and rely on size alone.

## Section G: 8 Slide-Level Slop Gates

Check every slide against these manual gates before delivering:

| # | Gate | Check |
|---|------|-------|
| G1 | Topic-label title | Bare topic label as title instead of an insight statement? |
| G2 | Layout repetition | 3+ consecutive slides using the same layout? |
| G3 | Fabricated stat | Any number lacking a user-supplied or sourced origin? |
| G4 | Parallel bullet syndrome | All bullets on a slide starting with the same grammatical form? |
| G5 | Identical card shapes | 4+ visually identical shapes on one slide? |
| G6 | Cover repetition | Cover style identical to the last deck built this session? |
| G7 | Slop closing | Closing slide is "Thank You"/"Questions?"/"Key Takeaways"? |
| G8 | Contrast failure | Text on gradient/colored background with less than 40% lightness difference? |

Any gate that trips is a revision, not a note for later.

## Section H: Contrast and Readability

- Text on any colored or tinted background needs enough lightness contrast
  to read cleanly at presentation distance — treat under 40% lightness
  difference between text and background as a failure (see G8).
- Never rely on color alone to carry meaning (e.g. red/green without a label
  or icon) — some viewers won't perceive the distinction.
- Check contrast on every dark-canvas or tinted slide specifically; these are
  the slides most likely to quietly fail this check.
