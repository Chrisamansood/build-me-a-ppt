"""Public python-pptx diagram helpers for build-me-a-ppt.

All coordinates are in inches. The helpers draw editable PowerPoint shapes
and avoid private templates, logos, fonts, or brand palettes.

Usage:
    import sys
    sys.path.insert(0, "skills/build-me-a-ppt/scripts")
    from diagrams import (
        add_title, stat_card, process_flow, comparison_matrix,
        layered_stack, quadrant, timeline
    )
"""

from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


COLORS = {
    "ink": "1F2937",
    "muted": "6B7280",
    "line": "D1D5DB",
    "paper": "FFFFFF",
    "soft": "F8FAFC",
    "blue": "2563EB",
    "sky": "0EA5E9",
    "green": "16A34A",
    "amber": "F59E0B",
    "red": "DC2626",
    "violet": "7C3AED",
}

ACCENTS = ["blue", "green", "amber", "sky", "violet", "red"]
FONT = "Aptos"


def _resolve_colors(theme=None):
    """Return a colors dict for the active template.

    When theme is None, returns the module-level COLORS dict unchanged.
    When theme is a template name, overlays the template palette onto
    the base colors dict.
    """
    if theme is None:
        return COLORS
    from templates import get_palette
    pal = get_palette(theme)
    if pal is None:
        return COLORS
    out = dict(COLORS)
    out["accent"] = pal["accent"]
    out["accent2"] = pal.get("accent2", pal["accent"])
    out["tint"] = pal.get("tint", COLORS["soft"])
    out["ink"] = pal.get("text", COLORS["ink"])
    out["muted"] = pal.get("muted", COLORS["muted"])
    return out


def _theme_accents(_c):
    """Return the 6-color accent cycle for the active theme (or the default ACCENTS)."""
    if "accent" not in _c:
        return ACCENTS
    return [_c["accent"], _c.get("accent2", _c["accent"])] * 3


def rgb(hex_value):
    """Return an RGBColor from a 6-character hex string."""
    value = hex_value.strip().replace("#", "")
    return RGBColor(int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16))


def color(name_or_hex):
    """Resolve a named color or raw hex value."""
    return rgb(COLORS.get(name_or_hex, name_or_hex))


def rect(slide, x, y, w, h, fill="paper", line="line", rounded=False, line_width=1):
    """Add a rectangle or rounded rectangle."""
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    if line:
        shape.line.color.rgb = color(line)
        shape.line.width = Pt(line_width)
    else:
        shape.line.fill.background()
    return shape


def textbox(slide, x, y, w, h, text, size=16, bold=False, fill=None, font_color="ink",
            align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """Add a simple text box."""
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = anchor
    paragraph = frame.paragraphs[0]
    paragraph.alignment = align
    run = paragraph.add_run()
    run.text = str(text)
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color(font_color)
    if fill:
        box.fill.solid()
        box.fill.fore_color.rgb = color(fill)
    return box


def add_title(slide, title, subtitle=None, x=0.55, y=0.35, w=8.9):
    """Add a claim-style slide title and optional subtitle."""
    textbox(slide, x, y, w, 0.45, title, size=24, bold=True)
    if subtitle:
        textbox(slide, x, y + 0.48, w, 0.35, subtitle, size=11, font_color="muted")


def stat_card(slide, x, y, w, h, value, label, note=None, accent="blue", theme=None):
    """Draw a large metric card."""
    _c = _resolve_colors(theme)
    accent = _c.get("accent", accent)
    rect(slide, x, y, w, h, fill="soft", line="line", rounded=True)
    rect(slide, x, y, 0.08, h, fill=accent, line=None)
    textbox(slide, x + 0.28, y + 0.25, w - 0.45, 0.65, value, size=34, bold=True,
            font_color=accent)
    textbox(slide, x + 0.28, y + 0.98, w - 0.45, 0.45, label, size=13, bold=True)
    if note:
        textbox(slide, x + 0.28, y + 1.42, w - 0.45, h - 1.55, note, size=10,
                font_color="muted")


def connector(slide, x1, y1, x2, y2, accent="line", width=1.5):
    """Draw a straight connector."""
    line = slide.shapes.add_connector(
        MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)
    )
    line.line.color.rgb = color(accent)
    line.line.width = Pt(width)
    return line


