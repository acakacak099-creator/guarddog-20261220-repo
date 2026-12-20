#!/usr/bin/env python3
"""Wordless sight gag: the guard dog boosts the snack thief himself."""
import os
from PIL import Image, ImageDraw

W = H = 1024
OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def ell(d, box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def circ(d, cx, cy, r, fill, outline=None, width=1):
    ell(d, [cx - r, cy - r, cx + r, cy + r], fill, outline, width)


def line(d, pts, fill, width=8):
    d.line(pts, fill=fill, width=width, joint="curve")
    for x, y in (pts[0], pts[-1]):
        circ(d, x, y, width // 2, fill)


def star(d, cx, cy, r, fill):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=fill)


def cookie(d, cx, cy, r):
    circ(d, cx, cy, r, (196, 132, 66), (120, 72, 32), 3)
    for dx, dy in [(-0.4, -0.2), (0.3, -0.45), (0.05, 0.25), (-0.25, 0.5), (0.5, 0.35)]:
        circ(d, cx + dx * r, cy + dy * r, max(3, r // 6), (74, 42, 24))


def draw():
    img = Image.new("RGB", (W, H), (250, 226, 178))
    d = ImageDraw.Draw(img, "RGBA")

    # kitchen wall tiles + floor
    for x in range(0, W, 128):
        line(d, [(x, 0), (x, 700)], (238, 205, 150), 3)
    for y in range(0, 700, 128):
        line(d, [(0, y), (W, y)], (238, 205, 150), 3)
    d.rectangle([0, 700, W, H], fill=(172, 112, 70))
    for x in range(-200, W, 170):
        line(d, [(x, H), (x + 120, 700)], (146, 90, 54), 5)

    # night window, moon, stars (no words anywhere)
    d.rounded_rectangle([60, 60, 330, 330], 24, fill=(38, 52, 96), outline=(120, 78, 44), width=14)
    line(d, [(195, 60), (195, 330)], (120, 78, 44), 10)
    line(d, [(60, 195), (330, 195)], (120, 78, 44), 10)
    circ(d, 255, 125, 42, (250, 240, 190))
    circ(d, 275, 112, 38, (38, 52, 96))
    for x, y in [(105, 105), (140, 255), (285, 265), (105, 160)]:
        star(d, x, y, 13, (255, 244, 190))

    # counter on the right with cabinets
    d.rectangle([560, 600, W, 660], fill=(120, 78, 44))
    d.rectangle([580, 660, W, H], fill=(96, 140, 140))
    for x in (700, 845):
        d.rounded_rectangle([x, 700, x + 120, 950], 16, outline=(70, 108, 108), width=8)
        circ(d, x + 18, 825, 9, (240, 200, 90))
    # snack shelf loot on counter: jar, cheese, cupcakes
    d.rounded_rectangle([790, 400, 960, 605], 40, fill=(205, 232, 238), outline=(110, 150, 160), width=8)
    for cx, cy, r in [(845, 545, 42), (910, 560, 38), (880, 485, 40), (830, 465, 30)]:
        cookie(d, cx, cy, r)
    d.rounded_rectangle([775, 368, 975, 412], 18, fill=(196, 70, 60), outline=(140, 44, 38), width=6)
    circ(d, 875, 362, 20, (140, 44, 38))
    # tipped cupcake tray
    d.polygon([(600, 600), (760, 600), (735, 555), (625, 555)], fill=(190, 190, 200))
    for cx in (645, 695, 740):
        d.polygon([(cx - 26, 560), (cx + 26, 560), (cx + 16, 515), (cx - 16, 515)], fill=(240, 170, 90))
        ell(d, [cx - 30, 478, cx + 30, 528], (245, 130, 170))
        circ(d, cx, 478, 11, (210, 40, 60))

    # ---- the world's worst guard dog, beaming with pride ----
    gold, dark, cream = (232, 168, 84), (150, 96, 44), (252, 230, 190)
    # wagging tail with motion arcs
    line(d, [(205, 760), (110, 700), (85, 590)], gold, 46)
    circ(d, 85, 580, 30, cream)
    for r in (70, 105):
        d.arc([85 - r, 580 - r, 85 + r, 580 + r], 200, 300, fill=(150, 96, 44), width=7)
    # body + belly + hind feet
    ell(d, [180, 520, 520, 950], gold, dark, 6)
    ell(d, [255, 640, 455, 925], cream)
    ell(d, [185, 915, 330, 985], gold, dark, 6)
    ell(d, [390, 915, 540, 985], gold, dark, 6)
    for x in (245, 285, 455, 495):
        line(d, [(x, 940), (x, 968)], dark, 6)
    # head
    ell(d, [150, 250, 470, 560], gold, dark, 6)
    ell(d, [140, 280, 235, 520], dark)          # floppy ear L
    ell(d, [385, 280, 480, 520], dark)          # floppy ear R
    ell(d, [225, 400, 405, 545], cream)         # muzzle
    ell(d, [275, 405, 360, 465], (60, 40, 40))  # nose
    ell(d, [292, 412, 330, 435], (255, 255, 255))
    # huge dopey grin + tongue lolling out past the collar
    d.arc([235, 425, 400, 550], 10, 170, fill=(90, 50, 30), width=12)
    d.rounded_rectangle([345, 485, 432, 645], 40, fill=(245, 120, 150), outline=(200, 80, 110), width=5)
    line(d, [(389, 515), (389, 615)], (200, 80, 110), 5)
    # blissful closed eyes, raised brows
    d.arc([205, 330, 285, 400], 200, 340, fill=(60, 40, 30), width=11)
    d.arc([340, 330, 420, 400], 200, 340, fill=(60, 40, 30), width=11)
    d.arc([210, 300, 285, 355], 205, 335, fill=dark, width=8)
    d.arc([340, 300, 415, 355], 205, 335, fill=dark, width=8)
    ell(d, [185, 430, 250, 485], (245, 150, 130, 160))  # blush
    ell(d, [385, 430, 450, 485], (245, 150, 130, 160))
    # guard collar with a star badge (wordless)
    d.rounded_rectangle([215, 520, 420, 575], 24, fill=(196, 70, 60), outline=(140, 44, 38), width=5)
    circ(d, 318, 585, 34, (250, 205, 80), (180, 135, 40), 5)
    star(d, 318, 585, 22, (196, 120, 40))

    # ---- tiny raccoon thief, boosted skyward by both dog paws ----
    grey, grey_d = (140, 148, 160), (80, 88, 102)
    # striped tail curling behind
    line(d, [(655, 470), (590, 520), (565, 440)], grey, 44)
    for x, y in [(600, 500), (578, 462)]:
        circ(d, x, y, 24, grey_d)
    # body tilted toward the jar
    ell(d, [620, 330, 800, 540], grey, grey_d, 6)
    ell(d, [665, 405, 775, 525], (225, 228, 232))
    # head with bandit mask + stuffed cheeks
    circ(d, 745, 320, 82, grey, grey_d, 6)
    d.polygon([(690, 255), (715, 195), (745, 250)], fill=grey, outline=grey_d)
    d.polygon([(770, 250), (805, 195), (822, 262)], fill=grey, outline=grey_d)
    circ(d, 717, 228, 13, (245, 170, 180))
    circ(d, 798, 230, 13, (245, 170, 180))
    ell(d, [668, 285, 825, 355], (52, 56, 68))          # mask
    circ(d, 715, 318, 15, (255, 255, 255))
    circ(d, 778, 318, 15, (255, 255, 255))
    circ(d, 720, 320, 7, (30, 30, 40))
    circ(d, 783, 320, 7, (30, 30, 40))
    ell(d, [700, 345, 800, 420], (240, 240, 242))        # muzzle + cheeks
    circ(d, 705, 385, 30, (240, 240, 242))
    circ(d, 798, 385, 30, (240, 240, 242))
    ell(d, [735, 352, 772, 382], (40, 36, 44))           # nose
    d.arc([725, 375, 785, 420], 20, 160, fill=(60, 50, 50), width=7)  # smug grin
    cookie(d, 672, 405, 26)                              # cookie in cheek paw
    # arms: one reaching into jar, one clutching loot
    line(d, [(775, 400), (855, 420)], grey, 34)
    circ(d, 862, 422, 20, grey_d)
    line(d, [(650, 420), (600, 480)], grey, 34)
    cookie(d, 592, 492, 34)
    # dangling feet
    ell(d, [640, 520, 705, 565], grey_d)
    ell(d, [735, 525, 800, 570], grey_d)

    # dog front legs stretched up, paws cupped under the raccoon
    line(d, [(430, 680), (585, 545)], gold, 58)
    line(d, [(455, 740), (660, 565)], gold, 58)
    ell(d, [545, 500, 655, 575], gold, dark, 6)   # paw L under raccoon
    ell(d, [625, 530, 735, 605], gold, dark, 6)   # paw R under raccoon
    for x in (580, 612, 665, 697):
        line(d, [(x, 512), (x, 540)], dark, 6)

    # flying crumbs + sparkle of triumph
    for x, y, r in [(560, 350, 10), (520, 430, 8), (880, 300, 9), (620, 260, 8), (500, 300, 7)]:
        circ(d, x, y, r, (196, 132, 66))
    for x, y in [(540, 180), (905, 210), (470, 120)]:
        star(d, x, y, 20, (250, 205, 80))
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, "entry.png")
    draw().save(path, "PNG", optimize=True)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
