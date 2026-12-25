"""One Image: Grandpa Napping Through His Own Birthday Surprise.

Gate: /output/entry.png, PNG, 1024x1024, at most 1 MiB.
Programmatic flat illustration (Pillow), drawn at 2x and downscaled.
Grandpa sleeps serenely in his armchair, party hat askew, while his
family freezes mid-surprise around him — cake, balloons, confetti,
and everyone whispering so they do not wake him.
"""

import math
import os
import random

from PIL import Image, ImageDraw

S = 2
W = 1024 * S


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def person(d, cx, head_y, skin, hair, shirt, hat_color, hair_style="bun"):
    """Simple flat family member: head, torso, party hat. Returns head centre."""
    r = 52
    # torso
    d.polygon(pts([(cx - 78, head_y + 210), (cx - 58, head_y + 66),
                   (cx + 58, head_y + 66), (cx + 78, head_y + 210)]), fill=shirt)
    # head
    d.ellipse(box(cx - r, head_y - r, cx + r, head_y + r), fill=skin)
    if hair_style == "bun":
        d.pieslice(box(cx - r, head_y - r - 6, cx + r, head_y + r), start=180, end=360, fill=hair)
        d.ellipse(box(cx - 24, head_y - r - 40, cx + 24, head_y - r + 6), fill=hair)
    elif hair_style == "short":
        d.pieslice(box(cx - r, head_y - r - 4, cx + r, head_y + r - 14),
                   start=180, end=360, fill=hair)
    elif hair_style == "curly":
        for dx in (-38, -14, 12, 36):
            d.ellipse(box(cx + dx - 26, head_y - r - 22, cx + dx + 26, head_y - r + 30), fill=hair)
    # wide surprised eyes + O mouth
    for dx in (-20, 20):
        d.ellipse(box(cx + dx - 11, head_y - 8, cx + dx + 11, head_y + 16), fill=(255, 255, 255))
        d.ellipse(box(cx + dx - 5, head_y - 2, cx + dx + 5, head_y + 10), fill=(40, 32, 28))
    d.ellipse(box(cx - 10, head_y + 26, cx + 10, head_y + 48), fill=(140, 72, 60))
    # party hat
    d.polygon(pts([(cx - 34, head_y - r + 8), (cx + 34, head_y - r + 8),
                   (cx + 6, head_y - r - 86)]), fill=hat_color)
    d.ellipse(box(cx - 8, head_y - r - 102, cx + 20, head_y - r - 74), fill=(255, 255, 255))
    return cx, head_y


