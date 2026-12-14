#!/usr/bin/env python3
"""AyoSiteLab - "tip" post image for weeks without job photos.

Usage:  python3 tools/plan/make_tip.py tip.json

tip.json:
{
  "business": "Sparkle Mobile Detailing",   # shown at the bottom
  "handle": "sparklemobiledetailing",       # optional
  "sector": "detailing",                    # colours, same sectors as the preview
  "accent": "#1E6BFF",                      # optional
  "title": "Wash in the shade",             # short, max ~40 characters
  "body": "Sun dries soap on the paint before you rinse, and that leaves spots.",  # max ~140 characters
  "label": "TIP OF THE WEEK",               # optional: "MEET US" for the first post (presentation)
  "out": "/path/tip.jpg"                    # 1080x1350 JPEG (Instagram portrait)
}
The tip must be general, true advice for the client's customers: never a claim
about the client (no prices, years, awards, guarantees).
Fonts: Geist (SIL Open Font License), in tools/plan/fonts.
"""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
COL = {"detailing": ("#1E6BFF", "#00C2FF"), "lawn": ("#1F9D55", "#A3D93B"), "cleaning": ("#0FA3A3", "#7BE0C8"),
       "windows": ("#1597E5", "#8FD3FF"), "handyman": ("#F08C00", "#FFD43B"), "painting": ("#7048E8", "#F783AC"),
       "pressure": ("#0B7285", "#3BC9DB"), "junk": ("#E8590C", "#FFA94D"), "fence": ("#8D5A2B", "#E9B872"),
       "other": ("#FF5B1F", "#FFB088")}

def rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def font(w, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", f"Geist-{w}.ttf"), size)

def wrap(d, text, f, width):
    lines, line = [], ""
    for word in text.split():
        t = (line + " " + word).strip()
        if d.textlength(t, font=f) <= width:
            line = t
        else:
            lines.append(line); line = word
    lines.append(line)
    return lines

def main(path):
    T = json.load(open(path))
    c1, c2 = COL.get(T.get("sector", "other"), COL["other"])
    c1 = T.get("accent") or c1
    W, H = 1080, 1350
    a, b = rgb(c1), rgb(c2)
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        for x in range(0, W):
            t = (x / W * 0.45 + y / H * 0.55)
            px[x, y] = tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))
    d = ImageDraw.Draw(im)
    pad = 96
    # "TIP" pill
    pf = font(700, 40)
    label = T.get("label") or "TIP OF THE WEEK"
    tw = d.textlength(label, font=pf)
    d.rounded_rectangle([pad, 150, pad + tw + 56, 150 + 76], radius=38, fill=(255, 255, 255))
    d.text((pad + 28, 150 + 16), label, font=pf, fill=a)
    # title, auto-sized
    for size in (118, 104, 92, 80, 70):
        tf = font(700, size)
        tl = wrap(d, T["title"], tf, W - 2 * pad)
        if len(tl) <= 3:
            break
    y = 300
    for l in tl:
        d.text((pad, y), l, font=tf, fill=(255, 255, 255)); y += int(size * 1.08)
    # body
    bf = font(400, 50)
    y += 40
    for l in wrap(d, T.get("body", ""), bf, W - 2 * pad)[:5]:
        d.text((pad, y), l, font=bf, fill=(255, 255, 255)); y += 66
    # footer
    biz = T["business"]
    handle = T.get("handle") or re.sub(r"[^a-z0-9]", "", biz.lower())[:28]
    d.line([pad, H - 210, W - pad, H - 210], fill=(255, 255, 255), width=3)
    d.text((pad, H - 180), biz, font=font(700, 46), fill=(255, 255, 255))
    d.text((pad, H - 120), "@" + handle, font=font(400, 38), fill=(255, 255, 255))
    os.makedirs(os.path.dirname(os.path.abspath(T["out"])), exist_ok=True)
    im.save(T["out"], "JPEG", quality=88, progressive=True)
    print(T["out"])

if __name__ == "__main__":
    main(sys.argv[1])
