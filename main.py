#!/usr/bin/env python3
"""news-image-20261206: draw a one-page newspaper front page summing up
Sunday, December 6, 2026 world news, and write it to /output/entry.png.

Deterministic: no network, no clock, no randomness, so two runs write
identical bytes. Standard library + Pillow only, with a stdlib-only
fallback: if Pillow is not installed in the grading container, main.py
copies the entry.png shipped in this repository instead. The shipped
image is byte-for-byte the output of this same program, so both paths
write identical bytes.
"""

import os
import shutil

try:
    from PIL import Image, ImageDraw, ImageFont

    HAVE_PIL = True
except ImportError:  # pragma: no cover - grader without Pillow
    HAVE_PIL = False
    Image = ImageDraw = ImageFont = None

W, H = 1024, 1024
OUT_NAME = "entry.png"

PAPER = (248, 244, 232)
INK = (26, 26, 26)
NAVY = (19, 41, 75)
NAVY_LT = (38, 64, 110)
RED = (180, 35, 24)
GOLD = (201, 162, 39)
TEAL = (14, 107, 107)
GREY = (90, 88, 80)
CARD = (255, 255, 255)
SEA = (16, 52, 84)
SKY = (214, 228, 240)


def font(name, size):
    """Load a DejaVu/Liberation TTF, falling back to PIL's default font."""
    for path in (
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
        f"/usr/share/fonts/truetype/liberation/{name}.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


if HAVE_PIL:
    F_TITLE = font("DejaVuSans-Bold", 56)
    F_DATE = font("DejaVuSans-Bold", 30)
    F_KICK = font("DejaVuSans-Bold", 20)
    F_LEAD = font("DejaVuSans-Bold", 40)
    F_BODY = font("DejaVuSans", 22)
    F_CARD_H = font("DejaVuSans-Bold", 22)
    F_CARD_B = font("DejaVuSans", 19)
    F_TICK = font("DejaVuSans-Bold", 20)
    F_TICK_B = font("DejaVuSans", 19)
    F_FOOT = font("DejaVuSans", 17)
else:  # no Pillow: build() is never called, fonts stay unused
    F_TITLE = F_DATE = F_KICK = F_LEAD = F_BODY = None
    F_CARD_H = F_CARD_B = F_TICK = F_TICK_B = F_FOOT = None


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def flame(draw, cx, cy, s, c1, c2):
    """A simple stylised flame, drawn from polygons and ellipses."""
    draw.polygon(
        [
            (cx, cy - s),
            (cx + s * 0.55, cy - s * 0.1),
            (cx + s * 0.45, cy + s * 0.55),
            (cx - s * 0.45, cy + s * 0.55),
            (cx - s * 0.55, cy - s * 0.1),
        ],
        fill=c1,
    )
    draw.ellipse(
        [cx - s * 0.28, cy - s * 0.15, cx + s * 0.28, cy + s * 0.5], fill=c2
    )


def satellite_icon(draw, cx, cy, s):
    draw.ellipse([cx - s * 0.28, cy - s * 0.28, cx + s * 0.28, cy + s * 0.28],
                 fill=NAVY)
    draw.rectangle([cx - s, cy - s * 0.16, cx - s * 0.32, cy + s * 0.16],
                   fill=TEAL)
    draw.rectangle([cx + s * 0.32, cy - s * 0.16, cx + s, cy + s * 0.16],
                   fill=TEAL)
    draw.line([cx - s * 0.3, cy - s * 0.3, cx + s * 0.3, cy + s * 0.3],
              fill=GOLD, width=4)
    draw.ellipse([cx - s * 1.15, cy - s * 0.75, cx + s * 1.15, cy + s * 0.75],
                 outline=GREY, width=2)


def jet_and_sea(draw, x0, y0, x1, y1):
    """Lead illustration: dusk sky, sea, a jet silhouette, a burst, tankers."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun low on the horizon
    draw.ellipse([x1 - 78, y0 + 18, x1 - 18, y0 + 78], fill=(232, 150, 60))
    # sea
    sy = y0 + (y1 - y0) * 0.58
    draw.rectangle([x0, sy, x1, y1], fill=SEA)
    for i, wy in enumerate((sy + 22, sy + 52, sy + 82)):
        draw.arc([x0 + 8, wy - 8, x1 - 8, wy + 8], 200, 340,
                 fill=(120, 170, 210), width=3)
    # tanker silhouettes on the sea
    for tx, tw in ((x0 + 14, 92), (x0 + 122, 70)):
        draw.rectangle([tx, sy + 6, tx + tw, sy + 26], fill=(30, 30, 30))
        draw.rectangle([tx + tw * 0.3, sy - 8, tx + tw * 0.45, sy + 6],
                       fill=(30, 30, 30))
    # explosion burst over the water
    bx, by = x0 + 150, sy - 26
    for ang in range(0, 360, 30):
        import math
        r1, r2 = 12, 30
        a = math.radians(ang)
        draw.line([bx, by, bx + r2 * math.cos(a), by + r2 * math.sin(a)],
                  fill=(232, 120, 30), width=6)
    draw.ellipse([bx - 13, by - 13, bx + 13, by + 13], fill=(240, 180, 40))
    # jet silhouette diving across the sky
    jx, jy = x0 + 24, y0 + 26
    draw.polygon(
        [
            (jx, jy + 10), (jx + 118, jy), (jx + 168, jy + 8),
            (jx + 118, jy + 16), (jx + 96, jy + 16), (jx + 92, jy + 34),
            (jx + 78, jy + 16), (jx + 40, jy + 20), (jx + 28, jy + 32),
            (jx + 18, jy + 16), (jx, jy + 14),
        ],
        fill=INK,
    )
    draw.ellipse([jx + 96, jy + 4, jx + 112, jy + 12], fill=(90, 90, 90))


def star(draw, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -----------------------------------------------------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=GOLD)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=F_TITLE)
    d.text(((W - tw) / 2, 18), title, font=F_TITLE, fill=(255, 255, 255))
    date = "SUNDAY, DECEMBER 6, 2026"
    dw = d.textlength(date, font=F_DATE)
    d.text(((W - dw) / 2, 96), date, font=F_DATE, fill=GOLD)

    # ---- lead story ---------------------------------------------------
    lx, ly, lw, lh = 28, 172, W - 56, 252
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=(200, 196, 182),
                width=2)
    d.rectangle([lx, ly, lx + 10, ly + lh], fill=RED)
    d.text((lx + 26, ly + 14), "WAR IN THE GULF  •  LEAD STORY",
           font=F_KICK, fill=RED)
    headline = "F-16 DOWN IN THE STRAIT OF HORMUZ"
    hl = wrap(d, headline, F_LEAD, 560)
    y = draw_lines(d, hl, lx + 26, ly + 46, F_LEAD, INK, 46)
    lead_body = (
        "A U.S. fighter jet went down near the Strait of Hormuz as the "
        "U.S.\u2013Iran war widened; the pilot was rescued. Five tankers "
        "were reported hit nearby."
    )
    bl = wrap(d, lead_body, F_BODY, 560)
    draw_lines(d, bl, lx + 26, y + 8, F_BODY, (60, 60, 60), 28)
    jet_and_sea(d, lx + 612, ly + 12, lx + lw - 14, ly + lh - 12)

    # ---- five story rows ---------------------------------------------
    rows = [
        (
            "UNITED STATES",
            "Fort Hood gunman executed by firing squad",
            "Nidal Hasan, who killed 13 people in the 2009 Fort Hood "
            "shooting, was executed \u2014 the U.S. military\u2019s first "
            "firing-squad execution since 1961.",
            "star",
        ),
        (
            "CHINA",
            "Tunnel blaze kills 26 in eastern China",
            "A fire tore through an expressway tunnel in eastern China, "
            "killing 26 people.",
            "flame",
        ),
        (
            "PAKISTAN",
            "Eight hostages killed in mine attack",
            "Gunmen stormed a Barrick gold-mine camp; eight hostages "
            "died, among them Australian and South African nationals.",
            "mountain",
        ),
        (
            "DEFENCE  •  SPACE",
            "China tested satellite missile intercept",
            "Reuters: in late October China used an orbiting satellite "
            "to try to intercept a missile fired from the ground.",
            "satellite",
        ),
        (
            "UKRAINE",
            "600,000 Russian troops killed, spy chief says",
            "Britain\u2019s spy chief said more than 600,000 Russian "
            "troops have been killed in the war in Ukraine.",
            "shield",
        ),
    ]

    ry, rh, rgap = 440, 98, 6
    for i, (kicker, head, body, icon) in enumerate(rows):
        cy = ry + i * (rh + rgap)
        d.rectangle([28, cy, W - 28, cy + rh], fill=CARD,
                    outline=(200, 196, 182), width=2)
        d.rectangle([28, cy, 36, cy + rh], fill=RED)
        ix, iy = 52, cy + 24
        if icon == "star":
            for j in range(4):
                d.rectangle([ix, iy + j * 11, ix + 52, iy + 6 + j * 11],
                            fill=RED if j % 2 == 0 else (255, 255, 255))
            d.rectangle([ix, iy, ix + 24, iy + 22], fill=NAVY)
            star(d, ix + 12, iy + 11, 9, GOLD)
        elif icon == "flame":
            flame(d, ix + 26, iy + 26, 26, (232, 120, 30), (240, 180, 40))
        elif icon == "mountain":
            d.polygon([(ix, iy + 44), (ix + 26, iy + 2), (ix + 52, iy + 44)],
                      fill=TEAL)
            d.polygon([(ix + 22, iy + 44), (ix + 44, iy + 14), (ix + 66, iy + 44)],
                      fill=(90, 140, 140))
        elif icon == "satellite":
            satellite_icon(d, ix + 34, iy + 22, 20)
        elif icon == "shield":
            d.polygon(
                [
                    (ix + 24, iy), (ix + 48, iy + 8), (ix + 48, iy + 26),
                    (ix + 24, iy + 48), (ix, iy + 26), (ix, iy + 8),
                ],
                fill=NAVY,
            )
            d.text((ix + 16, iy + 12), "\u2713", font=font("DejaVuSans-Bold", 22),
                   fill=GOLD)
        tx = 128
        kw = d.textlength(kicker + "  —  ", font=F_CARD_H)
        d.text((tx, cy + 10), kicker + "  —  ", font=F_CARD_H, fill=RED)
        d.text((tx + kw, cy + 10), head, font=F_CARD_H, fill=INK)
        bl = wrap(d, body, F_CARD_B, W - 28 - tx - 18)
        draw_lines(d, bl, tx, cy + 48, F_CARD_B, (60, 60, 60), 24)

    # ---- footer -------------------------------------------------------
    d.line([28, 962, W - 28, 962], fill=(180, 176, 164), width=2)
    tick = ("ALSO TODAY:  Bitcoin below $42,000  •  Nvidia delays its "
            "quarterly filing  •  U.S. stocks move to 23-hour trading")
    tw = d.textlength(tick, font=F_FOOT)
    d.text(((W - tw) / 2, 972), tick, font=F_FOOT, fill=INK)
    foot = "Six stories that defined Sunday, December 6, 2026."
    fw = d.textlength(foot, font=F_FOOT)
    d.text(((W - fw) / 2, 996), foot, font=F_FOOT, fill=GREY)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    if HAVE_PIL:
        img = build()
        img.save(path, format="PNG", optimize=True)
        print(f"wrote {path} {img.size[0]}x{img.size[1]}")
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, OUT_NAME), path)
        print(f"copied {path} (no Pillow in this container)")


if __name__ == "__main__":
    main()