def draw():
    rng = random.Random(3695401)
    img = Image.new("RGB", (W, W), (250, 238, 216))
    d = ImageDraw.Draw(img, "RGBA")

    # wall + floor
    d.rectangle(box(0, 0, 1024, 720), fill=(250, 238, 216))
    d.rectangle(box(0, 720, 1024, 1024), fill=(198, 148, 100))
    for i in range(6):
        y = 764 + i * 50
        d.line([sc(0), sc(y), sc(1024), sc(y)], fill=(178, 128, 82), width=sc(4))
    # rug
    d.ellipse(box(140, 812, 900, 1012), fill=(178, 92, 92))
    d.ellipse(box(200, 842, 840, 982), fill=(196, 116, 106))

    # bunting across the top (no words, just flags)
    flag_colors = [(232, 96, 96), (248, 188, 80), (96, 176, 140), (96, 144, 216), (196, 120, 200)]
    for row, (y_top, sag) in enumerate([(36, 74), (118, 60)]):
        prev = None
        for i in range(41):
            t = i / 40
            x = -20 + t * 1064
            y = y_top + sag * 4 * t * (1 - t)
            if prev:
                d.line([sc(prev[0]), sc(prev[1]), sc(x), sc(y)], fill=(150, 116, 80), width=sc(4))
            prev = (x, y)
        for i in range(9):
            t = (i + 0.5) / 9
            x = -20 + t * 1064
            y = y_top + sag * 4 * t * (1 - t)
            d.polygon(pts([(x - 34, y), (x + 34, y), (x, y + 66)]),
                      fill=flag_colors[(i + row * 2) % len(flag_colors)])

    # balloons left and right
    def balloon(cx, cy, color):
        d.ellipse(box(cx - 58, cy - 72, cx + 58, cy + 72), fill=color)
        d.ellipse(box(cx - 38, cy - 52, cx - 8, cy - 8), fill=(255, 255, 255, 120))
        d.polygon(pts([(cx - 9, cy + 70), (cx + 9, cy + 70), (cx, cy + 88)]), fill=color)
        for i in range(24):
            t = i / 24
            x = cx + 16 * math.sin(t * 5.2)
            y = cy + 88 + t * 150
            d.ellipse(box(x - 3, y - 3, x + 3, y + 3), fill=(150, 116, 80))
    balloon(104, 300, (232, 96, 96))
    balloon(196, 238, (96, 176, 220))
    balloon(920, 290, (248, 188, 80))
    balloon(836, 222, (150, 200, 120))

    # ---- family, frozen mid-surprise ----
    # left: daughter holding the cake
    person(d, 196, 520, (246, 200, 160), (90, 58, 38), (96, 144, 216), (232, 96, 96), "bun")
    # right: son with finger to lips (shhh)
    person(d, 836, 512, (226, 170, 128), (48, 38, 32), (96, 176, 140), (96, 144, 216), "short")
    # kid peeking from behind chair right, hands on cheeks
    person(d, 748, 606, (250, 210, 170), (60, 42, 30), (248, 188, 80), (196, 120, 200), "curly")
    # arms: daughter's arms forward holding cake tray
    d.line([sc(150), sc(640), sc(258), sc(700)], fill=(96, 144, 216), width=sc(34))
    d.line([sc(246), sc(640), sc(300), sc(696)], fill=(96, 144, 216), width=sc(34))
    # cake on a tray, candles lit, leaning toward grandpa
    d.ellipse(box(140, 700, 348, 734), fill=(180, 184, 192))            # tray
    d.rounded_rectangle(box(172, 628, 316, 708), radius=sc(12), fill=(252, 240, 222))
    d.rounded_rectangle(box(172, 628, 316, 660), radius=sc(12), fill=(240, 140, 160))
    for cx in (204, 244, 284):
        d.rectangle(box(cx - 6, 584, cx + 6, 630), fill=(120, 190, 230))
        d.ellipse(box(cx - 10, 546, cx + 10, 586), fill=(252, 176, 64))   # flame
        d.ellipse(box(cx - 5, 558, cx + 5, 582), fill=(255, 232, 160))
    # son's shhh arm: hand up to mouth
    d.line([sc(782), sc(636), sc(800), sc(572)], fill=(96, 176, 140), width=sc(34))
    d.ellipse(box(776, 540, 820, 592), fill=(226, 170, 128))
    d.line([sc(812), sc(552), sc(826), sc(500)], fill=(206, 148, 106), width=sc(15))
    # son's other arm raised, party blower frozen
    d.line([sc(892), sc(636), sc(950), sc(540)], fill=(96, 176, 140), width=sc(34))
    d.ellipse(box(932, 506, 974, 552), fill=(226, 170, 128))
    d.polygon(pts([(950, 512), (1010, 470), (1018, 496), (962, 538)]), fill=(232, 96, 96))

    # ---- grandpa's armchair, centre ----
    chair = (150, 84, 96)
    chair_dark = (124, 64, 76)
    chair_light = (172, 106, 116)
    d.rounded_rectangle(box(336, 372, 700, 800), radius=sc(70), fill=chair_dark)   # back
    d.rounded_rectangle(box(368, 404, 668, 760), radius=sc(56), fill=chair)
    d.rounded_rectangle(box(300, 600, 420, 830), radius=sc(48), fill=chair_dark)   # arms
    d.rounded_rectangle(box(616, 600, 736, 830), radius=sc(48), fill=chair_dark)
    d.rounded_rectangle(box(316, 584, 404, 668), radius=sc(40), fill=chair_light)
    d.rounded_rectangle(box(632, 584, 720, 668), radius=sc(40), fill=chair_light)
    d.rounded_rectangle(box(404, 724, 632, 830), radius=sc(30), fill=chair_light)  # seat
    d.rectangle(box(356, 824, 398, 878), fill=(96, 64, 38))
    d.rectangle(box(638, 824, 680, 878), fill=(96, 64, 38))

    # ---- grandpa, fast asleep ----
    skin = (246, 202, 164)
    # legs stretched out, slippers on
    d.rounded_rectangle(box(402, 756, 518, 836), radius=sc(36), fill=(104, 116, 140))  # thighs
    d.rounded_rectangle(box(518, 756, 634, 836), radius=sc(36), fill=(96, 108, 132))
    d.polygon(pts([(424, 820), (500, 820), (496, 934), (420, 934)]), fill=(104, 116, 140))  # shins
    d.polygon(pts([(538, 820), (614, 820), (622, 934), (542, 934)]), fill=(96, 108, 132))
    d.ellipse(box(420, 792, 500, 850), fill=(124, 136, 160))  # knees
    d.ellipse(box(536, 792, 616, 850), fill=(116, 128, 152))
    d.rounded_rectangle(box(372, 884, 664, 966), radius=sc(34), fill=chair_dark)  # footrest
    d.rounded_rectangle(box(372, 884, 664, 930), radius=sc(34), fill=chair)
    d.ellipse(box(398, 922, 512, 974), fill=(120, 84, 140))   # slippers
    d.ellipse(box(532, 922, 646, 974), fill=(120, 84, 140))
    d.ellipse(box(398, 922, 512, 952), fill=(146, 108, 166))
    d.ellipse(box(532, 922, 646, 952), fill=(146, 108, 166))
    # cardigan body, belly rising with the nap
    d.polygon(pts([(404, 540), (632, 540), (664, 790), (372, 790)]), fill=(110, 150, 110))
    d.ellipse(box(436, 600, 600, 800), fill=(126, 166, 124))  # belly
    d.polygon(pts([(486, 540), (550, 540), (518, 640)]), fill=(252, 244, 224))  # shirt V
    for y in (656, 706, 756):
        d.ellipse(box(508, y, 528, y + 20), fill=(74, 104, 74))  # buttons
    # arms resting on chair arms, hands limp
    d.line([sc(420), sc(580), sc(360), sc(660)], fill=(110, 150, 110), width=sc(52))
    d.line([sc(616), sc(580), sc(676), sc(660)], fill=(110, 150, 110), width=sc(52))
    d.ellipse(box(330, 640, 392, 700), fill=skin)
    d.ellipse(box(644, 640, 706, 700), fill=skin)
    # head tilted to his left, deeply asleep
    hx, hy = 500, 452
    d.ellipse(box(hx - 86, hy - 88, hx + 86, hy + 92), fill=skin)
    # white hair only on the sides + bald shine
    d.ellipse(box(hx - 96, hy - 40, hx - 52, hy + 62), fill=(246, 246, 242))
    d.ellipse(box(hx + 52, hy - 40, hx + 96, hy + 62), fill=(246, 246, 242))
    d.ellipse(box(hx - 40, hy - 82, hx + 30, hy - 40), fill=(255, 226, 190, 160))
    # big white moustache + beard fringe
    d.ellipse(box(hx - 62, hy + 44, hx + 62, hy + 96), fill=(246, 246, 242))
    d.ellipse(box(hx - 30, hy + 34, hx + 30, hy + 66), fill=skin)
    # closed happy eyes (curved lines), bushy brows
    for dx in (-38, 38):
        d.arc(box(hx + dx - 26, hy - 26, hx + dx + 26, hy + 16), start=15, end=165,
              fill=(90, 66, 50), width=sc(7))
        d.arc(box(hx + dx - 30, hy - 52, hx + dx + 30, hy - 12), start=195, end=345,
              fill=(240, 240, 236), width=sc(13))
    # nose + gentle open snore mouth under moustache
    d.ellipse(box(hx - 16, hy + 6, hx + 16, hy + 44), fill=(238, 186, 146))
    d.ellipse(box(hx - 14, hy + 66, hx + 14, hy + 92), fill=(140, 72, 60))
    # glasses askew, sliding down
    for dx in (-38, 38):
        d.ellipse(box(hx + dx - 34, hy - 34 + (10 if dx > 0 else 0),
                      hx + dx + 34, hy + 34 + (10 if dx > 0 else 0)),
                  outline=(90, 70, 50), width=sc(6))
    d.line([sc(hx - 6), sc(hy - 8), sc(hx + 6), sc(hy + 2)], fill=(90, 70, 50), width=sc(6))
    # party hat slipped sideways on his head (someone placed it gently)
    d.polygon(pts([(hx + 18, hy - 78), (hx + 92, hy - 44), (hx + 108, hy - 152)]),
              fill=(248, 188, 80))
    d.line([sc(hx + 44), sc(hy - 84), sc(hx + 84), sc(hy - 62)], fill=(232, 96, 96), width=sc(12))
    d.ellipse(box(hx + 92, hy - 172, hx + 126, hy - 138), fill=(255, 255, 255))
    # rosy sleeping cheeks
    d.ellipse(box(hx - 78, hy + 22, hx - 38, hy + 54), fill=(246, 168, 140, 150))
    d.ellipse(box(hx + 38, hy + 22, hx + 78, hy + 54), fill=(246, 168, 140, 150))

    # floating Zzz, growing as they rise
    def zee(cx, cy, s, color):
        d.line([sc(cx - s), sc(cy - s), sc(cx + s), sc(cy - s)], fill=color, width=sc(max(5, s // 3)))
        d.line([sc(cx + s), sc(cy - s), sc(cx - s), sc(cy + s)], fill=color, width=sc(max(5, s // 3)))
        d.line([sc(cx - s), sc(cy + s), sc(cx + s), sc(cy + s)], fill=color, width=sc(max(5, s // 3)))
    zee(618, 356, 16, (120, 140, 190))
    zee(664, 292, 24, (104, 128, 186))
    zee(724, 210, 34, (88, 114, 180))

    # confetti frozen mid-air everywhere except on grandpa
    for _ in range(130):
        x, y = rng.uniform(20, 1004), rng.uniform(150, 760)
        if 380 < x < 660 and 330 < y < 820:
            continue  # keep the sleeper pristine
        c = flag_colors[rng.randrange(len(flag_colors))]
        a = rng.uniform(0, math.tau)
        dx, dy = 11 * math.cos(a), 11 * math.sin(a)
        d.line([sc(x - dx), sc(y - dy), sc(x + dx), sc(y + dy)], fill=c, width=sc(7))

    img = img.resize((1024, 1024), Image.LANCZOS)
    return img


def main() -> None:
    img = draw()
    assert img.size == (1024, 1024)
    out = os.environ.get("ENTRY_OUT", "/output/entry.png")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    img.save(out, "PNG", optimize=True)
    size = os.path.getsize(out)
    assert size <= 1_048_576, size
    print(f"wrote {out} 1024x1024 PNG {size} bytes")


if __name__ == "__main__":
    main()

# Creative note: Calm centre, chaos around it — grandpa asleep with
# askew glasses, a party hat someone placed on him mid-nap and Zzz
# rising, while the family freezes between shouting and whispering:
# lit cake held out, finger to lips, confetti hanging in the air.
