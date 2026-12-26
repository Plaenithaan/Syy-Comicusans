import fontforge

font = fontforge.activeFont()

if font is None:
    raise RuntimeError("No font is open")

RANGES = [
    (0x0021, 0x02F6),
    (0x0E01, 0x0E2F),
    (0x0E3F, 0x0E46),
    (0x0E4F, 0x0E9A),
    (0x0E9C, 0x0E9C),
    (0x0E9E, 0x0E9E),
    (0x0EA0, 0x0EA1),
    (0x0EA3, 0x0EB0),
    (0x0EBD, 0x0EC6),
    (0x0ED0, 0x0EDF),
    (0x1D3A, 0x2000)
]

changed = 0

for glyph in font.glyphs():

    cp = glyph.unicode

    if not any(start <= cp <= end for start, end in RANGES):
        continue

    for name, typ, x, y in glyph.anchorPoints:

        if typ != "base":
            continue

        if x == glyph.width:
            continue

        glyph.addAnchorPoint(
            name,
            "base",
            glyph.width,
            y
        )

        changed += 1

print("Base anchors moved:", changed)