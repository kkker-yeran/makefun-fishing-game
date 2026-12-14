#!/usr/bin/env python3
"""Render the three screenshots in screenshots/ with PIL.

These mirror the states of game/index.html (waiting for a bite, reeling a
hooked fish, and the catch/ledger moment) using the same palette, species
names and HUD layout. Run: python3 make_screenshots.py
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 800
WATER_Y = 430
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def gradient(img, y0, y1, top, bottom, x0=0, x1=W):
    d = ImageDraw.Draw(img)
    for y in range(y0, y1):
        d.line([(x0, y), (x1, y)], fill=lerp(top, bottom, (y - y0) / max(1, y1 - y0)))

def fish(img, x, y, s, color, belly, flip=False, alpha=255):
    f = -1 if flip else 1
    layer = Image.new("RGBA", (220, 120), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.polygon([(60, 60), (18, 30), (18, 90)], fill=color + (alpha,))
    ld.ellipse([52, 32, 168, 88], fill=color + (alpha,))
    ld.ellipse([78, 58, 162, 86], fill=belly + (alpha,))
    ld.polygon([(96, 36), (122, 14), (134, 38)], fill=(255, 255, 255, min(alpha, 110)))
    ld.ellipse([140, 48, 152, 60], fill=(16, 35, 58, alpha))
    ld.ellipse([144, 50, 149, 55], fill=(255, 255, 255, alpha))
    ld.arc([118, 42, 152, 78], -70, 70, fill=(16, 35, 58, alpha), width=3)
    for i in range(3):
        ld.arc([78 + i * 18, 40, 104 + i * 18, 80], -60, 60, fill=(255, 255, 255, min(alpha, 90)), width=3)
    nw, nh = int(220 * s), int(120 * s)
    layer = layer.resize((nw, nh), Image.LANCZOS)
    if flip:
        layer = layer.transpose(Image.FLIP_LEFT_RIGHT)
    img.alpha_composite(layer, (int(x - nw / 2), int(y - nh / 2)))

def scene(variant):
    random.seed(7 + variant)
    img = Image.new("RGBA", (W, H), (8, 20, 38, 255))
    d = ImageDraw.Draw(img)
    skies = [((43, 74, 122), (242, 165, 107)), ((61, 122, 194), (159, 208, 242)),
             ((58, 53, 104), (226, 112, 58))]
    top, mid = skies[variant]
    gradient(img, 0, WATER_Y, top, mid, 0, 920)
    d = ImageDraw.Draw(img)
    # sun + clouds
    sx, sy = (760, 120) if variant != 2 else (700, 330)
    for r, c in [(72, (250, 220, 160)), (54, (255, 233, 168)), (42, (255, 243, 176))]:
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=c + (255,))
    for i in range(5):
        cx, cy = 120 + i * 190, 60 + (i % 3) * 42
        d.ellipse([cx - 70, cy - 16, cx + 70, cy + 16], fill=(240, 246, 252, 255))
        d.ellipse([cx - 30, cy - 26, cx + 80, cy + 12], fill=(228, 238, 250, 255))
    # mountains + pines
    d.polygon([(0, WATER_Y), (140, 240), (300, 340), (460, 220), (620, 330),
               (770, 250), (920, 350), (920, WATER_Y)], fill=(24, 48, 76, 200))
    for i in range(17):
        x = 8 + i * 56
        hgt = 42 + (i * 37) % 42
        d.polygon([(x, WATER_Y), (x + 14, WATER_Y - hgt), (x + 28, WATER_Y)], fill=(14, 66, 58, 255))
    # water
    gradient(img, WATER_Y, H, (29, 111, 150), (8, 44, 76), 0, 920)
    d = ImageDraw.Draw(img)
    for r in range(10):
        pts = [(x, WATER_Y + 22 + r * 34 + math.sin(x / 52 + r) * 4) for x in range(0, 921, 16)]
        d.line(pts, fill=(190, 230, 255, max(28, 90 - r * 7)), width=2)
    d.text((430, WATER_Y + 14), "shallows", font=font(15), fill=(255, 255, 255, 170), anchor="mm")
    d.text((745, WATER_Y + 14), "deep water -> rarer fish", font=font(15), fill=(255, 255, 255, 170), anchor="mm")
    # fish shadows
    for (x, y, s, fl) in [(430, 560, .8, False), (640, 640, 1.1, True), (790, 545, .65, False), (540, 720, 1.3, True)]:
        fish(img, x, y, s, (13, 58, 92), (13, 58, 92), flip=fl, alpha=150)
    # dock + crate + lantern
    d.rectangle([28, WATER_Y - 16, 250, WATER_Y + 2], fill=(107, 74, 47, 255))
    for i in range(6):
        d.rectangle([34 + i * 36, WATER_Y - 16, 64 + i * 36, WATER_Y + 2], fill=(130, 92, 57, 255))
    d.rectangle([56, WATER_Y + 2, 72, WATER_Y + 88], fill=(84, 56, 31, 255))
    d.rectangle([212, WATER_Y + 2, 228, WATER_Y + 88], fill=(84, 56, 31, 255))
    d.rectangle([34, WATER_Y - 48, 96, WATER_Y - 16], fill=(61, 42, 22, 255))
    d.text((65, WATER_Y - 32), "TACKLE", font=font(13), fill=(255, 217, 122, 255), anchor="mm")
    d.line([(238, WATER_Y - 16), (238, WATER_Y - 96)], fill=(44, 30, 16, 255), width=5)
    for r, c in [(26, (214, 160, 84)), (17, (255, 202, 106))]:
        d.ellipse([238 - r, WATER_Y - 104 - r, 238 + r, WATER_Y - 104 + r], fill=c + (255,))
    d.ellipse([228, WATER_Y - 114, 248, WATER_Y - 94], fill=(255, 233, 168, 255))
    # angler
    ax, ay = 150, WATER_Y - 16
    d.line([(ax, ay - 52), (ax - 16, ay)], fill=(34, 52, 78, 255), width=12)
    d.line([(ax, ay - 52), (ax + 20, ay)], fill=(34, 52, 78, 255), width=12)
    d.line([(ax, ay - 104), (ax + 4, ay - 50)], fill=(201, 79, 61, 255), width=17)
    d.ellipse([ax - 12, ay - 136, ax + 22, ay - 102], fill=(242, 196, 155, 255))
    d.ellipse([ax - 22, ay - 134, ax + 32, ay - 120], fill=(46, 110, 94, 255))
    d.rectangle([ax - 10, ay - 150, ax + 20, ay - 130], fill=(46, 110, 94, 255))
    bend = [10, 46, 24][variant]
    tip = (286 + bend, 252 - bend)
    d.line([(ax + 6, ay - 94), (ax + 44, ay - 88)], fill=(242, 196, 155, 255), width=10)
    pts = []
    for i in range(21):
        t = i / 20
        x = (1 - t) ** 2 * (ax + 10) + 2 * (1 - t) * t * (ax + 110) + t * t * tip[0]
        y = (1 - t) ** 2 * (ay - 62) + 2 * (1 - t) * t * (ay - 140) + t * t * tip[1]
        pts.append((x, y))
    d.line(pts, fill=(74, 50, 32, 255), width=6)
    return img, tip

def splash(d, x, y, n=26, color=(207, 234, 255)):
    for _ in range(n):
        ang, dist = random.uniform(-2.6, -0.5), random.uniform(12, 74)
        px, py = x + math.cos(ang) * dist, y + math.sin(ang) * dist * .8
        r = random.uniform(2, 5)
        d.ellipse([px - r, py - r, px + r, py + r], fill=color + (220,))

def panel(img, variant):
    d = ImageDraw.Draw(img)
    d.rectangle([920, 0, W, H], fill=(10, 26, 46, 255))
    d.line([(920, 0), (920, H)], fill=(126, 240, 212, 160), width=3)
    d.text((944, 30), "Stillwater Ledger", font=font(27), fill=(255, 233, 168, 255))
    d.text((944, 66), "Lantern Cove · Day %d" % (variant + 1), font=font(17, False), fill=(188, 210, 238, 255))
    stats = [("Coins", ["60", "214", "486"][variant]), ("Caught", ["0", "3", "7"][variant]),
             ("Day goal", ["0 / 120", "96 / 210", "342 / 300"][variant])]
    y = 104
    for k, v in stats:
        d.rounded_rectangle([944, y, 1256, y + 44], 12, fill=(23, 44, 70, 255), outline=(70, 100, 140, 255))
        d.text((960, y + 22), k, font=font(17), fill=(188, 210, 238, 255), anchor="lm")
        d.text((1240, y + 22), v, font=font(19), fill=(255, 226, 154, 255), anchor="rm")
        y += 56
    d.text((944, y + 8), "Catch ledger", font=font(20), fill=(126, 240, 212, 255))
    entries = [[], [("Sunny Perch 0.9kg", "+18"), ("Reed Carp 2.1kg", "+31"), ("Brook Trout 1.4kg", "+47")],
               [("Gilded Koi 4.2kg", "+268"), ("Lantern Bass 3.0kg", "+58"), ("Brook Trout 1.8kg", "+52"),
                ("Mudwhisker 5.6kg", "+84"), ("Sunny Perch 1.1kg", "+19")]][variant]
    y += 42
    if not entries:
        d.text((944, y + 10), "Nothing yet. The cove is waiting...", font=font(15, False), fill=(174, 198, 228, 255))
        y += 44
    for name, val in entries:
        d.rounded_rectangle([944, y, 1256, y + 40], 10, fill=(18, 38, 62, 255))
        d.text((958, y + 20), name, font=font(15), fill=(238, 246, 255, 255), anchor="lm")
        d.text((1242, y + 20), val, font=font(16), fill=(126, 240, 212, 255), anchor="rm")
        y += 48
    d.text((944, y + 12), "Tackle shop", font=font(20), fill=(126, 240, 212, 255))
    y += 46
    for item in ["Stronger rod   150", "Faster reel    150", "Lucky charm    200"]:
        d.rounded_rectangle([944, y, 1256, y + 40], 10, fill=(92, 58, 28, 255), outline=(255, 171, 74, 255))
        d.text((960, y + 20), item, font=font(15), fill=(255, 233, 200, 255), anchor="lm")
        y += 48
    d.text((944, H - 34), "Species dex  %s / 12" % ["0", "3", "6"][variant],
           font=font(16), fill=(159, 208, 255, 255), anchor="lm")

def banner(d, text):
    w = d.textlength(text, font=font(19)) + 36
    d.rounded_rectangle([18, 16, 18 + w, 58], 21, fill=(6, 18, 34, 190))
    d.text((36, 37), text, font=font(19), fill=(255, 233, 168, 255), anchor="lm")

def main():
    os.makedirs(OUT, exist_ok=True)
    # 1 — waiting for the bite
    img, tip = scene(0); d = ImageDraw.Draw(img)
    bx, by = 690, WATER_Y
    pts = [(tip[0] + (bx - tip[0]) * t / 20, tip[1] + (by - tip[1]) * t / 20 - math.sin(t / 20 * math.pi) * 46) for t in range(21)]
    d.line(pts, fill=(240, 248, 255, 230), width=2)
    d.pieslice([bx - 11, by - 11, bx + 11, by + 11], 180, 360, fill=(226, 59, 59, 255))
    d.pieslice([bx - 11, by - 11, bx + 11, by + 11], 0, 180, fill=(255, 255, 255, 255))
    d.ellipse([bx - 34, by - 4, bx + 34, by + 10], outline=(255, 255, 255, 170), width=2)
    banner(d, "Watching the bobber... nibbles are lies, the dive is truth")
    panel(img, 0); img.convert("RGB").save(os.path.join(OUT, "1-waiting-for-the-bite.png"))
    # 2 — reeling a hooked fish
    img, tip = scene(1); d = ImageDraw.Draw(img)
    fx, fy = 620, WATER_Y + 96
    d.line([tip, (fx + 70, fy - 14)], fill=(240, 248, 255, 240), width=2)
    fish(img, fx, fy, 1.55, (94, 158, 122), (216, 240, 216), flip=True)
    splash(d, fx, WATER_Y + 6, 34)
    d.rounded_rectangle([fx - 150, fy - 108, fx + 150, fy - 66], 12, fill=(6, 18, 34, 205))
    d.text((fx, fy - 87), "Lantern Bass - 3.0 kg", font=font(19), fill=(255, 255, 255, 255), anchor="mm")
    # tension meter
    x, y, w = 250, 96, 480
    d.rounded_rectangle([x - 18, y - 46, x + w + 18, y + 92], 16, fill=(6, 18, 34, 215))
    d.text((x, y - 24), "TENSION - hold / release, keep the needle in the green", font=font(16), fill=(238, 246, 255, 255))
    d.rounded_rectangle([x, y, x + w, y + 24], 12, fill=(61, 90, 134, 255))
    d.rectangle([x + w * .355, y, x + w * .745, y + 24], fill=(47, 174, 114, 255))
    d.rectangle([x + w * .9, y, x + w, y + 24], fill=(226, 59, 59, 255))
    nx = x + w * .58; d.rectangle([nx - 4, y - 8, nx + 4, y + 32], fill=(255, 255, 255, 255))
    d.text((x, y + 44), "slack", font=font(14), fill=(188, 210, 238, 255))
    d.text((x + w, y + 44), "SNAP!", font=font(14), fill=(255, 150, 150, 255), anchor="ra")
    d.rounded_rectangle([x, y + 62, x + w, y + 78], 8, fill=(255, 255, 255, 45))
    d.rounded_rectangle([x, y + 62, x + w * .68, y + 78], 8, fill=(255, 217, 122, 255))
    banner(d, "FISH ON! Work the reel!")
    panel(img, 1); img.convert("RGB").save(os.path.join(OUT, "2-reeling-the-bass.png"))
    # 3 — the catch, counted in the ledger
    img, tip = scene(2); d = ImageDraw.Draw(img)
    fx, fy = 500, WATER_Y - 92
    d.line([tip, (fx - 66, fy + 8)], fill=(240, 248, 255, 240), width=2)
    fish(img, fx, fy, 1.9, (246, 196, 83), (255, 243, 207), flip=False)
    splash(d, fx, WATER_Y + 4, 44, color=(255, 226, 154))
    d.rounded_rectangle([250, 86, 700, 238], 20, fill=(12, 30, 52, 238), outline=(255, 217, 122, 220), width=3)
    d.text((475, 124), "Gilded Koi!", font=font(38), fill=(255, 217, 122, 255), anchor="mm")
    d.text((475, 164), "Epic - 4.20 kg - sold for 268 coins", font=font(20), fill=(238, 246, 255, 255), anchor="mm")
    d.text((475, 198), "Day goal smashed! Ledger updated.", font=font(18, False), fill=(126, 240, 212, 255), anchor="mm")
    banner(d, "Caught and counted - every fish goes in the ledger")
    panel(img, 2); img.convert("RGB").save(os.path.join(OUT, "3-gilded-koi-ledger.png"))
    print("wrote 3 screenshots to", OUT)

if __name__ == "__main__":
    main()
