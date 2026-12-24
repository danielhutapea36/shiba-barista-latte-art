#!/usr/bin/env python3
"""Shiba Barista Latte Art Sprint — one original picture.

A focused Shiba Inu barista in a green apron pours latte art from a small
steel pitcher into a ceramic cup on a wooden cafe counter. Drawn entirely
with the Python standard library and Pillow: no external assets, no
randomness, fully deterministic — running it twice produces byte-identical
output. Writes /output/entry.png (1024x1024 PNG).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "/output/entry.png"

# --- palette ---------------------------------------------------------------
WALL = (247, 232, 205)
WALL_DARK = (238, 216, 178)
WOOD = (146, 94, 52)
WOOD_DARK = (120, 74, 40)
WOOD_LIGHT = (176, 122, 74)
CREAM = (255, 246, 230)
ORANGE = (214, 138, 60)
ORANGE_DARK = (176, 104, 38)
ORANGE_LIGHT = (235, 172, 96)
WHITE = (255, 255, 255)
BROWN = (94, 58, 32)
DARK = (52, 34, 20)
APRON = (46, 125, 84)
APRON_DARK = (32, 96, 62)
COFFEE = (110, 66, 32)
LATTE = (232, 205, 160)
MILK = (250, 244, 232)
PITCHER = (178, 186, 194)
PITCHER_DARK = (128, 138, 148)
PINK = (232, 150, 150)
GREEN = (96, 160, 90)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                pass
    return ImageFont.load_default()


def ellipse(d, box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw_background(d):
    d.rectangle([0, 0, W, H], fill=WALL)
    # soft wall shading, top lighter
    for i in range(0, 560, 8):
        shade = 247 - i // 60
        d.rectangle([0, i, W, i + 8], fill=(shade, 232 - i // 80, 205 - i // 90))
    # window on the left with morning light
    d.rounded_rectangle([48, 70, 300, 330], radius=18, fill=(186, 222, 240),
                        outline=(255, 255, 255), width=10)
    d.line([174, 80, 174, 320], fill=WHITE, width=8)
    d.line([58, 200, 290, 200], fill=WHITE, width=8)
    # sun
    ellipse(d, [86, 100, 150, 164], fill=(255, 214, 110))
    # shelf with cups on the right
    d.rectangle([640, 150, 976, 176], fill=WOOD)
    d.rectangle([640, 176, 976, 184], fill=WOOD_DARK)
    for x in (668, 760, 852):
        d.rounded_rectangle([x, 96, x + 62, 150], radius=8, fill=CREAM,
                            outline=BROWN, width=3)
        d.arc([x + 62, 108, x + 86, 140], 270, 90, fill=BROWN, width=4)
    # hanging sign
    d.rounded_rectangle([560, 40, 976, 108], radius=16, fill=(52, 74, 52),
                        outline=(214, 178, 110), width=4)
    d.text((768, 74), "SHIBA BREW", font=font(44), fill=(250, 236, 200),
           anchor="mm")
    # string lights across the top
    for x in range(330, 1024, 60):
        d.line([x, 0, x + 30, 26], fill=BROWN, width=2)
        ellipse(d, [x + 22, 22, x + 38, 38], fill=(255, 200, 90))
    # floor line behind counter
    d.rectangle([0, 640, W, 700], fill=WALL_DARK)


def draw_counter(d):
    # wooden counter top and front
    d.rectangle([0, 700, W, 760], fill=WOOD_LIGHT)
    d.rectangle([0, 760, W, H], fill=WOOD)
    for x in range(0, W, 128):
        d.line([x, 760, x, H], fill=WOOD_DARK, width=3)
    d.rectangle([0, 700, W, 712], fill=(198, 148, 96))
    # scattered coffee beans on the counter, plus a small bowl of beans
    for (bx, by, ang) in ((120, 740, 20), (900, 742, -15), (60, 800, 40)):
        ellipse(d, [bx - 16, by - 11, bx + 16, by + 11], fill=(74, 44, 24))
        d.arc([bx - 16, by - 11, bx + 16, by + 11], 90 + ang, 270 + ang,
              fill=(52, 30, 16), width=3)
    d.pieslice([880, 800, 980, 860], 0, 180, fill=(120, 74, 40))
    for (bx, by) in ((908, 822), (930, 816), (952, 824)):
        ellipse(d, [bx - 10, by - 7, bx + 10, by + 7], fill=(74, 44, 24))


def draw_cup(d):
    # saucer
    ellipse(d, [560, 812, 820, 856], fill=(226, 214, 196), outline=BROWN, width=3)
    # cup body
    d.rounded_rectangle([600, 640, 780, 820], radius=26, fill=WHITE,
                        outline=BROWN, width=4)
    # cup handle
    d.arc([776, 690, 848, 786], 270, 90, fill=BROWN, width=12)
    # coffee surface
    ellipse(d, [606, 640, 774, 690], fill=COFFEE)
    ellipse(d, [616, 648, 764, 682], fill=(128, 80, 40))
    # latte art: a heart with a rosetta leaf
    ellipse(d, [648, 650, 696, 678], fill=MILK)
    ellipse(d, [684, 650, 732, 678], fill=MILK)
    d.polygon([(660, 664), (720, 664), (690, 692)], fill=MILK)
    d.line([690, 652, 690, 690], fill=(214, 178, 130), width=2)
    # milk stream falling into the cup from the pitcher
    d.line([690, 470, 690, 656], fill=MILK, width=10)
    d.line([690, 470, 690, 656], fill=WHITE, width=4)


def draw_shiba(d):
    # --- body behind the counter (shoulders and apron) ---
    d.rounded_rectangle([300, 560, 700, 760], radius=90, fill=ORANGE)
    # apron
    d.polygon([(380, 600), (620, 600), (660, 760), (340, 760)], fill=APRON)
    d.polygon([(380, 600), (620, 600), (610, 640), (390, 640)], fill=APRON_DARK)
    # apron pocket with a coffee bean
    d.rounded_rectangle([452, 668, 548, 736], radius=10, fill=APRON_DARK,
                        outline=(214, 178, 110), width=3)
    ellipse(d, [486, 692, 514, 720], fill=(74, 44, 24))
    # --- head ---
    ellipse(d, [330, 250, 670, 560], fill=ORANGE)
    # cream muzzle / cheeks
    ellipse(d, [370, 420, 630, 560], fill=(250, 232, 205))
    ellipse(d, [352, 452, 470, 540], fill=(250, 232, 205))
    ellipse(d, [530, 452, 648, 540], fill=(250, 232, 205))
    # ears
    d.polygon([(352, 300), (330, 150), (448, 240)], fill=ORANGE)
    d.polygon([(330, 150), (352, 300), (448, 240)], outline=ORANGE_DARK, width=3)
    d.polygon([(372, 272), (356, 190), (420, 240)], fill=PINK)
    d.polygon([(648, 300), (670, 150), (552, 240)], fill=ORANGE)
    d.polygon([(628, 272), (644, 190), (580, 240)], fill=PINK)
    # forehead blaze
    d.polygon([(470, 268), (530, 268), (500, 380)], fill=(250, 232, 205))
    # barista cap
    d.pieslice([330, 196, 670, 330], 180, 360, fill=(52, 74, 52))
    d.rectangle([322, 300, 678, 326], fill=(40, 58, 40))
    ellipse(d, [478, 190, 522, 214], fill=(214, 178, 110))
    # focused eyes, looking down at the cup
    ellipse(d, [404, 392, 456, 428], fill=WHITE)
    ellipse(d, [544, 392, 596, 428], fill=WHITE)
    ellipse(d, [420, 402, 448, 426], fill=DARK)
    ellipse(d, [552, 402, 580, 426], fill=DARK)
    ellipse(d, [428, 404, 438, 414], fill=WHITE)
    ellipse(d, [560, 404, 570, 414], fill=WHITE)
    # concentrated brows
    d.line([404, 384, 452, 376], fill=BROWN, width=6)
    d.line([548, 376, 596, 384], fill=BROWN, width=6)
    # nose and mouth
    d.rounded_rectangle([478, 470, 522, 498], radius=10, fill=DARK)
    d.line([500, 498, 500, 516], fill=BROWN, width=4)
    d.arc([468, 500, 500, 532], 0, 180, fill=BROWN, width=4)
    d.arc([500, 500, 532, 532], 0, 180, fill=BROWN, width=4)
    # tongue tip of concentration
    d.rounded_rectangle([486, 522, 514, 544], radius=8, fill=PINK)
    # blush
    ellipse(d, [366, 470, 410, 496], fill=(244, 170, 150))
    ellipse(d, [590, 470, 634, 496], fill=(244, 170, 150))
    # --- arms: right arm lifts the pitcher above the cup ---
    d.line([640, 620, 700, 520], fill=ORANGE, width=52)
    ellipse(d, [676, 448, 724, 496], fill=ORANGE)
    # left arm resting on the counter
    d.line([360, 620, 300, 700], fill=ORANGE, width=52)
    ellipse(d, [272, 676, 328, 724], fill=ORANGE)
    # --- steel milk pitcher in the raised paw ---
    d.rounded_rectangle([636, 380, 744, 470], radius=14, fill=PITCHER,
                        outline=PITCHER_DARK, width=3)
    d.polygon([(636, 396), (600, 420), (636, 428)], fill=PITCHER)
    d.polygon([(636, 396), (600, 420), (636, 428)], outline=PITCHER_DARK)
    d.arc([736, 400, 772, 452], 270, 90, fill=PITCHER_DARK, width=8)
    d.line([648, 396, 732, 396], fill=WHITE, width=4)
    # pitcher highlight
    d.rounded_rectangle([652, 392, 668, 460], radius=6, fill=(220, 226, 232))


def draw_steam(d):
    # gentle steam curls above the cup: smooth sine curves, not zigzags
    import math
    for x0, phase in ((645, 0.0), (690, 1.1), (735, 2.2)):
        pts = []
        for t in range(0, 61, 3):
            y = 622 - t
            x = x0 + 10 * math.sin((t / 60.0) * math.pi * 1.6 + phase)
            pts.append((x, y))
        d.line(pts, fill=(255, 255, 255), width=5)
        d.line(pts, fill=(232, 226, 214), width=2)


def main():
    img = Image.new("RGB", (W, H), WALL)
    d = ImageDraw.Draw(img, "RGBA")
    draw_background(d)
    draw_shiba(d)
    draw_cup(d)
    draw_steam(d)
    draw_counter(d)
    # redraw the cup on top of the counter edge so it sits on the counter
    draw_cup(d)
    draw_steam(d)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, "PNG")
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