def process_flow(slide, steps, x=0.55, y=1.45, w=8.9, h=1.25, theme=None):
    """Draw a left-to-right process flow with 3-6 steps."""
    _c = _resolve_colors(theme)
    _accents = _theme_accents(_c)
    count = max(1, len(steps))
    gap = 0.16
    box_w = (w - gap * (count - 1)) / count
    for index, step in enumerate(steps):
        accent = _accents[index % len(_accents)]
        bx = x + index * (box_w + gap)
        rect(slide, bx, y, box_w, h, fill="paper", line="line", rounded=True)
        rect(slide, bx, y, box_w, 0.12, fill=accent, line=None)
        textbox(slide, bx + 0.16, y + 0.24, box_w - 0.32, 0.35,
                f"{index + 1}. {step.get('title', step)}", size=12, bold=True)
        if isinstance(step, dict) and step.get("note"):
            textbox(slide, bx + 0.16, y + 0.64, box_w - 0.32, 0.45,
                    step["note"], size=9, font_color="muted")
        if index < count - 1:
            connector(slide, bx + box_w + 0.02, y + h / 2, bx + box_w + gap - 0.02,
                      y + h / 2, accent="line")


def comparison_matrix(slide, headers, rows, x=0.55, y=1.15, w=8.9, row_h=0.52, theme=None):
    """Draw a simple editable comparison matrix."""
    _c = _resolve_colors(theme)
    header_fill = _c.get("tint", "soft")
    header_font = _c.get("accent", "ink")
    cols = len(headers)
    col_w = w / cols
    rect(slide, x, y, w, row_h, fill=header_fill, line="line")
    for col, header in enumerate(headers):
        textbox(slide, x + col * col_w + 0.1, y + 0.13, col_w - 0.2, 0.25,
                header, size=10, bold=True, font_color=header_font)
    for r_index, row in enumerate(rows):
        ry = y + row_h * (r_index + 1)
        rect(slide, x, ry, w, row_h, fill="paper", line="line")
        for col, cell in enumerate(row):
            textbox(slide, x + col * col_w + 0.1, ry + 0.13, col_w - 0.2, 0.25,
                    cell, size=9, font_color="ink" if col == 0 else "muted")


def layered_stack(slide, layers, x=1.05, y=1.15, w=7.9, h=0.58, theme=None):
    """Draw a vertical stack for architectures, maturity, or operating models."""
    _c = _resolve_colors(theme)
    _accents = _theme_accents(_c)
    for index, layer in enumerate(layers):
        ly = y + index * (h + 0.12)
        accent = _accents[index % len(_accents)]
        rect(slide, x, ly, w, h, fill="paper", line="line", rounded=True)
        rect(slide, x, ly, 0.12, h, fill=accent, line=None)
        title = layer.get("title", layer) if isinstance(layer, dict) else layer
        note = layer.get("note", "") if isinstance(layer, dict) else ""
        textbox(slide, x + 0.28, ly + 0.13, 2.2, 0.25, title, size=11, bold=True,
                font_color=accent)
        if note:
            textbox(slide, x + 2.45, ly + 0.13, w - 2.7, 0.25, note, size=9,
                    font_color="muted")


def quadrant(slide, labels, points, x=1.0, y=1.1, w=7.9, h=3.75, theme=None):
    """Draw a 2x2 quadrant with labeled points.

    labels keys: left, right, bottom, top
    points: list of dicts with label, x, y where x/y are 0..1.
    """
    _c = _resolve_colors(theme)
    _accents = _theme_accents(_c)
    rect(slide, x, y, w, h, fill="paper", line="line")
    connector(slide, x + w / 2, y, x + w / 2, y + h, accent="line")
    connector(slide, x, y + h / 2, x + w, y + h / 2, accent="line")
    textbox(slide, x, y + h + 0.12, w / 2, 0.25, labels.get("left", "Low"),
            size=9, font_color="muted")
    textbox(slide, x + w / 2, y + h + 0.12, w / 2, 0.25,
            labels.get("right", "High"), size=9, font_color="muted",
            align=PP_ALIGN.RIGHT)
    textbox(slide, x - 0.45, y + h - 0.3, 0.4, 0.25, labels.get("bottom", "Low"),
            size=9, font_color="muted")
    textbox(slide, x - 0.45, y, 0.4, 0.25, labels.get("top", "High"), size=9,
            font_color="muted")
    for index, point in enumerate(points):
        px = x + float(point.get("x", 0.5)) * w
        py = y + (1 - float(point.get("y", 0.5))) * h
        accent = _accents[index % len(_accents)]
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(px - 0.06), Inches(py - 0.06),
                                     Inches(0.12), Inches(0.12))
        dot.fill.solid()
        dot.fill.fore_color.rgb = color(accent)
        dot.line.fill.background()
        textbox(slide, px + 0.08, py - 0.08, 1.35, 0.2, point.get("label", ""),
                size=8, font_color="ink")


