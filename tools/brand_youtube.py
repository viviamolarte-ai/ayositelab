"""Foto profilo (800x800) e copertina (2560x1440) del canale YouTube AyoSiteLab.
Uso: python3 tools/brand_youtube.py  ->  brand/youtube-avatar.png, brand/youtube-banner.png"""
import os
from playwright.sync_api import sync_playwright

H = os.path.dirname(os.path.abspath(__file__))
F = "file://" + H + "/fonts/"
A = "file://" + H + "/assets/"
OUT = os.path.abspath(os.path.join(H, "..", "brand"))
css = f"""@font-face{{font-family:G;src:url({F}geist-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:GM;src:url({F}geist-mono-latin-500-normal.woff2)}}
*{{margin:0;box-sizing:border-box}}body{{margin:0}}"""
banner = f"""<style>{css}
.b{{width:2560px;height:1440px;background:#F0EEE9;position:relative;overflow:hidden;font-family:G}}
.ring{{position:absolute;border-radius:50%;border:120px solid #FF5B1F;width:1000px;height:1000px;right:-180px;top:-420px}}
.ring2{{position:absolute;border-radius:50%;border:60px solid #111;width:520px;height:520px;left:-200px;bottom:-300px}}
.safe{{position:absolute;left:507px;top:508px;width:1546px;height:423px;display:flex;align-items:center;gap:80px}}
.safe img{{height:250px}}
h1{{font-weight:700;font-size:86px;letter-spacing:-.035em;line-height:1;color:#111}}h1 em{{font-style:normal;color:#FF5B1F}}
p{{font:500 30px GM;color:#55524C;margin-top:26px;letter-spacing:.02em}}</style>
<div class=b><div class=ring></div><div class=ring2></div><div class=safe><img src="{A}logo.svg"><div><h1>Websites &amp; social media,<br><em>in one circle.</em></h1><p>For small and medium businesses · ayositelab.com</p></div></div></div>"""
avatar = f"""<style>{css}.a{{width:800px;height:800px;background:#F0EEE9;display:flex;align-items:center;justify-content:center}}.a img{{width:540px}}</style><div class=a><img src="{A}logo.svg"></div>"""

os.makedirs(OUT, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, html, w, h in [("banner", banner, 2560, 1440), ("avatar", avatar, 800, 800)]:
        f = os.path.join(OUT, "_" + name + ".html")
        open(f, "w").write(html)
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto("file://" + f)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(500)
        pg.screenshot(path=os.path.join(OUT, f"youtube-{name}.png"))
        os.remove(f)
    b.close()
