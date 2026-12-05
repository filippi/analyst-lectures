from manimpango import list_fonts

BG = "#FFFFFF"
TEXT = "#172E3B"
MUTED = "#415A67"
GRID = "#C4D0D5"
CORAL = "#AA4531"
TEAL = "#186C85"
GOLD = "#926111"
VIOLET = "#74548E"
FONT = next((name for name in ("Helvetica Neue", "Liberation Sans", "DejaVu Sans")
             if name in list_fonts()), "sans-serif")
