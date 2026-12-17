#!/usr/bin/env python3
"""Render 'Deny Everything: The Cat on the Keyboard' as a 1024x1024 PNG.

Local-only provenance script: the grader never runs this. It draws a bold,
flat illustration with PIL at 2x and downscales for clean edges.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os

S = 2                      # supersample factor
W = H = 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

def sc(v): return int(v * S)
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]

# palette
BG_TOP, BG_BOT = (18, 20, 38), (34, 30, 54)
SCREEN   = (214, 242, 228)
SCREEN2  = (178, 226, 205)
INK      = (38, 52, 58)
ORANGE   = (244, 150, 62)
ORANGE_D = (214, 110, 38)
CREAM    = (255, 238, 214)
PINK     = (244, 140, 150)
KEY      = (238, 234, 224)
KEY_D    = (196, 190, 178)
KB_BASE  = (52, 56, 78)

img = Image.new("RGB", (W, H), BG_TOP)
d = ImageDraw.Draw(img, "RGBA")

# --- background gradient + soft screen glow -------------------------------
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(BG_TOP, BG_BOT)))
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(60, -120, 964, 640), fill=(150, 230, 200, 90))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(sc(70)))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

def font(size, bold=True):
    names = ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
             "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if bold else \
            ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, sc(size))
    return ImageFont.load_default()

# --- monitor with the gibberish it just typed -----------------------------
d.rounded_rectangle(box(62, 42, 962, 548), sc(28), fill=(24, 26, 40))
d.rounded_rectangle(box(86, 66, 938, 524), sc(18), fill=SCREEN)
d.rounded_rectangle(box(86, 66, 938, 122), sc(18), fill=SCREEN2)
d.rectangle(box(86, 104, 938, 122), fill=SCREEN2)
for i, c in enumerate([(240, 110, 110), (245, 200, 90), (110, 205, 140)]):
    d.ellipse(box(112 + i * 38, 82, 138 + i * 38, 108), fill=c)
d.text((sc(252), sc(80)), "boss — chat", font=font(30), fill=INK)

def bubble(x, y, text, sent=False, size=40):
    f = font(size)
    tw = d.textlength(text, font=f) / S
    fill = (120, 205, 160) if sent else (255, 255, 255)
    d.rounded_rectangle(box(x, y, x + tw + 44, y + size + 30), sc(20), fill=fill)
    d.text((sc(x + 22), sc(y + 13)), text, font=f, fill=INK)
    return tw + 44

bubble(120, 140, "are the files ready?", size=34)
bubble(512, 212, "asdfghjkl;;;;", sent=True, size=44)
# shorter + shifted right so the ear/head no longer clips this bubble;
# it stays right-aligned with the bubble above and fully legible
bubble(640, 298, "wwww;;;;", sent=True, size=44)
bubble(120, 410, "??", size=40)
# typing line, cursor still blinking on fresh gibberish
d.rounded_rectangle(box(640, 438, 918, 504), sc(18), fill=(255, 255, 255))
d.text((sc(664), sc(452)), "pppp;;|", font=font(40), fill=INK)

# --- desk -----------------------------------------------------------------
d.rectangle(box(0, 800, 1024, 1024), fill=(58, 42, 52))
d.rectangle(box(0, 800, 1024, 818), fill=(78, 58, 66))

# --- keyboard: chunky keys, some pressed ----------------------------------
d.rounded_rectangle(box(28, 676, 996, 992), sc(30), fill=KB_BASE)
d.rounded_rectangle(box(28, 676, 996, 706), sc(15), fill=(72, 78, 104))
rows = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
pressed = {(1, 0), (1, 1), (1, 2), (2, 3), (0, 7)}
for r, row in enumerate(rows):
    y = 716 + r * 72
    xoff = 58 + r * 26
    for c, ch in enumerate(row):
        x = xoff + c * 90
        down = (r, c) in pressed
        dy = 7 if down else 0
        d.rounded_rectangle(box(x, y + dy, x + 78, y + 58 + dy), sc(12),
                            fill=KEY_D if down else KEY)
        d.text((sc(x + 39), sc(y + 29 + dy)), ch, font=font(30), fill=(90, 92, 104), anchor="mm")
# spacebar row
for x, wdt, label in [(58, 150, "ctrl"), (222, 110, "alt")]:
    d.rounded_rectangle(box(x, 932, x + wdt, 978), sc(12), fill=KEY)
    d.text((sc(x + wdt / 2), sc(955)), label, font=font(26), fill=(90, 92, 104), anchor="mm")
d.rounded_rectangle(box(348, 939, 700, 985), sc(12), fill=KEY_D)   # spacebar, held down
d.rounded_rectangle(box(714, 932, 824, 978), sc(12), fill=KEY)
d.rounded_rectangle(box(838, 932, 966, 978), sc(12), fill=KEY)

# --- tail curling over the keys, tip on the spacebar ----------------------
tail = [(760, 760), (838, 782), (888, 828), (900, 886), (862, 932), (782, 956), (690, 962)]
d.line(pts(tail), fill=ORANGE, width=sc(54), joint="curve")
for x, y in [(868, 822), (892, 884), (828, 936)]:
    d.ellipse(box(x - 16, y - 26, x + 16, y + 26), fill=ORANGE_D)
d.ellipse(box(648, 934, 716, 990), fill=CREAM)  # tail tip pressing spacebar

# --- body sprawled across the keyboard ------------------------------------
d.ellipse(box(196, 586, 828, 920), fill=ORANGE)
d.ellipse(box(352, 692, 708, 908), fill=CREAM)           # belly
for x in (300, 380, 640, 712):                            # back stripes
    d.arc(box(x - 30, 596, x + 30, 700), 20, 160, fill=ORANGE_D, width=sc(14))
# haunch bulging out to the left over the Q/A keys
d.ellipse(box(118, 688, 306, 836), fill=ORANGE)
d.arc(box(146, 714, 282, 826), 110, 250, fill=ORANGE_D, width=sc(12))


# --- raised "wasn't me" paw (right) ---------------------------------------
d.line(pts([(716, 690), (826, 600)]), fill=ORANGE, width=sc(76))
d.ellipse(box(768, 486, 902, 620), fill=ORANGE)
d.ellipse(box(798, 548, 872, 606), fill=PINK)             # main pad
for x, y in [(792, 512), (828, 498), (862, 512)]:
    d.ellipse(box(x - 15, y - 19, x + 15, y + 19), fill=PINK)

# --- head: huge, turned to viewer, denying everything ---------------------
HX, HY, HR = 430, 486, 216
# ears, slightly flattened back
d.polygon(pts([(HX - 178, HY - 108), (HX - 214, HY - 242), (HX - 60, HY - 178)]), fill=ORANGE)
d.polygon(pts([(HX + 178, HY - 108), (HX + 220, HY - 234), (HX + 60, HY - 178)]), fill=ORANGE)
d.polygon(pts([(HX - 164, HY - 126), (HX - 184, HY - 210), (HX - 94, HY - 164)]), fill=PINK)
d.polygon(pts([(HX + 164, HY - 126), (HX + 188, HY - 202), (HX + 94, HY - 164)]), fill=PINK)
d.ellipse(box(HX - HR, HY - HR + 26, HX + HR, HY + HR - 10), fill=ORANGE)
# forehead stripes
for dx in (-76, 0, 76):
    d.line(pts([(HX + dx, HY - 178), (HX + dx, HY - 128)]), fill=ORANGE_D, width=sc(16))
# muzzle
d.ellipse(box(HX - 128, HY + 62, HX + 128, HY + 196), fill=CREAM)
# raised innocent brows
d.arc(box(HX - 168, HY - 128, HX - 40, HY - 52), 195, 335, fill=ORANGE_D, width=sc(13))
d.arc(box(HX + 40, HY - 128, HX + 168, HY - 52), 205, 345, fill=ORANGE_D, width=sc(13))
# HUGE eyes, pupils slid up-and-away (who, me?)
for ex in (HX - 104, HX + 104):
    d.ellipse(box(ex - 66, HY - 78, ex + 66, HY + 66), fill=(255, 255, 255))
    d.ellipse(box(ex - 8, HY - 66, ex + 58, HY + 28), fill=(46, 34, 30))   # pupil, up-right
    d.ellipse(box(ex + 22, HY - 52, ex + 46, HY - 28), fill=(255, 255, 255))
    d.ellipse(box(ex + 2, HY - 6, ex + 16, HY + 8), fill=(255, 255, 255))
# nose + tiny "o" mouth
d.polygon(pts([(HX - 24, HY + 96), (HX + 24, HY + 96), (HX, HY + 124)]), fill=PINK)
d.ellipse(box(HX - 17, HY + 136, HX + 17, HY + 172), outline=(120, 70, 50), width=sc(8))
# whiskers
for sgn in (-1, 1):
    for i, dy in enumerate((-14, 14, 42)):
        d.line(pts([(HX + sgn * 120, HY + 108 + dy // 2),
                    (HX + sgn * 268, HY + 84 + dy)]), fill=(255, 246, 230), width=sc(6))
# one guilty sweat drop, flying off the left cheek
d.polygon(pts([(172, 296), (148, 348), (196, 348)]), fill=(140, 210, 240))
d.ellipse(box(148, 326, 196, 374), fill=(140, 210, 240))

# --- planted paw, seen from above, flat on the ASDF keys ------------------
d.line(pts([(352, 724), (338, 846)]), fill=ORANGE_D, width=sc(104))
d.line(pts([(352, 724), (338, 846)]), fill=ORANGE, width=sc(86))
for x, ch in [(244, "A"), (330, "S"), (416, "D")]:         # squashed keys under the paw
    d.rounded_rectangle(box(x - 42, 902, x + 42, 950), sc(12), fill=KEY_D)
    d.text((sc(x), sc(926)), ch, font=font(28), fill=(80, 82, 96), anchor="mm")
d.ellipse(box(222, 812, 452, 934), fill=ORANGE, outline=ORANGE_D, width=sc(8))
for x in (284, 338, 392):                                  # toe separations
    d.arc(box(x - 30, 844, x + 30, 922), 300, 60, fill=ORANGE_D, width=sc(8))
# one keycap popped clean off, flying up-left of the paw over the dark desk
d.polygon(pts([(128, 612), (186, 590), (202, 640), (144, 664)]), fill=KEY, outline=KEY_D)
d.text((sc(165), sc(628)), "F", font=font(30), fill=(90, 92, 104), anchor="mm")
for x0, y0, x1, y1 in [(116, 584, 96, 554), (210, 580, 228, 550), (196, 828, 164, 812)]:
    d.line(pts([(x0, y0), (x1, y1)]), fill=(255, 220, 130), width=sc(10))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save(OUT, optimize=True)
print(OUT, img.size, os.path.getsize(OUT), "bytes")
