#!/usr/bin/env python3
"""AyoSiteLab - client preview generator.

Usage:  python3 tools/preview/make_preview.py spec.json

spec.json (all text in English):
{
  "business": "Sparkle Mobile Detailing",       # required
  "handle": "sparklemobiledetailing",           # optional, made from business if missing
  "sector": "detailing",                        # detailing | lawn | cleaning | windows | handyman | painting | pressure | junk | fence | other
  "city": "Austin, TX",                         # optional: ONLY if the client wrote it or it is on their public page
  "tagline": "...",                             # optional, otherwise a generic line for the sector
  "services": ["Interior detail", "..."],       # optional: ONLY real services (their email or public page)
  "email": "client@example.com",                # required (contact button)
  "before": "/path/before.jpg",                 # required
  "after": "/path/after.jpg",                   # required
  "extra_photos": ["/path/x.jpg"],              # optional
  "captions": ["caption post 1", "caption post 2"],
  "hashtags": [["#a", "#b"], ["#c"]],           # max 5 each
  "accent": "#1E6BFF",                          # optional, otherwise the sector colour
  "out_dir": "preview/sparkle-mobile-detailing-xz1q0a",
  "example": false                              # true only for the public sample page preview/example/
}
Writes out_dir/index.html plus compressed images. Facts must never be invented:
leave city/services out when they are not known.
"""
import html, json, os, re, sys
from PIL import Image, ImageOps

SECTORS = {
    "detailing": ("Car detailing", "#1E6BFF", "#00C2FF", "Your car, showroom clean."),
    "lawn": ("Lawn care & landscaping", "#1F9D55", "#A3D93B", "Lawns you'll love coming home to."),
    "cleaning": ("Cleaning service", "#0FA3A3", "#7BE0C8", "Come home to clean."),
    "windows": ("Window cleaning", "#1597E5", "#8FD3FF", "Crystal clear, every time."),
    "handyman": ("Handyman services", "#F08C00", "#FFD43B", "Small jobs, done right."),
    "painting": ("Painting", "#7048E8", "#F783AC", "Fresh walls, fresh start."),
    "pressure": ("Pressure washing", "#0B7285", "#3BC9DB", "From grimy to gleaming."),
    "junk": ("Junk removal", "#E8590C", "#FFA94D", "Clear space, clear mind."),
    "fence": ("Fencing", "#8D5A2B", "#E9B872", "Built to last."),
    "other": ("Local business", "#FF5B1F", "#FFB088", "Good work deserves to be seen."),
}

def esc(s):
    return html.escape(str(s or ""), quote=True)

def img(src, dst, maxw=1400):
    im = Image.open(src)
    im = ImageOps.exif_transpose(im).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(dst, "JPEG", quality=80, optimize=False, progressive=True)
    return os.path.basename(dst)

ICON = {
 "heart": '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7.5-4.6-9.5-9.2C1 8.2 3.2 4.5 7 4.5c2.1 0 3.6 1.1 5 2.9 1.4-1.8 2.9-2.9 5-2.9 3.8 0 6 3.7 4.5 7.3C19.5 16.4 12 21 12 21z"/></svg>',
 "comment": '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20.5l1.7-5A8.5 8.5 0 1 1 21 11.5z"/></svg>',
 "send": '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 3 11 14M22 3l-7 18-4-7-7-4z"/></svg>',
 "save": '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 3h12v18l-6-4-6 4z"/></svg>',
 "grid": '<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M3 3h5v5H3zm6.5 0h5v5h-5zM16 3h5v5h-5zM3 9.5h5v5H3zm6.5 0h5v5h-5zm6.5 0h5v5h-5zM3 16h5v5H3zm6.5 0h5v5h-5zm6.5 0h5v5h-5z"/></svg>',
}

PLAT_ICON = {
 "ig": '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v6h4v-6h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>',
 "tt": '<svg viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M16.5 3c.4 2.1 1.8 3.6 4 3.8v3.1c-1.5 0-2.9-.4-4-1.2v6.1A5.9 5.9 0 1 1 10.6 9v3.2a2.8 2.8 0 1 0 2.8 2.8V3z"/></svg>',
 "web": '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/></svg>',
}

WEB3FORMS_KEY = "d4461870-b3b4-4a02-b193-be1b1e977aff"  # same key as the contact form on ayositelab.com

