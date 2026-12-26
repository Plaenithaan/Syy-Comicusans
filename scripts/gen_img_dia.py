
import sys
import shutil
import subprocess
import os
import math

import uharfbuzz as hb
import cairocffi as cairo

from fontTools.ttLib import TTFont
from fontTools.pens.cairoPen import CairoPen


# =========================
# CONFIG
# =========================

WIDTH, HEIGHT = 578, 152

BODY_SIZE = 32
LINE_SPACING = 26

SANS_IMAGE = "documentation/images/comicusans.png"
SANS_SCALE = 2

SANS_WIDTH = 40 * SANS_SCALE
SANS_HEIGHT = 40 * SANS_SCALE

SANS_X = 32
SANS_Y = (HEIGHT - SANS_HEIGHT) // 2 - 6

# Text layout
MARGIN = 128
RIGHT_MARGIN = 32
TEXTBOX_WIDTH = WIDTH - MARGIN - RIGHT_MARGIN


paragraph_sets = [
    [
        "* เฮ้ ทำหน้าแบบนั้น หมายความ",
        "  ว่าไง? ชื่อฟอนต์นี้ก็เจ๋งดีออก",
        "* ຫຼືຂ້ອຍເວົ້າຜິດຫວາ?"
    ],
]


# =========================
# ARGUMENTS
# =========================

if len(sys.argv) < 2:
    print("Usage: python gen_img_dia.py <path-to-ttf-font> [-0|-1|-2|...]")
    sys.exit(1)

font_path = sys.argv[1]

if len(sys.argv) >= 3:
    arg = sys.argv[2]

    if not arg.startswith("-") or not arg[1:].isdigit():
        print(f"Invalid text set: {arg}")
        sys.exit(1)

    set_index = int(arg[1:])
else:
    set_index = 0

if not 0 <= set_index < len(paragraph_sets):
    print(f"Text set out of range: {set_index}")
    print(f"Available sets: 0-{len(paragraph_sets) - 1}")
    sys.exit(1)

paragraphs = paragraph_sets[set_index]


# =========================
# DEFAULT SETTINGS
# =========================

TEXT_GRAY = 1
ROUNDED = False

if set_index == 2:
    TEXT_GRAY = 0
    LINE_SPACING = 30
    ROUNDED = True


# =========================
# OUTPUT
# =========================

font_file_name = os.path.splitext(os.path.basename(font_path))[0]
output_path = f"documentation/images/{font_file_name}_dialog.png"


# =========================
# LOAD FONT
# =========================

ttfont = TTFont(font_path)

with open(font_path, "rb") as f:
    fontdata = f.read()

hb_face = hb.Face(fontdata)
hb_font = hb.Font(hb_face)

upem = hb_face.upem
hb_font.scale = (upem, upem)

font_scale = BODY_SIZE / upem

glyph_order = ttfont.getGlyphOrder()
glyphset = ttfont.getGlyphSet()


# =========================
# CREATE CANVAS
# =========================

surface = cairo.ImageSurface(
    cairo.FORMAT_RGB24,
    WIDTH,
    HEIGHT
)

ctx = cairo.Context(surface)
ctx.set_antialias(cairo.ANTIALIAS_NONE)

ctx.set_source_rgb(0, 0, 0)
ctx.paint()


# =========================
# PANEL
# =========================

if ROUNDED:
    x, y = 3, 3
    width, height = WIDTH - 6, HEIGHT - 6
    radius = 30

    ctx.new_path()
    ctx.move_to(x + radius, y)
    ctx.line_to(x + width - radius, y)

    ctx.arc(
        x + width - radius,
        y + radius,
        radius,
        -math.pi / 2,
        0
    )

    ctx.line_to(x + width, y + height - radius)

    ctx.arc(
        x + width - radius,
        y + height - radius,
        radius,
        0,
        math.pi / 2
    )

    ctx.line_to(x + radius, y + height)

    ctx.arc(
        x + radius,
        y + height - radius,
        radius,
        math.pi / 2,
        math.pi
    )

    ctx.line_to(x, y + radius)

    ctx.arc(
        x + radius,
        y + radius,
        radius,
        math.pi,
        math.pi * 1.5
    )

    ctx.close_path()

    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()

else:
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(6)
    ctx.rectangle(3, 3, WIDTH - 6, HEIGHT - 6)
    ctx.stroke()


# =========================
# DRAW SANS
# =========================

def draw_sans():
    if not os.path.isfile(SANS_IMAGE):
        raise FileNotFoundError(
            f"Sans image not found: {SANS_IMAGE}"
        )

    image = cairo.ImageSurface.create_from_png(SANS_IMAGE)

    ctx.save()

    ctx.translate(SANS_X, SANS_Y)
    ctx.scale(SANS_SCALE, SANS_SCALE)

    ctx.set_source_surface(image, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_NEAREST)
    ctx.paint()

    ctx.restore()


draw_sans()


# =========================
# DRAW SHAPED TEXT
# =========================

def draw_shaped_text(text_lines, x, y, gray):
    ctx.save()
    ctx.translate(x, y)
    ctx.set_source_rgb(gray, gray, gray)

    for line in text_lines:
        buf = hb.Buffer()
        buf.add_str(line)
        buf.guess_segment_properties()

        hb.shape(hb_font, buf)

        for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
            gid = info.codepoint

            if gid >= len(glyph_order):
                continue

            name = glyph_order[gid]

            pos_x = pos.x_offset * font_scale
            pos_y = -pos.y_offset * font_scale

            ctx.save()
            ctx.translate(pos_x, pos_y)

            ctx.scale(font_scale, -font_scale)

            pen = CairoPen(glyphset, ctx)
            glyphset[name].draw(pen)

            ctx.fill()
            ctx.restore()

            ctx.translate(
                pos.x_advance * font_scale,
                -pos.y_advance * font_scale
            )

        ctx.translate(0, LINE_SPACING)

    ctx.restore()


# =========================
# DRAW PARAGRAPHS
# =========================

body_start_y = 68 - LINE_SPACING

for para in paragraphs:
    draw_shaped_text(
        [para],
        MARGIN,
        body_start_y,
        TEXT_GRAY
    )

    body_start_y += LINE_SPACING + LINE_SPACING // 2


# =========================
# SAVE IMAGE
# =========================

os.makedirs(os.path.dirname(output_path), exist_ok=True)

surface.write_to_png(output_path)

print(
    f"║  💾 Image saved to {output_path}",
    end=""
)


# =========================
# PNGQUANT
# =========================

if shutil.which("pngquant"):
    result = subprocess.run([
        "pngquant",
        "--force",
        "--output",
        output_path,
        "--",
        output_path
    ])

    if result.returncode == 0:
        print(" — 🗜 Compressed")
    else:
        print(" — ⚠️ pngquant failed")
else:
    print(" — ⚠️ pngquant not found, skipped")
