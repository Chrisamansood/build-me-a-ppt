"""
build-me-a-ppt template palette registry
=========================================
Maps template names to dicts of color roles (6-char hex, no '#').

These are brand-neutral defaults with no private brand colors. Each template
defines a feel-appropriate palette. Users can override any color.

Usage:
    from templates import get_palette, list_templates
    pal = get_palette("blueprint")
    pal["accent"]     # "2563EB"
    pal["series"]     # ["2563EB", "0EA5E9", ...]
"""

_TEMPLATES = {
    "field-notes": {
        "accent": "B45309",
        "accent2": "92400E",
        "gradient": ["B45309", "D97706"],
        "tint": "FEF3C7",
        "series": ["B45309", "92400E", "065F46", "1E40AF", "6B7280", "9F1239"],
        "canvas": "FFFBEB",
        "text": "1C1917",
        "muted": "78716C",
        "caption": "A8A29E",
        "decorative": "warm-paper",
    },
    "blueprint": {
        "accent": "2563EB",
        "accent2": "0EA5E9",
        "gradient": ["2563EB", "0EA5E9"],
        "tint": "DBEAFE",
        "series": ["2563EB", "0EA5E9", "6366F1", "14B8A6", "6B7280", "F59E0B"],
        "canvas": "F8FAFC",
        "text": "0F172A",
        "muted": "64748B",
        "caption": "94A3B8",
        "decorative": "grid-forward",
    },
    "boardroom": {
        "accent": "18181B",
        "accent2": "3F3F46",
        "gradient": ["18181B", "3F3F46"],
        "tint": "F4F4F5",
        "series": ["18181B", "3F3F46", "71717A", "A1A1AA", "D4D4D8", "52525B"],
        "canvas": "FFFFFF",
        "text": "09090B",
        "muted": "52525B",
        "caption": "A1A1AA",
        "decorative": "high-contrast-minimal",
    },
    "bulletin": {
        "accent": "DC2626",
        "accent2": "1F2937",
        "gradient": ["DC2626", "F97316"],
        "tint": "FEE2E2",
        "series": ["DC2626", "F97316", "1F2937", "2563EB", "16A34A", "7C3AED"],
        "canvas": "FFFFFF",
        "text": "111827",
        "muted": "4B5563",
        "caption": "9CA3AF",
        "decorative": "bold-dividers",
    },
    "signal": {
        "accent": "059669",
        "accent2": "0284C7",
        "gradient": ["059669", "0284C7"],
        "tint": "ECFDF5",
        "series": ["059669", "0284C7", "7C3AED", "DB2777", "D97706", "6B7280"],
        "canvas": "FFFFFF",
        "text": "111827",
        "muted": "4B5563",
        "caption": "9CA3AF",
        "decorative": "chart-forward",
    },
    "whitepaper": {
        "accent": "1E40AF",
        "accent2": "1E3A5F",
        "gradient": ["1E40AF", "1E3A5F"],
        "tint": "EFF6FF",
        "series": ["1E40AF", "1E3A5F", "059669", "7C3AED", "B45309", "6B7280"],
        "canvas": "F9FAFB",
        "text": "111827",
        "muted": "4B5563",
        "caption": "9CA3AF",
        "decorative": "footnoted-margin",
    },
    "pitch": {
        "accent": "7C3AED",
        "accent2": "4F46E5",
        "gradient": ["7C3AED", "4F46E5"],
        "tint": "EDE9FE",
        "series": ["7C3AED", "4F46E5", "059669", "DC2626", "D97706", "0EA5E9"],
        "canvas": "FFFFFF",
        "text": "0F172A",
        "muted": "475569",
        "caption": "94A3B8",
        "decorative": "bold-numbers",
    },
    "workshop": {
        "accent": "D97706",
        "accent2": "16A34A",
        "gradient": ["D97706", "16A34A"],
        "tint": "FEF9C3",
        "series": ["D97706", "16A34A", "2563EB", "DC2626", "7C3AED", "6B7280"],
        "canvas": "FFFBEB",
        "text": "1C1917",
        "muted": "78716C",
        "caption": "A8A29E",
        "decorative": "whitespace-heavy",
    },
}


def get_palette(template_name):
    """Return the palette dict for a template name, or None if not found."""
    if template_name is None:
        return None
    return _TEMPLATES.get(template_name.lower().replace(" ", "-").replace("_", "-"))


def list_templates():
    """Return list of all template names."""
    return list(_TEMPLATES.keys())