def main(path):
    S = json.load(open(path))
    sector = S.get("sector", "other")
    label, c1, c2, tag = SECTORS.get(sector, SECTORS["other"])
    c1 = S.get("accent") or c1
    biz = S["business"]
    handle = S.get("handle") or re.sub(r"[^a-z0-9]", "", biz.lower())[:28]
    tagline = S.get("tagline") or tag
    city = S.get("city") or ""
    services = [s for s in S.get("services", []) if s][:6]
    email = S["email"]
    out = S["out_dir"]
    os.makedirs(out, exist_ok=True)
    before = img(S["before"], os.path.join(out, "before.jpg"))
    after = img(S["after"], os.path.join(out, "after.jpg"))
    extras = [img(p, os.path.join(out, f"photo{i+1}.jpg")) for i, p in enumerate(S.get("extra_photos", [])[:3])]
    caps = (S.get("captions") or []) + ["", ""]
    tags = (S.get("hashtags") or []) + [[], []]
    initials = "".join(w[0] for w in re.findall(r"[A-Za-z0-9]+", biz)[:2]).upper() or "AY"

    def ba(cls=""):
        return (f'<div class="ba {cls}"><div class="half"><img src="{before}" alt="Before" loading="lazy">'
                f'<span class="tag">BEFORE</span></div><div class="half"><img src="{after}" alt="After" loading="lazy">'
                f'<span class="tag on">AFTER</span></div></div>')

    words = services or [label, "Free estimates" if False else "Book your spot"]
    tiles = [ba("tile"),
             f'<div class="tile txt t1"><b>Before</b><span>→</span><b>After</b></div>',
             f'<div class="tile"><img src="{after}" alt="" loading="lazy"></div>',
             f'<div class="tile txt t2">{esc(words[0])}</div>',
             f'<div class="tile"><img src="{before}" alt="" loading="lazy"></div>',
             f'<div class="tile txt t3">{esc(tagline)}</div>']
    for e in extras:
        tiles.insert(3, f'<div class="tile"><img src="{e}" alt="" loading="lazy"></div>')
    if len(words) > 1:
        tiles.append(f'<div class="tile txt t1">{esc(words[1])}</div>')
    tiles.append(f'<div class="tile txt t2">Send a photo,<br>we post it</div>')
    tiles.append(f'<div class="tile"><img src="{after}" alt="" loading="lazy" style="filter:saturate(1.2)"></div>')
    tiles = tiles[:9]
    nposts = len(tiles)

    def post(i, image_html, place):
        h = " ".join(esc(t) for t in tags[i][:5])
        return f'''<article class="post">
<header><span class="av sm">{initials}</span><span><b>{esc(handle)}</b><small>{esc(place)}</small></span><span class="dots">•••</span></header>
{image_html}
<div class="acts">{ICON["heart"]}{ICON["comment"]}{ICON["send"]}<span class="sp"></span>{ICON["save"]}</div>
<p class="likes">Liked by your future customers</p>
<p class="cap"><b>{esc(handle)}</b> {esc(caps[i])} <span class="ht">{h}</span></p>
<p class="when">JUST NOW</p></article>'''

    def chip(platform, what, part):
        logo = {"Instagram": "ig", "Facebook": "fb", "TikTok": "tt", "Website": "web"}[platform]
        return (f'<div class="plat"><span class="pchip {logo}">{PLAT_ICON[logo]}{platform}</span>'
                f'<span class="pwhat">{what}</span>'
                f'<a class="pnote" href="#feedback" data-part="{esc(part)}">💬 Comment on this</a></div>')

    def fbpost(i, image_html):
        return f'''<article class="fb">
<header><span class="av sm">{initials}</span><span><b>{esc(biz)}</b><small>Just now · 🌎</small></span><span class="dots">•••</span></header>
<p class="fbcap">{esc(caps[i])}</p>
{image_html}
<div class="fbstats"><span>👍❤️ Your future customers</span><span>Comments · Shares</span></div>
<div class="fbacts"><span>👍 Like</span><span>💬 Comment</span><span>↗ Share</span></div></article>'''

    def ttpost(i):
        h = " ".join(esc(t) for t in tags[i][:5])
        side = "".join(f'<span class="tti">{ic}<small>{lab}</small></span>' for ic, lab in
                       ((ICON["heart"], "Like"), (ICON["comment"], "Chat"), (ICON["save"], "Save"), (ICON["send"], "Share")))
        return f'''<div class="tk"><div class="ttslide"><img src="{before}" alt="Before"><img class="ttafter" src="{after}" alt="After">
<span class="tag ttb">BEFORE</span><span class="tag on tta">AFTER</span></div>
<div class="tttop"><span>Following</span><b>For You</b></div>
<div class="ttside"><span class="av sm">{initials}</span>{side}</div>
<div class="ttcap"><b>@{esc(handle)}</b><p>{esc(caps[i])} <span>{h}</span></p><small>♫ original sound · {esc(handle)}</small></div>
<div class="ttdots"><i class="d1"></i><i class="d2"></i></div></div>'''

    place = city or label
    svc_html = "".join(f"<li>{esc(s)}</li>" for s in services)
    bio_city = f"<br>📍 {esc(city)}" if city else ""
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{esc(biz)} – your preview by AyoSiteLab</title>
<style>
@font-face{{font-family:Geist;font-weight:400;src:url(/assets/fonts/geist-latin-400-normal.woff2) format('woff2')}}
@font-face{{font-family:Geist;font-weight:600;src:url(/assets/fonts/geist-latin-600-normal.woff2) format('woff2')}}
@font-face{{font-family:Geist;font-weight:700;src:url(/assets/fonts/geist-latin-700-normal.woff2) format('woff2')}}
:root{{--c1:{c1};--c2:{c2}}}
*{{box-sizing:border-box}}body{{margin:0;font-family:Geist,system-ui,sans-serif;color:#15161a;background:#f4f2ee}}
.hero{{background:linear-gradient(135deg,var(--c1),var(--c2));color:#fff;padding:56px 22px 120px;text-align:center}}
.hero small{{display:inline-block;background:rgba(255,255,255,.2);padding:6px 14px;border-radius:99px;font-weight:600;letter-spacing:.04em;font-size:13px}}
.hero h1{{font-size:clamp(34px,6vw,64px);letter-spacing:-.04em;line-height:1.02;margin:18px auto 12px;max-width:900px}}
.hero p{{font-size:19px;max-width:620px;margin:0 auto;opacity:.95}}
.stage{{max-width:1120px;margin:-90px auto 0;padding:0 16px;display:flex;gap:28px;justify-content:center;flex-wrap:wrap;align-items:flex-start}}
.phone{{width:340px;max-width:100%;background:#0d0d10;border-radius:46px;padding:12px;box-shadow:0 30px 60px rgba(0,0,0,.25)}}
.screen{{background:#fff;border-radius:36px;overflow:hidden;min-height:640px}}
.notch{{height:30px;display:flex;justify-content:center;align-items:center}}.notch i{{width:110px;height:22px;background:#0d0d10;border-radius:20px}}
.bar{{display:flex;justify-content:space-between;align-items:center;padding:6px 16px 10px;font-weight:700;font-size:17px}}
.prof{{display:flex;align-items:center;gap:18px;padding:4px 16px}}
.av{{width:84px;height:84px;border-radius:50%;display:grid;place-items:center;color:#fff;font-weight:700;font-size:28px;background:linear-gradient(135deg,var(--c1),var(--c2));box-shadow:0 0 0 3px #fff,0 0 0 6px var(--c2);flex:none}}
.av.sm{{width:34px;height:34px;font-size:13px;box-shadow:0 0 0 2px #fff,0 0 0 3.5px var(--c2)}}
.stats{{display:flex;gap:18px;text-align:center;font-size:13px}}.stats b{{display:block;font-size:17px}}
.bio{{padding:10px 16px 0;font-size:14px;line-height:1.45}}.bio .cat{{color:#737373}}
.btns{{display:flex;gap:8px;padding:12px 16px}}.btns span{{flex:1;text-align:center;padding:8px;border-radius:9px;font-weight:600;font-size:14px;background:#efefef}}.btns .f{{background:var(--c1);color:#fff}}
.hl{{display:flex;gap:14px;padding:4px 16px 12px;font-size:12px;text-align:center}}.hl div{{width:62px}}.hl i{{display:block;width:58px;height:58px;border-radius:50%;margin:0 auto 4px;border:2px solid #ddd;background:linear-gradient(135deg,var(--c2),var(--c1));opacity:.85}}
.tabs{{display:flex;justify-content:center;border-top:1px solid #eee;padding:8px;color:#222}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:2px}}
.tile{{aspect-ratio:1;overflow:hidden;position:relative}}.tile img{{width:100%;height:100%;object-fit:cover;display:block}}
.tile.txt{{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:8px;font-weight:700;font-size:13px;line-height:1.15;color:#fff}}
.t1{{background:var(--c1)}}.t2{{background:#15161a}}.t3{{background:var(--c2);color:#15161a!important}}
.ba{{display:flex;position:relative}}.ba .half{{flex:1;position:relative;overflow:hidden}}.ba img{{width:100%;height:100%;object-fit:cover;display:block}}
.ba.tile .half{{height:100%}}.ba.big{{aspect-ratio:1}}.ba.big .half{{height:100%}}.ba .half+.half{{border-left:3px solid #fff}}
.tag{{position:absolute;left:8px;bottom:8px;background:rgba(0,0,0,.65);color:#fff;font-size:10px;font-weight:700;letter-spacing:.08em;padding:4px 7px;border-radius:6px}}.tag.on{{background:var(--c1)}}
.big .tag{{font-size:12px;left:10px;bottom:10px}}.ba.tile .tag{{font-size:7px;left:3px;bottom:3px;padding:2px 4px;letter-spacing:.04em}}
.post header{{display:flex;align-items:center;gap:10px;padding:10px 12px}}.post header small{{display:block;color:#737373;font-size:12px}}.post .dots{{margin-left:auto;color:#555}}
.acts{{display:flex;gap:14px;padding:10px 12px 4px}}.acts .sp{{flex:1}}
.likes{{margin:2px 12px;font-weight:600;font-size:14px}}.cap{{margin:4px 12px;font-size:14px;line-height:1.4}}.ht{{color:var(--c1)}}.when{{margin:6px 12px 14px;color:#8e8e8e;font-size:11px}}
.sec{{max-width:1060px;margin:72px auto 0;padding:0 18px}}.sec h2{{font-size:clamp(26px,4vw,40px);letter-spacing:-.03em;margin:0 0 8px}}.sec>p{{color:#555;font-size:17px;margin:0 0 22px}}
.lab{{text-align:center;margin:16px 0 0;font-weight:600;color:#555;font-size:14px}}
.browser{{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 24px 50px rgba(0,0,0,.14)}}
.chrome{{display:flex;align-items:center;gap:8px;padding:12px 14px;background:#ecebe8}}.chrome i{{width:12px;height:12px;border-radius:50%;background:#ff5f57}}.chrome i+i{{background:#febc2e}}.chrome i+i+i{{background:#28c840}}
.url{{margin-left:10px;flex:1;background:#fff;border-radius:8px;padding:6px 12px;font-size:13px;color:#666}}
.site-hero{{position:relative;min-height:380px;display:flex;align-items:flex-end;color:#fff}}.site-hero img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.site-hero::after{{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(0,0,0,.75),rgba(0,0,0,.05))}}
.site-hero div{{position:relative;z-index:1;padding:28px}}.site-hero h3{{font-size:clamp(28px,4.5vw,48px);margin:0 0 6px;letter-spacing:-.03em}}
.cta{{display:inline-block;margin-top:14px;background:var(--c1);color:#fff;padding:12px 20px;border-radius:99px;font-weight:700;text-decoration:none}}
.site-body{{display:grid;grid-template-columns:1.2fr 1fr;gap:24px;padding:26px}}.site-body ul{{margin:0;padding-left:18px;line-height:1.8}}
.site-body .ba{{border-radius:12px;overflow:hidden;aspect-ratio:4/3}}.site-body .ba .half{{height:100%}}
@media (max-width:700px){{.site-body{{grid-template-columns:1fr}}}}
.next{{background:#fff;border-radius:18px;padding:22px 24px;border-left:6px solid var(--c1);font-size:18px;line-height:1.55}}.next p{{margin:0}}
.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}}.steps div{{background:#fff;border-radius:18px;padding:20px;border-top:5px solid var(--c1)}}.steps b{{display:block;font-size:18px;margin-bottom:6px}}
.end{{margin:72px auto 0;padding:56px 20px;text-align:center;background:#15161a;color:#fff}}.end h2{{font-size:clamp(26px,4vw,40px);margin:0 0 10px;letter-spacing:-.03em}}
.plat{{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 auto 12px;justify-content:center;width:fit-content;max-width:100%;background:#fff;padding:6px 8px;border-radius:22px;box-shadow:0 6px 18px rgba(0,0,0,.12)}}
.pchip{{display:inline-flex;align-items:center;gap:6px;padding:6px 12px;border-radius:99px;font-weight:700;font-size:13px;color:#fff}}
.pchip.ig{{background:linear-gradient(45deg,#f9a825,#e1306c 50%,#833ab4)}}.pchip.fb{{background:#1877f2}}.pchip.tt{{background:#000;box-shadow:inset 2px 0 0 #25f4ee,inset -2px 0 0 #fe2c55}}.pchip.web{{background:#15161a}}
.pwhat{{font-weight:600;font-size:14px;color:#15161a}}
.pnote{{font-size:13px;font-weight:600;color:var(--c1);text-decoration:none;background:#fff;border:1.5px solid var(--c1);padding:4px 10px;border-radius:99px}}
.hero .plat{{margin-top:6px}}
.legend{{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:22px auto 0;max-width:700px}}
.legend .pchip{{box-shadow:0 0 0 2px rgba(255,255,255,.6)}}
.fb header{{display:flex;align-items:center;gap:10px;padding:12px}}.fb header small{{display:block;color:#65676b;font-size:12px}}.fb .dots{{margin-left:auto;color:#555}}
.fbcap{{margin:0 12px 10px;font-size:14px;line-height:1.4}}
.fbstats{{display:flex;justify-content:space-between;padding:10px 12px;font-size:12px;color:#65676b;border-bottom:1px solid #e4e6eb}}
.fbacts{{display:flex;justify-content:space-around;padding:8px 6px 14px;font-size:13px;font-weight:600;color:#65676b}}
.fbtop{{background:#1877f2;color:#fff;font-weight:700;font-size:20px;padding:6px 14px 10px;letter-spacing:-.02em}}
.tk{{position:relative;height:640px;background:#000;color:#fff;overflow:hidden}}
.ttslide img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.ttslide::after{{content:"";position:absolute;inset:0;background:linear-gradient(to bottom,rgba(0,0,0,.35),transparent 22%,transparent 55%,rgba(0,0,0,.8))}}
.ttafter,.tta{{animation:ttfade 6s infinite}}.ttb{{animation:ttfade 6s infinite reverse}}
.ttb,.tta{{top:62px;bottom:auto!important;left:12px!important;z-index:2}}
@keyframes ttfade{{0%,42%{{opacity:0}}50%,92%{{opacity:1}}100%{{opacity:0}}}}
.tttop{{position:absolute;top:30px;left:0;right:0;display:flex;justify-content:center;gap:18px;font-size:15px;z-index:2;color:rgba(255,255,255,.75)}}.tttop b{{color:#fff;border-bottom:2px solid #fff;padding-bottom:3px}}
.ttside{{position:absolute;right:10px;bottom:150px;display:flex;flex-direction:column;align-items:center;gap:16px;z-index:2}}
.ttside .av{{width:44px;height:44px;font-size:15px}}.tti{{display:flex;flex-direction:column;align-items:center;font-size:11px;font-weight:600}}.tti svg{{width:30px;height:30px}}
.ttcap{{position:absolute;left:12px;right:66px;bottom:26px;z-index:2;font-size:13px;line-height:1.4}}.ttcap p{{margin:4px 0 6px}}.ttcap span{{font-weight:700}}.ttcap small{{font-size:12px;opacity:.9}}
.ttdots{{position:absolute;bottom:10px;left:0;right:0;display:flex;justify-content:center;gap:5px;z-index:2}}.ttdots i{{width:6px;height:6px;border-radius:50%;background:#fff;opacity:.45}}
.ttdots .d1{{animation:ttdot 6s infinite reverse}}.ttdots .d2{{animation:ttdot 6s infinite}}
@keyframes ttdot{{0%,42%{{opacity:.4}}50%,92%{{opacity:1}}100%{{opacity:.4}}}}
.stage>div{{flex:0 1 380px;min-width:0}}.stage>div>.phone{{margin:0 auto}}
@media (prefers-reduced-motion:reduce){{.ttafter,.tta,.ttb,.ttdots i{{animation:none}}.ttafter,.tta{{opacity:1}}.ttb{{opacity:0}}}}
.fbk{{background:#fff;border-radius:20px;padding:26px;box-shadow:0 20px 44px rgba(0,0,0,.1);max-width:720px;margin:0 auto}}
.fbk form{{display:flex;flex-direction:column;gap:14px}}
.fbk label{{display:flex;flex-direction:column;gap:6px;font-weight:600;font-size:15px}}
.fbk input,.fbk select,.fbk textarea{{font:inherit;font-weight:400;padding:13px 15px;border:1.5px solid #15161a;border-radius:12px;background:#fff}}
.fbk textarea{{min-height:140px;resize:vertical}}
.fbk .ok{{display:flex;gap:10px;align-items:flex-start;font-weight:400;font-size:14px;color:#444;flex-direction:row}}.fbk .ok input{{margin-top:3px;width:18px;height:18px;padding:0}}
.fbk button{{background:var(--c1);color:#fff;border:0;font:inherit;font-weight:700;padding:15px;border-radius:99px;cursor:pointer;font-size:16px}}
.fbk .thanks{{text-align:center;padding:30px 6px}}.fbk .thanks b{{display:block;font-size:24px;margin-bottom:6px}}
.err{{color:#8a1f00;font-size:14px}}
.end a{{color:#fff}}.fine{{font-size:12px;opacity:.6;margin-top:28px}}
</style></head><body>
<section class="hero"><small>{"AN EXAMPLE PREVIEW" if S.get("example") else "A PREVIEW FOR " + esc(biz).upper()}</small>
<h1>{"This is what your free preview looks like" if S.get("example") else "This is how " + esc(biz) + " could look online"}</h1>
<p>{"A sample business with sample photos. Send us one photo before and one after a job, and we'll build this with your own work." if S.get("example") else "Your own photos, turned into posts and a website. Nothing here is live: it's just an idea for you to look at."}</p>
<div class="legend"><span class="pchip ig">{PLAT_ICON["ig"]}Instagram</span><span class="pchip fb">{PLAT_ICON["fb"]}Facebook</span><span class="pchip tt">{PLAT_ICON["tt"]}TikTok</span><span class="pchip web">{PLAT_ICON["web"]}Website</span></div></section>

<div class="stage">
<div>{chip("Instagram", "Your profile page", "Instagram profile")}<div class="phone"><div class="screen"><div class="notch"><i></i></div>
<div class="bar"><span>{esc(handle)}</span><span>☰</span></div>
<div class="prof"><span class="av">{initials}</span><div class="stats"><div><b>{nposts}</b>posts</div><div><b>—</b>followers</div><div><b>—</b>following</div></div></div>
<div class="bio"><b>{esc(biz)}</b><br><span class="cat">{esc(label)}</span><br>{esc(tagline)}{bio_city}<br>📩 {esc(email)}</div>
<div class="btns"><span class="f">Follow</span><span>Message</span></div>
<div class="hl"><div><i></i>Before/After</div><div><i></i>Services</div><div><i></i>Book</div></div>
<div class="tabs">{ICON["grid"]}</div>
<div class="grid">{"".join(tiles)}</div>
</div></div><p class="lab">What people see when they open your Instagram</p></div>

<div>{chip("Instagram", "A post in the feed", "Instagram post")}<div class="phone"><div class="screen"><div class="notch"><i></i></div>
{post(0, ba("big"), place)}
</div></div><p class="lab">How your post shows up in your customers' Instagram feed</p></div>
</div>

<section class="sec"><h2>The same work on Facebook and TikTok</h2><p>Your job photos can go out on Facebook and TikTok too. You approve every post with a message.</p>
<div class="stage" style="margin:0">
<div>{chip("Facebook", "A post on your Facebook Page", "Facebook post")}<div class="phone"><div class="screen"><div class="notch"><i></i></div><div class="fbtop">facebook</div>
{fbpost(1, f'<div class="tile" style="aspect-ratio:4/5"><img src="{after}" alt="After"></div>')}
</div></div><p class="lab">How it shows up on Facebook</p></div>
<div>{chip("TikTok", "A photo post in the For You feed", "TikTok post")}<div class="phone"><div class="screen" style="background:#000">
{ttpost(0)}
</div></div><p class="lab">Before and after as a TikTok photo slideshow</p></div>
</div></section>

<section class="sec"><h2>And your website</h2><p>A simple, fast page that works great on phones, with your best work up front.</p>
{chip("Website", "Your homepage", "Website")}
<div class="browser"><div class="chrome"><i></i><i></i><i></i><span class="url">{esc(handle)}.com &nbsp;<span style="color:#aaa">(example address)</span></span></div>
<div class="site-hero"><img src="{after}" alt=""><div><h3>{esc(biz)}</h3><span>{esc(tagline)}{(" · " + esc(city)) if city else ""}</span><br><a class="cta" href="mailto:{esc(email)}">Get in touch</a></div></div>
<div class="site-body"><div><h4 style="margin:0 0 10px;font-size:20px">{"What we do" if services else "Before &amp; after"}</h4>{f"<ul>{svc_html}</ul>" if services else "<p>Real jobs, real results. Swipe through before and after photos of the latest work.</p>"}</div>{ba()}</div>
</div></section>

<section class="sec"><h2>What happens if you say yes</h2><div class="next"><p>This page is a one-time preview. If you sign up, your part each week is small: <b>you email us two photos of a job, we write the posts, you reply "ok", and we publish.</b> Two posts a week, so your page never goes quiet.</p></div></section>

<section class="sec" id="feedback"><h2>Tell us what you think</h2><p>Anything you'd change? Colors, words, photos, the name on the page? Write it here and Carlo gets it by email.</p>
<div class="fbk"><div class="thanks" id="fb-thanks" hidden><b>Thanks, got it!</b>Carlo will read your notes and get back to you by email.</div>
<form id="fb-form" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">
<input type="hidden" name="subject" value="Preview feedback: {esc(biz)}">
<input type="hidden" name="from_name" value="AyoSiteLab preview">
<input type="hidden" name="business" value="{esc(biz)}">
<input type="hidden" name="preview" value="https://ayositelab.com/{esc(out.strip('/'))}/">
<input type="checkbox" name="botcheck" style="display:none" tabindex="-1" autocomplete="off">
<label>Which part is this about?<select name="part" id="fb-part"><option>Everything</option><option>Instagram profile</option><option>Instagram post</option><option>Facebook post</option><option>TikTok post</option><option>Website</option></select></label>
<label>Your notes<textarea name="message" required placeholder="e.g. I'd like darker colors, and please mention we do boats too."></textarea></label>
<label>Your name<input name="name" type="text" autocomplete="name"></label>
<label>Your email<input name="email" type="email" required autocomplete="email" value="{esc(email)}"></label>
<label class="ok"><input required type="checkbox"><span>I've read the <a href="/privacy.html">privacy policy</a> and agree to be contacted about this preview.</span></label>
<button type="submit">Send my notes</button>
<span class="err" id="fb-err" hidden>Something went wrong. Please reply to Carlo's email or write to info@ayositelab.com.</span>
</form></div></section>

<section class="end"><h2>{"Want yours?" if S.get("example") else "Like what you see?"}</h2><p>{"Reply to our email with a before and after photo. Your preview arrives within one business day." if S.get("example") else "Leave your notes above or just reply to Carlo's email, and we'll take it from there."}</p>
<p class="fine">Preview prepared by AyoSiteLab (<a href="https://ayositelab.com">ayositelab.com</a>) – not a live website. Sample likes and followers are placeholders.{" Sample photos are illustrations, not a real customer's work." if S.get("example") else ""}</p></section>
<script>
document.querySelectorAll('.pnote').forEach(function(a){{a.addEventListener('click',function(){{var s=document.getElementById('fb-part');if(s)s.value=a.dataset.part;}});}});
var f=document.getElementById('fb-form');
f.addEventListener('submit',function(e){{e.preventDefault();var b=f.querySelector('button');b.disabled=true;b.textContent='Sending…';
fetch(f.action,{{method:'POST',headers:{{'Accept':'application/json'}},body:new FormData(f)}}).then(function(r){{return r.json();}}).then(function(j){{if(!j.success)throw j;f.hidden=true;f.style.display='none';document.getElementById('fb-thanks').hidden=false;}}).catch(function(){{document.getElementById('fb-err').hidden=false;b.disabled=false;b.textContent='Send my notes';}});}});
</script>
</body></html>'''
    open(os.path.join(out, "index.html"), "w").write(page)
    print(os.path.join(out, "index.html"))

if __name__ == "__main__":
    main(sys.argv[1])