def timeline(slide, milestones, x=0.75, y=2.2, w=8.5, theme=None):
    """Draw a horizontal timeline with 3-6 milestones."""
    _c = _resolve_colors(theme)
    _accents = _theme_accents(_c)
    count = max(1, len(milestones))
    connector(slide, x, y, x + w, y, accent="line", width=2)
    for index, item in enumerate(milestones):
        px = x + (w * index / (count - 1) if count > 1 else w / 2)
        accent = _accents[index % len(_accents)]
        dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(px - 0.08), Inches(y - 0.08),
                                     Inches(0.16), Inches(0.16))
        dot.fill.solid()
        dot.fill.fore_color.rgb = color(accent)
        dot.line.fill.background()
        title = item.get("title", item) if isinstance(item, dict) else item
        note = item.get("note", "") if isinstance(item, dict) else ""
        textbox(slide, px - 0.65, y + 0.22, 1.3, 0.3, title, size=10, bold=True,
                align=PP_ALIGN.CENTER)
        if note:
            textbox(slide, px - 0.75, y + 0.56, 1.5, 0.45, note, size=8,
                    font_color="muted", align=PP_ALIGN.CENTER)


# ---------------------------------------------------------------- slide archetypes: covers

def cover_bold_title(slide, title, subtitle="", theme=None):
    """Cover variant 1: large bold title on white, accent rule below."""
    _c = _resolve_colors(theme)
    accent = _c.get("accent", "2563EB")
    textbox(slide, 0.55, 1.2, 8.9, 1.5, title, size=36, bold=True,
            font_color=_c.get("ink", "1F2937"))
    if subtitle:
        textbox(slide, 0.55, 3.0, 7.0, 0.5, subtitle, size=13,
                font_color=_c.get("muted", "6B7280"))
    rect(slide, 0.55, 2.85, 2.0, 0.06, fill=accent, line=None)


def cover_dark(slide, title, subtitle="", theme=None):
    """Cover variant 2: dark canvas, white title."""
    _c = _resolve_colors(theme)
    rect(slide, 0, 0, 10, 5.625, fill="111827", line=None)
    textbox(slide, 0.55, 1.5, 8.9, 1.5, title, size=32, bold=True,
            font_color="F9FAFB")
    if subtitle:
        textbox(slide, 0.55, 3.2, 7.0, 0.5, subtitle, size=13,
                font_color="9CA3AF")


def cover_split(slide, title, subtitle="", theme=None):
    """Cover variant 3: left text, right tinted panel."""
    _c = _resolve_colors(theme)
    tint = _c.get("tint", _c.get("soft", "F8FAFC"))
    rect(slide, 6.5, 0, 3.5, 5.625, fill=tint, line=None)
    textbox(slide, 0.55, 1.5, 5.5, 1.5, title, size=30, bold=True,
            font_color=_c.get("ink", "1F2937"))
    if subtitle:
        textbox(slide, 0.55, 3.2, 5.0, 0.5, subtitle, size=12,
                font_color=_c.get("muted", "6B7280"))


# ---------------------------------------------------------------- slide archetypes: section dividers

def divider_rule(slide, section_title, section_number=None, theme=None):
    """Divider variant 1: horizontal rule + large title."""
    _c = _resolve_colors(theme)
    accent = _c.get("accent", "2563EB")
    rect(slide, 0.55, 2.2, 8.9, 0.04, fill=accent, line=None)
    label = f"{section_number}. {section_title}" if section_number else section_title
    textbox(slide, 0.55, 2.5, 8.9, 1.0, label, size=28, bold=True,
            font_color=_c.get("ink", "1F2937"))


def divider_dark(slide, section_title, section_number=None, theme=None):
    """Divider variant 2: full dark, centered title."""
    rect(slide, 0, 0, 10, 5.625, fill="111827", line=None)
    label = f"{section_number}. {section_title}" if section_number else section_title
    textbox(slide, 1.0, 2.2, 8.0, 1.0, label, size=28, bold=True,
            font_color="F9FAFB", align=PP_ALIGN.CENTER)


