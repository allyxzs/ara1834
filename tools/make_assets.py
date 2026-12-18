#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL (deterministic)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads('{"n": 1834, "name": "Traveling with Kids Planner", "subtitle": "Family pacing: stretches, snacks, naps and meltdown risk.", "palette": "#f472b6", "port": 18340, "score": 56, "finish": "14:50", "cards": [["Drive to the station", 100.0], ["Train ride, window seats", 86.0], ["Bus across town", 100.0], ["Zoo visit", 74.0], ["Tram to the hotel", 100.0]]}')

def font(size, bold=False):
    names = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
             "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf" if bold
             else "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"]
    for nm in names:
        if Path(nm).exists():
            return ImageFont.truetype(nm, size)
    return ImageFont.load_default()

def hx(s):
    return tuple(int(s[i:i+2], 16) for i in (1, 3, 5))

ACC = hx(DATA["palette"]); BG = (11, 15, 23); PANEL = (22, 30, 45)
LINE = (52, 66, 88); TEXT = (241, 245, 249); MUTED = (159, 176, 198)

def motif(d, w, y0, pulse):
    n = DATA["n"]
    if n == 1831:
        for i in range(6):
            x = 70 + i * 190
            d.polygon([(x, y0+46), (x+22, y0+8), (x+138, y0+8), (x+160, y0+46)], fill=ACC)
            d.rounded_rectangle([x+16, y0+56, x+144, y0+104], 10, fill=PANEL, outline=LINE, width=2)
            for j, col in enumerate([ACC, (253, 230, 138), (163, 230, 53)]):
                cx = x + 48 + j * 34; d.ellipse([cx-11, y0+70, cx+11, y0+92], fill=col)
    elif n == 1832:
        d.rounded_rectangle([60, y0, w-60, y0+118], 18, fill=(49, 46, 129))
        d.rectangle([60, y0+62, w-60, y0+118], fill=(154, 52, 18))
        d.ellipse([w-430, y0+38, w-350, y0+118], fill=(254, 243, 199))
        d.polygon([(60, y0+118), (330, y0+52), (560, y0+118), (820, y0+70), (w-60, y0+118)], fill=(17, 24, 39))
        for (x, y, dx, dy) in [(76, y0+16, 1, 1), (w-76, y0+16, -1, 1), (w-76, y0+102, -1, -1), (76, y0+102, 1, -1)]:
            d.line([x, y+34*dy, x, y, x+34*dx, y], fill=ACC, width=7)
        d.ellipse([w//2-26, y0+33, w//2+26, y0+85], outline=(255, 255, 255), width=3)
        if pulse % 2 == 0:
            d.ellipse([w-130, y0+22, w-112, y0+40], fill=(239, 68, 68))
    elif n == 1833:
        pts = [(80, y0+100), (820, y0+100), (940, y0+62), (300, y0+62), (200, y0+22), (1180, y0+22)]
        d.line(pts, fill=ACC, width=20, joint="curve")
        d.ellipse([64, y0+84, 96, y0+116], fill=(255, 255, 255))
        d.ellipse([1164, y0+6, 1196, y0+38], fill=ACC, outline=(255, 255, 255), width=3)
    elif n == 1834:
        for i in range(5):
            x = 110 + i * 220
            d.rounded_rectangle([x, y0+6, x+150, y0+86], 26, fill=ACC)
            d.rounded_rectangle([x+14, y0+72, x+136, y0+108], 14, fill=PANEL, outline=LINE, width=2)
            r = [26, 20, 30, 19, 24][i]
            d.ellipse([x+75-r, y0+40-r, x+75+r, y0+40+r], fill=(255, 247, 237))
    else:
        for i in range(6):
            x = 80 + i * 190
            d.rounded_rectangle([x, y0+4, x+130, y0+92], 30, fill=ACC)
            d.rounded_rectangle([x-10, y0+66, x+140, y0+98], 14, fill=PANEL, outline=LINE, width=2)
            d.ellipse([x+48, y0+24, x+82, y0+58], fill=(248, 250, 252))

def frame(w=1280, h=800, hi=-1, pulse=0):
    img = Image.new("RGB", (w, h), BG); d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([w-560, -300, w+180, 320], fill=ACC + (42,))
    d.ellipse([-300, 420, 320, 900], fill=ACC + (30,))
    d.rounded_rectangle([56, 44, 128, 116], 18, fill=PANEL, outline=ACC, width=3)
    d.text((76, 62), str(DATA["n"] % 100), font=font(34, True), fill=ACC)
    d.text((148, 46), "ARA %d \u00b7 %s" % (DATA["n"], DATA["name"]), font=font(38, True), fill=TEXT)
    d.text((150, 98), DATA["subtitle"], font=font(19), fill=MUTED)
    x = w - 270
    d.rounded_rectangle([x, 48, x+214, 96], 24, fill=PANEL, outline=LINE, width=2)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        if i == 0:
            d.rounded_rectangle([x+6, 54, x+74, 90], 18, fill=ACC)
        d.text((x+24+i*70, 60), lab, font=font(20, True), fill=(17, 24, 39) if i == 0 else MUTED)
    d.rounded_rectangle([56, 140, w-56, 300], 24, fill=(255, 255, 255, 14), outline=LINE, width=2)
    motif(d, w, 162, pulse)
    cards = DATA["cards"]; cols = 3
    cw = (w - 112 - (cols-1)*18) // cols
    for i, (name, score) in enumerate(cards):
        cx = 56 + (i % cols) * (cw + 18); cy = 330 + (i // cols) * 150
        hot = (i == hi)
        d.rounded_rectangle([cx, cy, cx+cw, cy+132], 20, fill=PANEL, outline=ACC if hot else LINE, width=3 if hot else 2)
        d.text((cx+20, cy+16), name[:34], font=font(20, True), fill=TEXT)
        d.text((cx+20, cy+52), str(int(round(score))), font=font(44, True), fill=ACC)
        d.rounded_rectangle([cx+110, cy+78, cx+cw-20, cy+94], 8, fill=(255, 255, 255, 30))
        bw = int((cw-130) * max(0, min(100, score)) / 100)
        if bw > 4:
            d.rounded_rectangle([cx+110, cy+78, cx+110+bw, cy+94], 8, fill=ACC)
    d.text((56, h-72), "Score %d/100 \u00b7 finish %s \u00b7 127.0.0.1:%d" % (DATA["score"], DATA["finish"], DATA["port"]),
           font=font(24, True), fill=TEXT)
    return img

def main():
    assets = ROOT / "assets"; assets.mkdir(exist_ok=True)
    frame(hi=0).save(assets / "print.png")
    frames = [frame(hi=i % len(DATA["cards"]), pulse=i) for i in range(12)]
    frames[0].save(assets / "demo.gif", save_all=True, append_images=frames[1:],
                   duration=420, loop=0, optimize=True)
    print("print.png + demo.gif written")

if __name__ == "__main__":
    main()
