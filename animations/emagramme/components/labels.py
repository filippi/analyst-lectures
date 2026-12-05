import textwrap

from manim import LEFT, Text

from ..theme import FONT, TEXT


def label(text, size=24, color=TEXT, width=None, weight="NORMAL", line_spacing=1.1):
    mob = Text(text, font=FONT, font_size=size, color=color, weight=weight,
               line_spacing=line_spacing, disable_ligatures=False)
    if width and mob.width > width:
        mob.scale_to_fit_width(width)
    return mob


def paragraph(text, size=22, width=5.45, color=TEXT):
    # Wrap prose before scaling, preserving authored line breaks.
    lines = []
    for line in text.split("\n"):
        lines.extend(textwrap.wrap(line, width=int(width * 6.0 * 22 / size)) or [""])
    mob = label("\n".join(lines), size=size, color=color, width=width)
    return mob


def at_left(mob, x, y):
    mob.move_to([x, y, 0], aligned_edge=LEFT)
    return mob