def divider_tinted(slide, section_title, section_number=None, theme=None):
    """Divider variant 3: tinted background, left-aligned title."""
    _c = _resolve_colors(theme)
    tint = _c.get("tint", _c.get("soft", "F8FAFC"))
    rect(slide, 0, 0, 10, 5.625, fill=tint, line=None)
    label = f"{section_number}. {section_title}" if section_number else section_title
    textbox(slide, 0.55, 2.2, 8.9, 1.0, label, size=28, bold=True,
            font_color=_c.get("ink", "1F2937"))


# ---------------------------------------------------------------- slide archetypes: quote/testimonial

def quote_large(slide, quote_text, attribution="", theme=None):
    """Quote variant 1: oversized centered quote."""
    _c = _resolve_colors(theme)
    accent = _c.get("accent", "2563EB")
    textbox(slide, 1.0, 1.2, 8.0, 0.6, "“", size=48, bold=True,
            font_color=accent, align=PP_ALIGN.LEFT)
    textbox(slide, 1.0, 1.8, 8.0, 2.0, quote_text, size=20,
            font_color=_c.get("ink", "1F2937"), align=PP_ALIGN.CENTER)
    if attribution:
        textbox(slide, 1.0, 4.0, 8.0, 0.4, f"— {attribution}",
                size=11, font_color=_c.get("muted", "6B7280"),
                align=PP_ALIGN.CENTER)


def quote_card(slide, quote_text, attribution="", theme=None):
    """Quote variant 2: quote inside a tinted card."""
    _c = _resolve_colors(theme)
    tint = _c.get("tint", _c.get("soft", "F8FAFC"))
    rect(slide, 1.5, 1.0, 7.0, 3.5, fill=tint, line=None, rounded=True)
    textbox(slide, 2.0, 1.5, 6.0, 2.0, quote_text, size=18,
            font_color=_c.get("ink", "1F2937"), align=PP_ALIGN.CENTER)
    if attribution:
        textbox(slide, 2.0, 3.6, 6.0, 0.4, f"— {attribution}",
                size=11, font_color=_c.get("muted", "6B7280"),
                align=PP_ALIGN.CENTER)


def quote_sidebar(slide, quote_text, attribution="", theme=None):
    """Quote variant 3: accent bar left, quote beside it."""
    _c = _resolve_colors(theme)
    accent = _c.get("accent", "2563EB")
    rect(slide, 0.4, 0.8, 0.1, 4.0, fill=accent, line=None)
    textbox(slide, 0.9, 1.2, 8.2, 2.5, quote_text, size=18,
            font_color=_c.get("ink", "1F2937"))
    if attribution:
        textbox(slide, 0.9, 3.9, 8.2, 0.4, f"— {attribution}",
                size=11, font_color=_c.get("muted", "6B7280"))


# ---------------------------------------------------------------- slide archetypes: closing/ask

def closing_single_ask(slide, ask_text, contact="", theme=None):
    """Closing variant 1: centered bold ask."""
    _c = _resolve_colors(theme)
    textbox(slide, 1.0, 1.8, 8.0, 1.5, ask_text, size=26, bold=True,
            font_color=_c.get("ink", "1F2937"), align=PP_ALIGN.CENTER)
    if contact:
        textbox(slide, 1.0, 3.8, 8.0, 0.5, contact, size=12,
                font_color=_c.get("muted", "6B7280"), align=PP_ALIGN.CENTER)


def closing_dark(slide, statement, subtext="", theme=None):
    """Closing variant 2: dark canvas, provocative statement."""
    _c = _resolve_colors(theme)
    accent = _c.get("accent", "2563EB")
    rect(slide, 0, 0, 10, 5.625, fill="111827", line=None)
    textbox(slide, 0.8, 1.5, 8.4, 2.0, statement, size=26, bold=True,
            font_color="F9FAFB")
    if subtext:
        textbox(slide, 0.8, 3.8, 8.4, 0.5, subtext, size=12,
                font_color=accent)


def closing_tinted(slide, ask_text, contact="", theme=None):
    """Closing variant 3: tinted background, left-aligned ask."""
    _c = _resolve_colors(theme)
    tint = _c.get("tint", _c.get("soft", "F8FAFC"))
    rect(slide, 0, 0, 10, 5.625, fill=tint, line=None)
    textbox(slide, 0.55, 1.8, 8.9, 1.5, ask_text, size=26, bold=True,
            font_color=_c.get("ink", "1F2937"))
    if contact:
        textbox(slide, 0.55, 3.8, 8.9, 0.5, contact, size=12,
                font_color=_c.get("muted", "6B7280"))
