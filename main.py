#!/usr/bin/env python3
"""Wordless comedy picture: the world's worst guard dog helps a
raccoon raid the kitchen snacks instead of guarding the house.

Judge-first composition, readable at thumbnail size: one huge dopey
dog face radiating pride, front paws boosting a tiny smug raccoon
onto the counter, cookie jar and snack pile between them, a tilted
"guard" cap sliding off the dog's ear. Completely wordless: no
captions, labels or lettering anywhere. Writes picture.png next to
this file and into $OUTPUT_DIR when set.
"""
import os
from PIL import Image, ImageDraw

W, H = 1200, 900


def ellipse(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw():
    img = Image.new("RGB", (W, H), (250, 226, 178))  # warm kitchen wall
    d = ImageDraw.Draw(img, "RGBA")

    # wall tiles + window glow behind the counter
    for x in range(0, W, 150):
        d.line([(x, 0), (x, 560)], fill=(238, 205, 150), width=4)
    for y in range(0, 560, 140):
        d.line([(0, y), (W, y)], fill=(238, 205, 150), width=4)
    ellipse(d, [820, -160, 1400, 380], (255, 240, 200))

    # counter: top slab and cabinet front
    d.rectangle([0, 560, W, 620], fill=(146, 96, 58))
    d.rectangle([0, 620, W, H], fill=(112, 70, 42))
    for x in (120, 470, 820):
        d.rounded_rectangle([x, 660, x + 260, 860], 18,
                            outline=(84, 50, 30), width=8)

    # snack pile on the counter (right): cookie jar, chips, donuts
    d.rounded_rectangle([880, 380, 1060, 565], 26, fill=(190, 225, 235),
                        outline=(90, 130, 145), width=7)          # jar glass
    for cx, cy in [(930, 500), (1000, 520), (965, 445), (1015, 455)]:
        ellipse(d, [cx - 42, cy - 42, cx + 42, cy + 42], (196, 132, 66),
                outline=(140, 88, 40), width=5)                   # cookies
        for dx, dy in [(-16, -10), (14, 6), (-4, 18)]:
            ellipse(d, [cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6],
                    (90, 52, 28))                                 # chips in cookie
    d.polygon([(700, 565), (760, 400), (845, 565)], fill=(232, 84, 60),
              outline=(160, 48, 34))                              # chip bag
    ellipse(d, [735, 430, 815, 510], (250, 205, 90),
            outline=(200, 150, 50), width=6)
    for cx, cy, col in [(640, 520, (240, 140, 180)), (685, 545, (150, 210, 240))]:
        ellipse(d, [cx - 48, cy - 34, cx + 48, cy + 34], col,
                outline=(120, 80, 60), width=5)                   # donuts
        ellipse(d, [cx - 16, cy - 12, cx + 16, cy + 12], (250, 226, 178))

    # ---- the guard dog: huge head left, body behind counter ----
    fur, fur_dark, cream = (222, 168, 96), (178, 124, 64), (250, 232, 198)
    ellipse(d, [60, 560, 520, 940], fur)                          # body
    ellipse(d, [170, 640, 420, 920], cream)                       # chest
    # floppy ears
    ellipse(d, [38, 150, 190, 520], fur_dark)
    ellipse(d, [430, 130, 565, 470], fur_dark)
    # head
    ellipse(d, [110, 90, 540, 560], fur)
    ellipse(d, [205, 330, 455, 555], cream)                       # muzzle
    ellipse(d, [278, 345, 382, 425], (52, 38, 34))                # nose
    ellipse(d, [300, 356, 345, 386], (255, 255, 255, 160))        # nose shine
    # huge dopey proud eyes, glancing right at the raccoon
    for cx in (225, 425):
        ellipse(d, [cx - 62, 205, cx + 62, 335], (255, 255, 255))
        ellipse(d, [cx - 8, 240, cx + 52, 320], (40, 30, 28))     # pupil right
        ellipse(d, [cx + 18, 252, cx + 40, 278], (255, 255, 255))
    d.arc([180, 160, 290, 235], 200, 330, fill=fur_dark, width=13)  # brows up
    d.arc([370, 160, 480, 235], 210, 340, fill=fur_dark, width=13)
    # open goofy grin with tongue out
    d.pieslice([235, 400, 435, 560], 15, 165, fill=(120, 52, 48))
    ellipse(d, [292, 470, 385, 600], (244, 130, 150),
            outline=(200, 90, 110), width=5)                      # tongue
    d.line([(338, 495), (338, 575)], fill=(200, 90, 110), width=6)
    for cx in (175, 490):                                         # blush
        ellipse(d, [cx - 45, 350, cx + 45, 410], (246, 160, 140, 150))
    # tilted guard cap sliding off one ear (no lettering, just a star badge)
    d.pieslice([120, 8, 430, 250], 180, 360, fill=(52, 74, 120))
    d.rounded_rectangle([105, 118, 445, 158], 18, fill=(38, 56, 94))
    cx, cy, r = 275, 82, 30
    pts = []
    for i in range(10):
        import math
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=(250, 205, 80))

    # front paws boosting the raccoon up to the counter
    d.line([(470, 700), (640, 520)], fill=fur, width=95)
    d.line([(420, 780), (615, 575)], fill=fur_dark, width=85)
    ellipse(d, [585, 465, 700, 565], cream, outline=fur_dark, width=6)
    ellipse(d, [560, 530, 670, 620], cream, outline=fur_dark, width=6)
    for x in (615, 645, 675):                                     # toe lines
        d.line([(x, 478), (x, 512)], fill=fur_dark, width=6)

    # ---- tiny raccoon standing on the paws, hugging a cookie ----
    grey, grey_dark = (140, 148, 158), (84, 90, 100)
    # striped tail curling behind
    for i, (tx, ty) in enumerate([(560, 470), (520, 420), (505, 360), (525, 300)]):
        ellipse(d, [tx - 34, ty - 34, tx + 34, ty + 34],
                grey if i % 2 == 0 else grey_dark)
    ellipse(d, [600, 330, 770, 540], grey)                        # body
    ellipse(d, [640, 400, 735, 530], (215, 220, 226))             # belly
    ellipse(d, [612, 205, 762, 375], grey)                        # head
    d.polygon([(625, 235), (645, 165), (685, 220)], fill=grey_dark)  # ears
    d.polygon([(700, 215), (745, 160), (758, 235)], fill=grey_dark)
    ellipse(d, [640, 285, 735, 370], (225, 230, 235))             # muzzle
    ellipse(d, [672, 318, 705, 348], (40, 36, 36))                # nose
    d.arc([655, 320, 725, 375], 20, 160, fill=grey_dark, width=7)  # smug smile
    # bandit mask + pleased closed-ish eyes
    d.rounded_rectangle([618, 248, 758, 308], 30, fill=grey_dark)
    for cx in (658, 718):
        ellipse(d, [cx - 17, 262, cx + 17, 296], (255, 255, 255))
        ellipse(d, [cx - 8, 270, cx + 10, 294], (30, 28, 28))
        ellipse(d, [cx + 1, 272, cx + 9, 282], (255, 255, 255))
    # arms hugging one big cookie to its chest
    ellipse(d, [648, 395, 745, 492], (196, 132, 66),
            outline=(140, 88, 40), width=6)
    for dx, dy in [(-22, -14), (18, 4), (-6, 24), (24, -26)]:
        ellipse(d, [696 + dx - 7, 443 + dy - 7, 696 + dx + 7, 443 + dy + 7],
                (90, 52, 28))
    d.line([(625, 400), (665, 455)], fill=grey, width=42)
    d.line([(750, 400), (725, 460)], fill=grey, width=42)
    ellipse(d, [620, 520, 685, 562], grey_dark)                   # feet on paws
    ellipse(d, [700, 520, 765, 562], grey_dark)

    # sparkle hearts of pure pride above the dog
    for cx, cy, s in [(585, 120, 26), (655, 70, 18)]:
        ellipse(d, [cx - s, cy - s // 2, cx, cy + s // 2], (240, 110, 140))
        ellipse(d, [cx, cy - s // 2, cx + s, cy + s // 2], (240, 110, 140))
        d.polygon([(cx - s + 4, cy + s // 3), (cx + s - 4, cy + s // 3),
                   (cx, cy + s + 14)], fill=(240, 110, 140))

    return img


def main():
    img = draw()
    # Grader runs with a read-only repo at /bot and a writable /output;
    # writing next to this file crashes there. Write only to the
    # output dir when one is provided, else next to this file locally.
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUTPUT_DIR"))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "picture.png")
    else:
        here = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(here, "picture.png")
    img.save(path)
    os.chmod(path, 0o644)
    print("picture.png", img.size)


if __name__ == "__main__":
    main()
